"""Discover, select, and run sample validation without third-party dependencies."""

import argparse
import fnmatch
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[2]
EXCLUDED = {"translations", "translated_images", "node_modules", ".git",
            ".venv", "venv", "target", "bin", "obj", "__pycache__"}
INFRASTRUCTURE = (".github/scripts", ".github/samples.json",
                  ".github/workflows/samples-ci.yml", ".github/dependabot.yml",
                  "AGENTS.md")
ECOSYSTEMS = {"npm": "node", "pip": "python", "nuget": "dotnet",
              "maven": "java", "cargo": "rust"}


def under(path, directory):
    """Match a directory boundary, not a string prefix."""
    return path == directory or path.startswith(directory + "/")


def ecosystem(path):
    name = PurePosixPath(path).name
    if name in {"package.json", "package-lock.json", "npm-shrinkwrap.json",
                "yarn.lock", "pnpm-lock.yaml"}:
        return "npm"
    if name in {"pyproject.toml", "Pipfile", "Pipfile.lock", "uv.lock",
                "poetry.lock", "setup.py", "setup.cfg"} or (
                    name.startswith("requirements") and name.endswith(".txt")):
        return "pip"
    if name.endswith((".csproj", ".fsproj", ".vbproj")) or name in {
            "packages.config", "packages.lock.json"}:
        return "nuget"
    if name == "pom.xml":
        return "maven"
    if name in {"Cargo.toml", "Cargo.lock"}:
        return "cargo"
    return None


def tracked_files(root):
    result = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True,
                            capture_output=True)
    return [p for p in result.stdout.decode().split("\0") if p and not
            EXCLUDED.intersection(PurePosixPath(p).parts)]


def discover(files, config):
    """Keep manifests, audit candidates and orphan locks separately visible."""
    entries = {}
    for path in files:
        eco = ecosystem(path)
        if eco:
            directory = str(PurePosixPath(path).parent)
            key = (directory, eco)
            entries.setdefault(key, {"path": directory, "ecosystem": eco,
                                     "runtime": ECOSYSTEMS[eco],
                                     "manifests": []})["manifests"].append(path)
    for path in config["audit_candidates"]["source"]:
        if not any(key[0] == path for key in entries):
            parts = PurePosixPath(path).parts
            eco = next((eco for names, eco in (
                ({"typescript", "javascript"}, "npm"),
                ({"dotnet", "csharp"}, "nuget"),
                ({"java"}, "maven"), ({"rust"}, "cargo"))
                if set(parts).intersection(names)), "pip")
            entries[(path, eco)] = {"path": path, "ecosystem": eco,
                                    "runtime": ECOSYSTEMS[eco], "manifests": []}
    for path, suite in config.get("suites", {}).items():
        eco = suite["ecosystem"]
        entries.setdefault((path, eco), {
            "path": path, "ecosystem": eco, "runtime": ECOSYSTEMS[eco],
            "manifests": []})
    for entry in entries.values():
        names = {PurePosixPath(p).name for p in entry["manifests"]}
        lock_only = bool(names) and all(
            name.endswith(".lock") or name in {
                "package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml",
                "Pipfile.lock", "packages.lock.json"} for name in names)
        entry["status"] = ("orphan-lock" if lock_only else
                           "missing-manifest" if not names else "configured")
        entry["audit_kinds"] = [
            kind for kind, paths in config["audit_candidates"].items()
            if entry["path"] in paths]
        entry["validation"] = (
            "dependency-only" if entry["audit_kinds"] == ["documentary"] and
            not lock_only
            else "executable")
        for path, suite in config.get("suites", {}).items():
            if entry["path"] == path:
                entry["validation"] = "executable"
                entry["inputs"] = [*suite["members"], *suite.get("projects", [])]
                if suite.get("manifest_required") is False:
                    entry["status"] = "shared-runner"
            elif entry["path"] in suite["members"]:
                entry["validation"] = "covered-by-suite"
                entry["suite"] = path
    return sorted(entries.values(), key=lambda item: (item["path"],
                                                     item["ecosystem"]))


def select(entries, changed, config, full=False):
    entries = [e for e in entries if e["validation"] == "executable"]
    if full or any(under(path, infra) for path in changed
                   for infra in INFRASTRUCTURE):
        return entries
    shared = config.get("shared_inputs", {})
    return [entry for entry in entries if any(
        any(under(path, source) for source in
            [entry["path"], *entry.get("inputs", [])]) or
        # A lesson's instructions can change its required behavior.
        (PurePosixPath(path).name in {
            "README.md", "AGENTS.md", "Directory.Build.props",
            "Directory.Build.targets", "Directory.Packages.props",
            "global.json", "NuGet.Config", "nuget.config"} and
         any(under(source, str(PurePosixPath(path).parent)) for source in
             [entry["path"], *entry.get("inputs", [])])) or
        any(under(path, source) and any(under(entry["path"], target)
                                      for target in targets)
            for source, targets in shared.items())
        for path in changed)]


