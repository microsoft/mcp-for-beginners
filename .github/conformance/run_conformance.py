"""Run the pinned upstream MCP conformance suite against a local server or client.

The runner:
1. checks that the pinned package still requires exactly the committed
   scenario list (required-server-scenarios.txt);
2. starts the server script on a free port and waits, with a time limit, for
   the URL line that means it is ready;
3. runs the frozen 2026-07-28 server requirement set with npx;
4. writes summary.json and conformance.log to the output directory;
5. stops only the server process it started.

Use --expect pass for a server that must conform. Add --expected-failures with
an upstream baseline file when known failures are recorded per check; like the
suite, the run then also counts SHOULD-level warnings, and fails on any
unlisted failure or warning and on any listed check that now passes.
Use --expect fail with one or more --expect-failed-check <scenario>:<check-id>
entries for the negative fixture: the run then succeeds only if the suite fails
and the failing required checks are exactly the listed ones.

Exit codes: 0 when the outcome matches --expect, 1 when it does not, 2 for a
setup error (missing tool, scenario drift, server start or suite timeout).
"""

from __future__ import annotations

import argparse
import json
import os
import queue
import re
import shlex
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

CONFORMANCE_PACKAGE = "@modelcontextprotocol/conformance@0.2.0-alpha.12"
REQUIREMENTS_REVISION = "2026-07-28"
HERE = Path(__file__).resolve().parent
SCENARIO_FILE = HERE / "required-server-scenarios.txt"
RESULT_DIR_PATTERN = re.compile(r"^server-(?P<scenario>.+)-\d{4}-\d{2}-\d{2}T[\d-]+Z$")
CLIENT_RESULT_DIR_PATTERN = re.compile(r"^(?P<scenario>.+)-\d{4}-\d{2}-\d{2}T[\d-]+Z$")


class SetupError(Exception):
    """A problem that prevented the suite from producing a verdict."""


def npx_command(*args: str) -> list[str]:
    npx = shutil.which("npx")
    if npx is None:
        raise SetupError("npx was not found on PATH; install Node.js 26.14.0")
    return [npx, "--yes", CONFORMANCE_PACKAGE, *args]


def committed_scenarios(role: str = "server") -> list[str]:
    lines = (HERE / f"required-{role}-scenarios.txt").read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def read_baseline(path: Path) -> set[str]:
    """Read the `server:` entries of an upstream expected-failures YAML file."""
    entries: set[str] = set()
    in_server = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if not line.startswith((" ", "-")):
            in_server = line.strip() == "server:"
        elif in_server and line.strip().startswith("- "):
            entries.add(line.strip()[2:].strip())
    return entries


def required_scenarios_from_package(timeout: float, role: str = "server") -> list[str]:
    """Parse one role's frozen requirements, not the informational scenarios."""
    output = subprocess.run(
        npx_command("list", f"--{role}", "--requirements", REQUIREMENTS_REVISION),
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout, check=True,
    ).stdout
    scenarios: list[str] = []
    in_server_block = False
    for line in output.splitlines():
        if line.startswith(f"{role.capitalize()} scenarios"):
            in_server_block = True
        elif in_server_block and line.strip().startswith("- "):
            scenarios.append(line.strip()[2:].strip())
        elif in_server_block and not line.strip():
            break
    return scenarios


def start_server(script: Path, timeout: float, log_file) -> tuple[subprocess.Popen[str], str]:
    """Start the server and return it with its URL once it reports readiness."""
    process = subprocess.Popen(
        [sys.executable, "-u", str(script), "--port", "0"],
        stdout=subprocess.PIPE, stderr=log_file, text=True, encoding="utf-8",
    )
    lines: queue.Queue[str] = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in process.stdout], daemon=True).start()
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise SetupError(f"{script.name} exited with code {process.returncode} before it was ready")
        try:
            line = lines.get(timeout=0.2)
        except queue.Empty:
            continue
        try:
            return process, json.loads(line)["url"]
        except (ValueError, KeyError, TypeError):
            continue
    stop_server(process)
    raise SetupError(f"{script.name} did not report a URL within {timeout:.0f}s")


def stop_server(process: subprocess.Popen[str]) -> None:
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)


def collect_results(raw_dir: Path, role: str = "server") -> dict[str, list[dict]]:
    results: dict[str, list[dict]] = {}
    pattern = RESULT_DIR_PATTERN if role == "server" else CLIENT_RESULT_DIR_PATTERN
    for checks_file in sorted(raw_dir.rglob("checks.json")):
        match = pattern.match(checks_file.parent.relative_to(raw_dir).as_posix())
        if match:
            results[match["scenario"]] = json.loads(checks_file.read_text(encoding="utf-8"))
    return results


