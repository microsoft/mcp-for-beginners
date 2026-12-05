"""Start, stop, and recycle separate replica processes plus the balancer, for the demo and tests."""

from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import queue
import secrets
import subprocess
import sys
import threading
import time
from typing import IO
import urllib.error
import urllib.request

HERE = Path(__file__).resolve().parent
# Generous because cold Python imports are slow on a busy machine; the poll returns as soon as it's healthy.
READY_SECONDS = 120.0
# Ignore proxy environment variables: every address here is loopback.
HTTP = urllib.request.build_opener(urllib.request.ProxyHandler({}))


@dataclass
class Process:
    name: str
    popen: subprocess.Popen
    base_url: str
    pid: int
    startup_ms: float
    log_path: Path
    log_file: IO[bytes]
    reader: threading.Thread
    first_line: queue.Queue
    started_at: float = field(default_factory=time.perf_counter)
    stopped_at: float | None = None


def http_json(method: str, url: str, *, body: dict | None = None, token: str | None = None,
              timeout: float = 5.0) -> tuple[int, dict]:
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        request.add_header("content-type", "application/json")
    if token:
        request.add_header("authorization", f"Bearer {token}")
    try:
        with HTTP.open(request, timeout=timeout) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as error:
        return error.code, {}


class Fleet:
    """Replicas A and B as separate OS processes sharing one SQLite file, behind one balancer."""

    def __init__(self, workdir: Path, names: tuple[str, ...] = ("A", "B")) -> None:
        self.workdir = Path(workdir)
        self.store = self.workdir / "baskets.sqlite3"
        self.names = names
        self.admin_token = secrets.token_urlsafe(24)
        self.replicas: dict[str, Process] = {}
        self.history: list[Process] = []
        self.balancer: Process | None = None

    # -- lifecycle ---------------------------------------------------------
    def start(self) -> "Fleet":
        try:
            # Spawn both replicas before waiting, so they start side by side like platform replicas.
            launched = [self._launch(name, "server.py", self._replica_args(name)) for name in self.names]
            for process in launched:
                self._await_ready(process, "/healthz")
                self.replicas[process.name] = process
            upstreams = [arg for p in launched for arg in ("--upstream", f"{p.name}={p.base_url}")]
            self.balancer = self._await_ready(self._launch("balancer", "balancer.py", upstreams), "/_balancer/healthz")
        except BaseException:
            self.close()
            raise
        return self

    def close(self) -> None:
        for process in self.history:
            if process.popen.poll() is None:
                process.popen.kill()
            try:
                process.popen.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
            process.stopped_at = process.stopped_at or time.perf_counter()
            process.reader.join(timeout=5)
            if process.popen.stdout:
                process.popen.stdout.close()
            process.log_file.close()

    def __enter__(self) -> "Fleet":
        return self.start()

    def __exit__(self, *exc) -> None:
        self.close()

    # -- operations used by the scenario -----------------------------------
    @property
    def mcp_url(self) -> str:
        return f"{self.balancer.base_url}/mcp"

    def kill(self, name: str) -> int:
        """Hard-stop a replica, like a platform recycling it without warning."""
        process = self.replicas[name]
        process.popen.kill()
        code = process.popen.wait(timeout=10)
        process.stopped_at = time.perf_counter()
        return code

    def wait_exit(self, name: str, timeout: float = 10.0) -> int:
        process = self.replicas[name]
        code = process.popen.wait(timeout=timeout)
        process.stopped_at = process.stopped_at or time.perf_counter()
        return code

    def restart(self, name: str) -> Process:
        """Start a fresh process for this replica name and register its new port with the balancer."""
        process = self._await_ready(self._launch(name, "server.py", self._replica_args(name)), "/healthz")
        status, _ = http_json("PUT", f"{self.balancer.base_url}/_balancer/upstreams/{name}",
                              body={"url": process.base_url}, token=self.admin_token)
        if status != 204:
            raise RuntimeError(f"Balancer refused the new upstream: HTTP {status}")
        self.replicas[name] = process
        return process

    def arm_crash(self, operation_key: str) -> None:
        """Make whichever replica commits this operation key exit before it can respond."""
        for name in self.names:
            (self.workdir / f"crash-{name}.txt").write_text(operation_key, encoding="utf-8")

    def disarm(self) -> None:
        for name in self.names:
            (self.workdir / f"crash-{name}.txt").unlink(missing_ok=True)

    def stats(self, name: str) -> dict:
        status, body = http_json("GET", f"{self.replicas[name].base_url}/stats")
        if status != 200:
            raise RuntimeError(f"Replica {name} stats returned HTTP {status}")
        return body

    def balancer_stats(self) -> dict:
        return http_json("GET", f"{self.balancer.base_url}/_balancer/healthz")[1]

    def events(self, name: str) -> list[dict]:
        """Structured log lines from every process that has used this name."""
        lines = []
        for process in self.history:
            if process.name == name:
                process.log_file.flush()
                for line in process.log_path.read_text(encoding="utf-8", errors="replace").splitlines():
                    if line.startswith("{"):
                        try:
                            lines.append(json.loads(line))
                        except ValueError:
                            pass
        return lines

    def log_bytes(self) -> int:
        """Bytes the replicas wrote to stderr: what a platform log pipeline would ingest."""
        return sum(p.log_path.stat().st_size for p in self.history if p.name in self.names)

    def replica_seconds(self) -> float:
        now = time.perf_counter()
        return sum((p.stopped_at or now) - p.started_at for p in self.history if p.name in self.names)

    # -- internals ---------------------------------------------------------
    def _replica_args(self, name: str) -> list[str]:
        return ["--replica", name, "--store", str(self.store), "--port", "0",
                "--crash-marker", str(self.workdir / f"crash-{name}.txt")]

    def _launch(self, name: str, script: str, args: list[str]) -> Process:
        generation = sum(1 for p in self.history if p.name == name)
        log_path = self.workdir / f"{name}-{generation}.log"
        log_file = open(log_path, "ab")
        env = {**os.environ, "PYTHONUNBUFFERED": "1", "TWO_REPLICAS_ADMIN_TOKEN": self.admin_token}
        started = time.perf_counter()
        popen = subprocess.Popen([sys.executable, "-u", str(HERE / script), *args], cwd=HERE, env=env,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=log_file)
        first_line: queue.Queue[bytes] = queue.Queue()

        def drain() -> None:
            # Read the ready line, then keep draining so the pipe never fills.
            for index, line in enumerate(iter(popen.stdout.readline, b"")):
                if index == 0:
                    first_line.put(line)
            first_line.put(b"")

        reader = threading.Thread(target=drain, name=f"{name}-stdout", daemon=True)
        reader.start()
        process = Process(name, popen, "", popen.pid, 0.0, log_path, log_file, reader, first_line, started_at=started)
        self.history.append(process)
        return process

    def _await_ready(self, process: Process, path: str) -> Process:
        """Wait for the ready line, then poll the health route. Both waits share one deadline."""
        deadline = time.monotonic() + READY_SECONDS
        try:
            line = process.first_line.get(timeout=READY_SECONDS)
        except queue.Empty:
            raise RuntimeError(f"{process.name} printed no ready line within {READY_SECONDS}s") from None
        if not line:
            raise RuntimeError(f"{process.name} exited early: {self._tail(process)}")
        process.base_url = json.loads(line)["url"]
        while time.monotonic() < deadline:
            if process.popen.poll() is not None:
                raise RuntimeError(f"{process.name} exited: {self._tail(process)}")
            try:
                if http_json("GET", process.base_url + path, timeout=1.0)[0] == 200:
                    process.startup_ms = (time.perf_counter() - process.started_at) * 1000
                    return process
            except OSError:
                pass
            time.sleep(0.02)
        raise RuntimeError(f"{process.name} not healthy within {READY_SECONDS}s")

    @staticmethod
    def _tail(process: Process) -> str:
        process.log_file.flush()
        return process.log_path.read_text(encoding="utf-8", errors="replace")[-2000:]