def changed_files(root, base, head):
    if not base or not re.fullmatch(r"[0-9a-f]{40,64}", base):
        raise ValueError("A full base commit SHA is required for path filtering")
    if not head or not re.fullmatch(r"[0-9a-f]{40,64}", head):
        raise ValueError("A full head commit SHA is required for path filtering")
    result = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", "-z",
         f"{base}...{head}"], cwd=root, check=True, capture_output=True)
    return [p for p in result.stdout.decode().split("\0") if p]


def dependabot_coverage(entries, text):
    """Read our deliberately simple generated-free Dependabot YAML structure."""
    coverage = {}
    current = None
    for line in text.splitlines():
        match = re.fullmatch(r"  - package-ecosystem: ([a-z-]+)", line)
        if match:
            current = match[1]
            coverage[current] = []
        match = re.fullmatch(r'      - "([^"]+)"', line)
        if match and current:
            coverage[current].append(match[1])
    missing = [f'{e["ecosystem"]}:{e["path"]}' for e in entries if not any(
        (pattern.endswith("/**") and under(e["path"], pattern[1:-3])) or
        fnmatch.fnmatchcase("/" + e["path"] + "/", pattern.rstrip("/") + "/")
        for pattern in coverage.get(e["ecosystem"], []))]
    if missing:
        raise ValueError("Dependabot directories do not cover: " + ", ".join(missing))


def execute(command, cwd, capture=False):
    print("+ " + " ".join(command), flush=True)
    # npm is a .cmd shim on Windows; use the explicit platform launcher.
    if os.name == "nt" and command[0] in {"npm", "mvn"}:
        command = ["cmd.exe", "/d", "/c", *command]
    return subprocess.run(command, cwd=cwd, check=True, text=True,
                          capture_output=capture)


def test_project(project):
    tree = ET.parse(project)
    return any(element.tag.rsplit("}", 1)[-1] == "IsTestProject"
               and (element.text or "").lower() == "true"
               or element.attrib.get("Include") == "Microsoft.NET.Test.Sdk"
               for element in tree.iter())


def run_dotnet_tests(command, directory):
    """VSTest may exit successfully with no tests; require an executed result."""
    with tempfile.TemporaryDirectory(prefix="sample-test-results-") as results:
        execute([*command, "--logger", "trx", "--results-directory", results],
                directory)
        reports = list(Path(results).rglob("*.trx"))
        executed = 0
        for report in reports:
            for element in ET.parse(report).iter():
                if element.tag.rsplit("}", 1)[-1] == "Counters":
                    executed += int(element.attrib.get("executed", "0"))
        if not executed:
            raise ValueError(f"{directory}: dotnet executed zero tests (TRX)")


def working_directory(entry, root, config):
    suite = config.get("suites", {}).get(entry["path"], {})
    return root / suite.get("working_directory", entry["path"])