def command_for_client(script: Path) -> str:
    command = [sys.executable, str(script.resolve())]
    return subprocess.list2cmdline(command) if os.name == "nt" else shlex.join(command)


def summarize(name: str, checks: list[dict]) -> dict:
    statuses = [check.get("status") for check in checks]

    def ids(status: str) -> list[str]:
        return sorted({f"{name}:{check['id']}" for check in checks if check.get("status") == status})

    return {
        "passed": statuses.count("SUCCESS"),
        "failed": statuses.count("FAILURE"),
        "warnings": statuses.count("WARNING"),
        "failed_checks": ids("FAILURE"),
        "warning_checks": ids("WARNING"),
    }


def is_baselined(check: str, baseline: set[str]) -> bool:
    return check in baseline or check.split(":", 1)[0] in baseline


def stale_baseline_entries(baseline: set[str], results: dict[str, list[dict]]) -> list[str]:
    """Baselined entries that ran and no longer fail or warn."""
    stale = []
    for entry in sorted(baseline):
        scenario, _, check_id = entry.partition(":")
        checks = [c for c in results.get(scenario, []) if not check_id or c.get("id") == check_id]
        statuses = {c.get("status") for c in checks}
        if "SUCCESS" in statuses and not statuses & {"FAILURE", "WARNING"}:
            stale.append(entry)
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the pinned MCP conformance requirement set.")
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--server", type=Path, help="Server script to test; defaults to fixture_server.py.")
    target.add_argument("--client", type=Path, help="Scenario-aware SDK client script to test.")
    parser.add_argument("--scenario", help="One required scenario (for a targeted negative control).")
    parser.add_argument("--expect", choices=("pass", "fail"), default="pass")
    parser.add_argument("--expect-failed-check", action="append", default=[], metavar="SCENARIO:CHECK_ID",
                        help="With --expect fail: a required check that must fail (repeatable).")
    parser.add_argument("--expected-failures", type=Path, metavar="YAML",
                        help="With --expect pass: upstream baseline of known per-check failures.")
    parser.add_argument("--output-dir", type=Path, default=Path("conformance-results"))
    parser.add_argument("--startup-timeout", type=float, default=30.0, help="Seconds to wait for the server URL.")
    parser.add_argument("--suite-timeout", type=float, default=600.0, help="Seconds allowed for the whole suite.")
    parser.add_argument("--check-timeout-ms", type=int, default=30000, help="Per-scenario timeout passed to the suite.")
    options = parser.parse_args()
    if options.expect == "fail" and not options.expect_failed_check:
        parser.error("--expect fail needs at least one --expect-failed-check")
    if options.expect == "fail" and options.expected_failures:
        parser.error("--expected-failures applies only to --expect pass")
    if options.client and options.expected_failures:
        parser.error("Client conformance has no expected-failure baseline")
    role = "client" if options.client else "server"
    script = options.client or options.server or HERE / "fixture_server.py"
    baseline = read_baseline(options.expected_failures.resolve()) if options.expected_failures else set()

    output_dir = options.output_dir.resolve()
    raw_dir = output_dir / "raw"
    if raw_dir.exists():
        shutil.rmtree(raw_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    summary: dict = {
        "package": CONFORMANCE_PACKAGE,
        "requirements": REQUIREMENTS_REVISION,
        "role": role,
        role: script.name,
        "selection": options.scenario or "all-required",
        "expect": options.expect,
        "expected_failures_file": options.expected_failures.name if options.expected_failures else None,
    }
    process = None
    server_log = (output_dir / "server.log").open("w", encoding="utf-8")
    try:
        expected = committed_scenarios(role)
        listed = required_scenarios_from_package(options.suite_timeout, role)
        if listed != expected:
            raise SetupError(
                f"{CONFORMANCE_PACKAGE} requires {listed} but required-{role}-scenarios.txt lists {expected}; "
                "update the committed list and README together with the pin"
            )
        if options.scenario:
            if options.scenario not in expected:
                raise SetupError(f"{options.scenario!r} is not a required {role} scenario")
            expected = [options.scenario]
        if role == "server":
            process, url = start_server(script.resolve(), options.startup_timeout, server_log)
            print(f"{script.name} is ready at {url}", flush=True)
            target_args = ["server", "--url", url]
        else:
            target_args = ["client", "--command", command_for_client(script)]
        selection = (["--scenario", options.scenario, "--spec-version", REQUIREMENTS_REVISION]
                     if options.scenario else ["--requirements", REQUIREMENTS_REVISION])
        command = npx_command(*target_args, *selection,
                              "--timeout", str(options.check_timeout_ms), "--output-dir", str(raw_dir))
        if options.expected_failures:
            command += ["--expected-failures", str(options.expected_failures.resolve())]
        print("$ " + " ".join(command), flush=True)
        try:
            run = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                 timeout=options.suite_timeout, env={**os.environ, "NO_COLOR": "1"})
        except subprocess.TimeoutExpired as error:
            raise SetupError(f"the suite did not finish within {options.suite_timeout:.0f}s") from error
        (output_dir / "conformance.log").write_text(run.stdout + run.stderr, encoding="utf-8")
    except (SetupError, subprocess.SubprocessError, OSError) as error:
        summary.update(status="error", error=str(error))
        (output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    finally:
        if process is not None:
            stop_server(process)
        server_log.close()

    results = collect_results(raw_dir, role)
    scenarios = {name: summarize(name, results.get(name, [])) for name in expected}
    missing = [name for name in expected if not results.get(name)]
    failed_required = sorted({check for item in scenarios.values() for check in item["failed_checks"]})
    # Like the suite, baseline mode also treats SHOULD-level warnings as failures.
    flagged = sorted(set(failed_required) | (
        {check for item in scenarios.values() for check in item["warning_checks"]} if baseline else set()
    ))
    known_failures = [check for check in flagged if is_baselined(check, baseline)]
    unexpected_failures = [check for check in flagged if not is_baselined(check, baseline)]
    stale = stale_baseline_entries(baseline, results)
    not_scored = {name: summarize(name, checks) for name, checks in results.items() if name not in expected}
    unsupported = []
    if role == "client":
        for stderr_file in raw_dir.rglob("stderr.txt"):
            match = CLIENT_RESULT_DIR_PATTERN.match(stderr_file.parent.relative_to(raw_dir).as_posix())
            if match and "UNSUPPORTED informational scenario:" in stderr_file.read_text(encoding="utf-8"):
                unsupported.append(match["scenario"])

    problems: list[str] = []
    if missing:
        problems.append(f"no results for required scenarios: {missing}")
    if options.expect == "pass":
        if run.returncode != 0:
            problems.append(f"the suite exited with {run.returncode}")
        if unexpected_failures:
            problems.append(f"required checks failed: {unexpected_failures}")
        if stale:
            problems.append(f"baselined checks now pass; remove them from the baseline: {stale}")
    else:
        if run.returncode == 0:
            problems.append("the negative fixture passed the suite; the gate would not catch this regression")
        if failed_required != sorted(set(options.expect_failed_check)):
            problems.append(
                f"expected exactly {sorted(set(options.expect_failed_check))} to fail, got {failed_required}"
            )

    summary.update(
        status="ok" if not problems else "failed",
        suite_exit_code=run.returncode,
        problems=problems,
        failed_required_checks=failed_required,
        known_failures=known_failures,
        unexpected_failures=unexpected_failures,
        stale_baseline_entries=stale,
        required_scenarios=scenarios,
        not_scored_scenarios=not_scored,
        unsupported_informational_scenarios=sorted(unsupported),
    )
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    for name, item in scenarios.items():
        prefix = f"{name}:"
        known = [check for check in known_failures if check.startswith(prefix)]
        if name in missing or any(check.startswith(prefix) for check in unexpected_failures):
            mark = "FAIL"
        elif known:
            mark = f"KNOWN-FAIL ({len(known)} baselined)"
        else:
            mark = "PASS"
        print(f"{mark} {name}: {item['passed']} passed, {item['failed']} failed, {item['warnings']} warnings")
    print(f"Not scored for {REQUIREMENTS_REVISION} (informational): "
          + ", ".join(f"{name} ({item['failed']} failed)" for name, item in sorted(not_scored.items())))
    print(f"Suite exit code: {run.returncode}; failed required checks: {failed_required or 'none'}")
    if baseline:
        print(f"Baseline {options.expected_failures.name}: {len(known_failures)} known failures, "
              f"{len(unexpected_failures)} unexpected, {len(stale)} stale")
    if problems:
        for problem in problems:
            print(f"UNEXPECTED: {problem}", file=sys.stderr)
        return 1
    if options.expect == "fail":
        print(f"OK: {script.name} failed as expected")
    else:
        print(f"OK: {script.name} passed"
              + (f" with {len(known_failures)} baselined known failures" if known_failures else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