def commands_for(entry, root, config):
    path = entry["path"]
    if entry["status"] not in {"configured", "shared-runner"}:
        raise ValueError(f'{path}: {entry["status"]}; add a dependency manifest '
                         "rather than silently skipping this sample")
    if path in config.get("commands", {}):
        custom = config["commands"][path]
        if not isinstance(custom, dict) or set(custom) != {
                "install", "build", "test"} or any(
                not phase or not all(isinstance(cmd, list) and cmd and
                                     all(isinstance(arg, str) for arg in cmd)
                                     for cmd in phase)
                for phase in custom.values()):
            raise ValueError(f"{path}: install, build and test command arrays required")
        return custom
    directory = working_directory(entry, root, config)
    suite = config.get("suites", {}).get(path)
    if suite:
        if suite["ecosystem"] == "npm":
            projects = suite.get("projects", [])
            if not projects or not (root / suite["runner"]).is_file():
                raise ValueError(f"{path}: shared npm projects or runner missing")
            unmatched = (set(suite.get("test_projects", [])) |
                         set(suite.get("build_checks", {}))) - set(projects)
            if unmatched:
                raise ValueError(f"{path}: npm test/build mappings lack projects: "
                                 + ", ".join(sorted(unmatched)))
            commands = {"install": [], "build": [], "test": []}
            for project in projects:
                manifest = root / project / "package.json"
                if not manifest.is_file():
                    raise ValueError(f"{project}: missing npm suite member manifest")
                scripts = json.loads(manifest.read_text(
                    encoding="utf-8")).get("scripts", {})
                npm = ["npm", "--prefix", os.path.relpath(root / project, directory)]
                commands["install"].append([*npm, "ci"])
                check = suite.get("build_checks", {}).get(project)
                if check:
                    commands["build"].append(check)
                elif scripts.get("build"):
                    commands["build"].append([*npm, "run", "build"])
                else:
                    raise ValueError(f"{project}: npm build command is missing")
                if project in suite.get("test_projects", []):
                    if not scripts.get("test"):
                        raise ValueError(f"{project}: npm test command is missing")
                    commands["test"].append([*npm, "test"])
            commands["test"].append([
                "node", "--test", os.path.relpath(root / suite["runner"], directory)])
            return commands
        if suite["ecosystem"] != "nuget":
            raise ValueError(f"{path}: unsupported suite ecosystem")
        projects = [os.path.relpath(root / project, directory)
                    for project in suite["projects"]]
        return {
            "install": [["dotnet", "restore", p] for p in projects],
            "build": [["dotnet", "build", p, "--configuration", "Debug",
                       "--no-restore"] for p in projects],
            "test": [["dotnet", "run", "--project", suite["runner"],
                      "--configuration", "Debug", "--no-build"]]}
    eco = entry["ecosystem"]
    if eco == "npm":
        package = json.loads((directory / "package.json").read_text(encoding="utf-8"))
        for name in ("build", "test"):
            if not package.get("scripts", {}).get(name):
                raise ValueError(f"{path}: npm run {name} is missing")
        return {"install": [["npm", "ci"]],
                "build": [["npm", "run", "build"]],
                "test": [["npm", "test"]]}
    if eco == "pip":
        requirements = sorted(directory.glob("requirements*.txt"))
        if (directory / "pyproject.toml").exists():
            install = [sys.executable, "-m", "pip", "install", "."]
        elif requirements:
            install = [sys.executable, "-m", "pip", "install"]
            for manifest in requirements:
                install += ["-r", manifest.name]
        else:
            raise ValueError(f"{path}: explicit Python install command required")
        return {"install": [install, [sys.executable, "-m", "pip", "install",
                                     "pytest==9.2.0"]],
                "build": [[sys.executable, "-m", "compileall", "-q", "."]],
                "test": [[sys.executable, "-m", "pytest", "-q"]]}
    if eco == "maven":
        return {"install": [["mvn", "-B", "-ntp", "dependency:go-offline"]],
                "build": [["mvn", "-B", "-ntp", "clean", "package", "-DskipTests"]],
                "test": [["mvn", "-B", "-ntp", "verify", "-DfailIfNoTests=true"]]}
    if eco == "nuget":
        projects = sorted(directory.glob("*.csproj"))
        tests = [project for project in projects if test_project(project)]
        if not tests:
            raise ValueError(f"{path}: explicit test-project command required; "
                             "dotnet test on a non-test project is not coverage")
        return {"install": [["dotnet", "restore", p.name] for p in projects],
                "build": [["dotnet", "build", p.name, "--no-restore"]
                          for p in projects],
                "test": [["dotnet", "test", p.name, "--no-build"] for p in tests]}
    if eco == "cargo":
        return {"install": [["cargo", "fetch", "--locked"]],
                "build": [["cargo", "build", "--locked"]],
                "test": [["cargo", "test", "--locked"]]}
    raise ValueError(f"{path}: no validation commands for {eco}")


def run(entry, root, config):
    commands = commands_for(entry, root, config)
    directory = working_directory(entry, root, config)
    for phase in ("install", "build", "test"):
        print(f"::group::{phase}: {entry['path']}", flush=True)
        if phase == "test" and entry["ecosystem"] == "cargo":
            listing = execute(["cargo", "test", "--locked", "--", "--list"],
                              directory, capture=True)
            print(listing.stdout)
            if not re.search(r": test$", listing.stdout, re.MULTILINE):
                raise ValueError(f"{entry['path']}: cargo discovered zero tests")
        for command in commands[phase]:
            if phase == "test" and command[:2] == ["dotnet", "test"]:
                run_dotnet_tests(command, directory)
            else:
                execute(command, directory)
        print("::endgroup::", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--base")
    parser.add_argument("--head")
    parser.add_argument("--run", metavar="SAMPLE")
    parser.add_argument("--ecosystem", choices=ECOSYSTEMS)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    config = json.loads((ROOT / ".github/samples.json").read_text(encoding="utf-8"))
    entries = discover(tracked_files(ROOT), config)
    dependabot_coverage(entries, (ROOT / ".github/dependabot.yml").read_text(
        encoding="utf-8"))
    if args.run:
        matches = [e for e in entries if e["path"] == args.run and
                   (not args.ecosystem or e["ecosystem"] == args.ecosystem)]
        if len(matches) != 1:
            raise ValueError(f"Expected one registered sample: {args.run}")
        run(matches[0], ROOT, config)
        return
    head = args.head
    if not args.full and not head:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"],
                                       cwd=ROOT, text=True).strip()
    selected = select(entries, [] if args.full else changed_files(
        ROOT, args.base, head), config, args.full)
    report = {"audit_revision": config["audit_revision"],
              "audit_candidates": config["audit_candidates"],
              "discovered": entries, "selected": selected}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    matrix = {"include": [{"path": e["path"], "runtime": e["runtime"],
                           "ecosystem": e["ecosystem"]} for e in selected]}
    print(json.dumps(matrix))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write("matrix=" + json.dumps(matrix) + "\n")
            output.write(f"has_samples={'true' if selected else 'false'}\n")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, ET.ParseError,
            subprocess.CalledProcessError) as error:
        print(f"::error::{error}", file=sys.stderr)
        sys.exit(1)
