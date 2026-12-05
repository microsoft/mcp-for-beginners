"""Regression tests for sample selection and honest validation failures."""

import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location(
    "samples_ci", Path(__file__).with_name("samples_ci.py"))
ci = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ci)


def config(sources=()):
    return {"audit_candidates": {"source": list(sources), "documentary": []},
            "shared_inputs": {
                "03-GettingStarted/tests/dotnet": [
                    "03-GettingStarted",
                    "04-PracticalImplementation/samples/csharp"]}}


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.config = config()
        self.entries = ci.discover([
            "03-GettingStarted/app/package.json",
            "03-GettingStarted/application/package.json",
            "04-PracticalImplementation/samples/csharp/src/app.csproj",
            "04-PracticalImplementation/samples/python/requirements.txt",
        ], self.config)

    def paths(self, changed, full=False):
        return [e["path"] for e in ci.select(self.entries, changed,
                                             self.config, full)]

    def test_only_changed_root_and_no_prefix_collision(self):
        self.assertEqual(self.paths(["03-GettingStarted/app/main.ts"]),
                         ["03-GettingStarted/app"])

    def test_shared_dotnet_helper_selects_both_modules_not_python(self):
        self.assertEqual(self.paths(
            ["03-GettingStarted/tests/dotnet/ProtocolSmoke.cs"]),
            ["03-GettingStarted/app", "03-GettingStarted/application",
             "04-PracticalImplementation/samples/csharp/src"])

    def test_full_and_infrastructure_select_every_executable(self):
        expected = [e["path"] for e in self.entries]
        for changed in ([".github/scripts/samples_ci.py"],
                        [".github/samples.json"], ["AGENTS.md"]):
            self.assertEqual(self.paths(changed), expected)
        self.assertEqual(self.paths([], full=True), expected)

    def test_unrelated_or_translation_changes_select_none(self):
        for path in ("README.md", "images/diagram.png",
                     "translations/fr/03-GettingStarted/app/README.md"):
            self.assertEqual(self.paths([path]), [])

    def test_lesson_readme_selects_descendants(self):
        self.assertEqual(self.paths(["03-GettingStarted/README.md"]),
                         ["03-GettingStarted/app",
                          "03-GettingStarted/application"])

    def test_deleted_or_renamed_files_select_old_and_new_roots(self):
        self.assertEqual(self.paths(["03-GettingStarted/app/old.ts",
                                     "03-GettingStarted/application/new.ts"]),
                         ["03-GettingStarted/app",
                          "03-GettingStarted/application"])

    def test_same_directory_can_have_two_ecosystems(self):
        entries = ci.discover(["app/package.json", "app/requirements.txt"],
                              config())
        self.assertEqual({e["ecosystem"] for e in ci.select(
            entries, ["app/source.py"], config())}, {"npm", "pip"})

    def test_registered_dotnet_helper_consumers_cross_module_boundaries(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([
            "03-GettingStarted/01-first-server/solution/dotnet/app.csproj",
            "03-GettingStarted/samples/python/requirements.txt",
            "04-PracticalImplementation/samples/csharp/src/Calculator/app.csproj",
            "04-PracticalImplementation/samples/typescript/package.json",
        ], cfg)
        chosen = ci.select(
            entries, ["03-GettingStarted/tests/dotnet/ProtocolSmoke.cs"], cfg)
        self.assertEqual({e["ecosystem"] for e in chosen}, {"nuget"})
        self.assertEqual(len(chosen), 2)

    def test_registered_dotnet_suites_preserve_owner_root_working_directory(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        for path, suite in cfg["suites"].items():
            if suite["ecosystem"] != "nuget":
                continue
            entry = next(e for e in ci.discover(
                [path + "/SmokeTests.csproj"], cfg) if e["path"] == path)
            commands = ci.commands_for(entry, ci.ROOT, cfg)
            cwd = ci.working_directory(entry, ci.ROOT, cfg)
            self.assertEqual(cwd, ci.ROOT)
            self.assertEqual((cwd / commands["install"][0][-1]).resolve(),
                             (ci.ROOT / suite["projects"][0]).resolve())
            command = commands["test"][0]
            self.assertEqual((cwd / command[command.index("--project") + 1]).resolve(),
                             (ci.ROOT / path / "SmokeTests.csproj").resolve())

    def test_dotnet_member_changes_select_suite_not_seven_duplicate_runs(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([
            "03-GettingStarted/02-client/solution/server/server.csproj",
            "03-GettingStarted/tests/dotnet/SmokeTests.csproj",
        ], cfg)
        chosen = ci.select(
            entries, ["03-GettingStarted/02-client/solution/server/Program.cs"], cfg)
        self.assertEqual([e["path"] for e in chosen],
                         ["03-GettingStarted/tests/dotnet"])
        member = next(e for e in entries if e["path"].endswith("/server"))
        self.assertEqual(member["validation"], "covered-by-suite")

    def test_dotnet_solution_change_selects_suite(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([], cfg)
        chosen = ci.select(entries, [
            "04-PracticalImplementation/samples/csharp/Calculator.sln"], cfg)
        self.assertEqual([e["path"] for e in chosen], [
            "04-PracticalImplementation/samples/csharp/tests"])

    def test_registered_dotnet_solution_commands_target_git_tracked_paths(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        tracked = set(ci.tracked_files(ci.ROOT))
        solutions = []
        for path, suite in cfg["suites"].items():
            if suite["ecosystem"] != "nuget":
                continue
            entry = next(e for e in ci.discover(
                [path + "/SmokeTests.csproj"], cfg) if e["path"] == path)
            commands = ci.commands_for(entry, ci.ROOT, cfg)
            cwd = ci.working_directory(entry, ci.ROOT, cfg)
            for project in suite["projects"]:
                if not project.endswith(".sln"):
                    continue
                solutions.append(project)
                self.assertIn(project, tracked, f"Untracked solution: {project}")
                for phase in ("install", "build"):
                    targets = {
                        (cwd / command[2]).relative_to(ci.ROOT).as_posix()
                        for command in commands[phase]}
                    self.assertIn(project, targets)
        self.assertTrue(solutions, "No solution commands were checked")

    def test_module11_documentary_and_sql_changes_select_canonical_app(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([
            "11-MCPServerHandsOnLabs/solution/requirements.txt",
            "11-MCPServerHandsOnLabs/solution/requirements-test.txt",
        ], cfg)
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))
        for path in ("11-MCPServerHandsOnLabs/05-MCP-Server/README.md",
                     "11-MCPServerHandsOnLabs/04-Database/schema.sql"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen],
                             ["11-MCPServerHandsOnLabs/solution"])
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [[
            "python", "-m", "pip", "install", "-r", "requirements-test.txt"]])
        self.assertEqual(commands["test"], [["python", "-m", "pytest", "-q"]])

    def test_module05_new_suite_promotes_historical_documentary_root(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([
            "05-AdvancedTopics/requirements.txt",
            "05-AdvancedTopics/requirements-test.txt",
            "05-AdvancedTopics/mcp-oauth2-demo/pom.xml",
        ], cfg)
        chosen = ci.select(entries, [
            "05-AdvancedTopics/web-search-mcp/server.py"], cfg)
        self.assertEqual([e["path"] for e in chosen], ["05-AdvancedTopics"])
        self.assertEqual(chosen[0]["audit_kinds"], ["documentary"])
        self.assertEqual(chosen[0]["validation"], "executable")
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["test"], [
            ["python", "-m", "pytest", "tests", "-q"],
            ["python", "samples/advanced_client.py"],
            ["python", "samples/queue_transport.py"]])
        member = next(e for e in entries if e["path"].endswith("/web-search-mcp"))
        self.assertEqual(member["validation"], "covered-by-suite")

    def test_module03_token_regressions_run_in_shared_npm_suite(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        project = "03-GettingStarted/11-simple-auth/solution/typescript"
        suite = "03-GettingStarted/tests/javascript"
        entries = ci.discover([project + "/package.json"], cfg)
        chosen = ci.select(entries, [project + "/test/token.test.mjs"], cfg)
        self.assertEqual([entry["path"] for entry in chosen], [suite])
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertIn(["npm", "--prefix", str(Path(project)), "test"],
                      commands["test"])

    def test_module03_npm_assignment_and_old_orphan_select_shared_runner(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([
            "03-GettingStarted/15-mcp-apps/code/typescript/package-lock.json",
            "03-GettingStarted/15-mcp-apps/assignment/typescript/my-app/package.json",
        ], cfg)
        for path in (
                "03-GettingStarted/15-mcp-apps/code/typescript/README.md",
                "03-GettingStarted/15-mcp-apps/assignment/typescript/my-app/server.ts"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen],
                             ["03-GettingStarted/tests/javascript"])
        orphan = next(e for e in entries if e["status"] == "orphan-lock")
        self.assertEqual(orphan["suite"], "03-GettingStarted/tests/javascript")

    def test_module03_python_cross_root_helpers_select_single_suite(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([], cfg)
        for path in (
                "03-GettingStarted/11-simple-auth/solution/python/util.py",
                "03-GettingStarted/tests/python/mrtr_fixture.py"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen],
                             ["03-GettingStarted/tests/python"])
        entry = chosen[0]
        self.assertEqual(ci.working_directory(entry, ci.ROOT, cfg), ci.ROOT)
        cfg_commands = cfg["commands"][entry["path"]]
        self.assertEqual(cfg_commands["test"], [[
            "python", "-m", "pytest", "-q",
            "03-GettingStarted/tests/python", "03-GettingStarted/samples/python"]])

    def test_removed_sampling_roots_are_not_discovered_or_selected(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([], cfg)
        self.assertFalse(any("/14-sampling/" in e["path"] for e in entries))
        chosen = ci.select(entries, [
            "03-GettingStarted/14-sampling/code/python/server.py",
            "03-GettingStarted/14-sampling/solution/python/requirements.txt",
        ], cfg)
        self.assertEqual(chosen, [])

    def test_module03_standalone_clients_select_their_native_proof_suites(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        entries = ci.discover([
            "03-GettingStarted/02-client/solution/java/pom.xml"], cfg)
        expected = {
            "typescript.ts": "03-GettingStarted/tests/javascript",
            "csharp.cs": "03-GettingStarted/tests/dotnet",
            "java.java": "03-GettingStarted/02-client/solution/java",
            "python.py": "03-GettingStarted/tests/python",
        }
        for suffix, suite in expected.items():
            path = "03-GettingStarted/02-client/client_example_" + suffix
            with self.subTest(path=path):
                chosen = ci.select(entries, [path], cfg)
                self.assertEqual([e["path"] for e in chosen], [suite])

    def test_module10_labs_select_root_suite_and_removed_inspectors_do_not_linger(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        module = "10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit"
        entries = ci.discover([module + "/pyproject.toml", module + "/uv.lock"], cfg)
        for lab in cfg["suites"][module]["members"]:
            chosen = ci.select(entries, [lab + "/server.py"], cfg)
            self.assertEqual([e["path"] for e in chosen], [module])
        self.assertFalse(any(e["path"].endswith("/inspector") for e in entries))
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [
            ["python", "-m", "pip", "install", ".[dev]"],
            ["python", "-m", "playwright", "install", "chromium"]])
        self.assertEqual(commands["test"], [["python", "-m", "pytest", "-q", "tests"]])
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))

    def test_module04_node_siblings_install_and_run_one_shared_suite(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        base = "04-PracticalImplementation/samples"
        entries = ci.discover([base + "/javascript/package.json",
                               base + "/typescript/package.json"], cfg)
        sibling = next(e for e in entries if e["path"] == base + "/typescript")
        self.assertEqual(sibling["validation"], "covered-by-suite")
        self.assertEqual(sibling["suite"], base + "/javascript")
        for path in (base + "/javascript/protocol.test.mjs",
                     base + "/typescript/src/index.ts"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen], [base + "/javascript"])
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [
            ["npm", "ci", "--no-audit", "--no-fund"],
            ["npm", "--prefix", "../typescript", "ci", "--no-audit", "--no-fund"]])
        self.assertEqual(commands["build"], [
            ["node", "--check", "index.js"],
            ["node", "--check", "protocol.test.mjs"],
            ["npm", "--prefix", "../typescript", "run", "build"]])
        self.assertEqual(commands["test"], [["npm", "test"]])
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg),
                         ci.ROOT / base / "javascript")

    def test_module04_python_and_manifestless_labs_share_one_suite(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        sample = "04-PracticalImplementation/samples/python"
        pagination = "04-PracticalImplementation/pagination"
        caching = "04-PracticalImplementation/caching"
        entries = ci.discover([
            sample + "/requirements.txt",
            sample + "/requirements-test.txt",
            pagination + "/server.py", pagination + "/client.py",
            caching + "/server.py", caching + "/README.md"], cfg)
        for path in (sample + "/server.py", pagination + "/client.py",
                     caching + "/server.py", caching + "/README.md"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen], [sample])
        self.assertIn(pagination, chosen[0]["inputs"])
        self.assertIn(caching, chosen[0]["inputs"])
        self.assertFalse(any(e["path"] in (pagination, caching) for e in entries))
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [[
            "python", "-m", "pip", "install", "-r", "requirements-test.txt"]])
        self.assertEqual(commands["build"], [[
            "python", "-m", "compileall", "-q", "server.py", "client.py",
            "tests", "../../pagination", "../../caching"]])
        self.assertEqual(commands["test"], [[
            "python", "-m", "pytest", "-q", "tests"]])
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg),
                         ci.ROOT / sample)
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))

    def test_module06_restores_tests_and_runs_real_client_from_repository_root(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        sample = "06-CommunityContributions/samples/python"
        entries = ci.discover([sample + "/requirements.txt",
                               sample + "/requirements-test.txt"], cfg)
        for path in (sample + "/csv_server.py",
                     "06-CommunityContributions/README.md"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen], [sample])
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg), ci.ROOT)
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [[
            "python", "-m", "pip", "install", "-r",
            sample + "/requirements-test.txt"]])
        self.assertEqual(commands["build"], [[
            "python", "-m", "compileall", "-q", sample]])
        self.assertEqual(commands["test"], [
            ["python", "-m", "pytest", "-q", sample],
            ["python", sample + "/client.py"]])
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))

    def test_module07_restores_and_runs_native_scenarios_and_client(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        sample = "07-LessonsfromEarlyAdoption/samples/python"
        entries = ci.discover([sample + "/requirements.txt",
                               sample + "/requirements-test.txt"], cfg)
        chosen = ci.select(entries, [sample + "/tests/test_scenarios.py"], cfg)
        self.assertEqual([e["path"] for e in chosen], [sample])
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg), ci.ROOT)
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [[
            "python", "-m", "pip", "install", "-r",
            sample + "/requirements-test.txt"]])
        self.assertEqual(commands["build"], [[
            "python", "-m", "compileall", "-q", sample]])
        self.assertEqual(commands["test"], [
            ["python", "-m", "pytest", sample + "/tests", "-q"],
            ["python", sample + "/client.py"]])
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))

    def test_module08_runs_both_native_unittest_subtrees_in_one_job(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        sample = "08-BestPractices/samples/python"
        reliability = "08-BestPractices/reliability-sidecars/python"
        entries = ci.discover([sample + "/requirements.txt"], cfg)
        for path in (sample + "/server.py", reliability + "/test_reliability.py"):
            chosen = ci.select(entries, [path], cfg)
            self.assertEqual([e["path"] for e in chosen], [sample])
        member = next(e for e in entries if e["path"] == reliability)
        self.assertEqual(member["validation"], "covered-by-suite")
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg), ci.ROOT)
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [[
            "python", "-m", "pip", "install", "-r", sample + "/requirements.txt"]])
        self.assertEqual(commands["build"], [[
            "python", "-m", "compileall", "-q", sample, reliability]])
        self.assertEqual(commands["test"], [
            ["python", "-m", "unittest", "discover", "-s", sample,
             "-p", "test_*.py", "-v"],
            ["python", "-m", "unittest", "discover", "-s", reliability,
             "-p", "test_*.py", "-v"]])
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))

    def test_stateless_shared_wire_changes_select_all_three_real_samples(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(encoding="utf-8"))
        base = "03-GettingStarted/17-stateless-core"
        manifests = [f"{base}/solution/{language}/{manifest}" for language, manifest in (
            ("python", "requirements.txt"), ("typescript", "package.json"),
            ("dotnet", "Stateless.csproj"))]
        entries = ci.discover(manifests, cfg)
        expected = sorted(str(Path(path).parent).replace("\\", "/") for path in manifests)
        for changed in ("03-GettingStarted/tests/modern_wire.py", f"{base}/test_protocol.py"):
            chosen = ci.select(entries, [changed], cfg)
            self.assertEqual([entry["path"] for entry in chosen], expected)
            for entry in chosen:
                self.assertEqual(ci.working_directory(entry, ci.ROOT, cfg), ci.ROOT / entry["path"])
                self.assertTrue(ci.commands_for(entry, ci.ROOT, cfg)["test"])

    def test_mrtr_and_shared_wire_changes_select_their_language_variants(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(encoding="utf-8"))
        base = "03-GettingStarted/18-multi-round-trip"
        manifests = [f"03-GettingStarted/{lesson}/solution/{language}/{manifest}"
                     for lesson in ("17-stateless-core", "18-multi-round-trip")
                     for language, manifest in (
                         ("python", "requirements.txt"), ("typescript", "package.json"),
                         ("dotnet", "Stateless.csproj" if lesson == "17-stateless-core" else "MultiRoundTrip.csproj"))]
        entries = ci.discover(manifests, cfg)
        shared = ci.select(entries, ["03-GettingStarted/tests/modern_wire.py"], cfg)
        self.assertEqual(len(shared), 6)
        chosen = ci.select(entries, [f"{base}/test_protocol.py"], cfg)
        self.assertEqual([entry["path"] for entry in chosen], [
            f"{base}/solution/{language}" for language in ("dotnet", "python", "typescript")])
        for entry in chosen:
            self.assertEqual(ci.working_directory(entry, ci.ROOT, cfg), ci.ROOT / entry["path"])
            self.assertTrue(ci.commands_for(entry, ci.ROOT, cfg)["test"])

    def test_subscriptions_lab_runs_its_own_unittest_suite(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(encoding="utf-8"))
        lesson = "03-GettingStarted/19-subscriptions"
        solution = lesson + "/solution/python"
        entries = ci.discover([solution + "/requirements.txt"], cfg)
        for changed in (solution + "/server.py", lesson + "/README.md"):
            chosen = ci.select(entries, [changed], cfg)
            self.assertEqual([entry["path"] for entry in chosen], [solution])
        self.assertEqual(ci.select(entries, ["03-GettingStarted/tests/modern_wire.py"], cfg), [])
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg), ci.ROOT / solution)
        self.assertEqual(ci.commands_for(chosen[0], ci.ROOT, cfg)["test"], [[
            "python", "-W", "error", "-m", "unittest", "-v", "test_subscriptions"]])
        ci.dependabot_coverage(entries, (
            ci.ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))

    def test_module09_uses_native_unittest_from_repository_root(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        sample = "09-CaseStudy/docs-mcp/solution/python"
        entries = ci.discover([sample + "/requirements.txt"], cfg)
        chosen = ci.select(entries, [sample + "/test_client.py"], cfg)
        self.assertEqual([e["path"] for e in chosen], [sample])
        self.assertEqual(ci.working_directory(chosen[0], ci.ROOT, cfg), ci.ROOT)
        commands = ci.commands_for(chosen[0], ci.ROOT, cfg)
        self.assertEqual(commands["install"], [
            ["python", "-m", "pip", "install", "-r", sample + "/requirements.txt"],
            ["python", "-m", "pip", "check"]])
        self.assertEqual(commands["build"], [[
            "python", "-m", "compileall", "-q", sample]])
        self.assertEqual(commands["test"], [[
            "python", "-m", "unittest", "discover", "-s", sample,
            "-p", "test_*.py", "-v"]])

    def test_remote_capture_changes_select_offline_migration_tests(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(encoding="utf-8"))
        lesson = "03-GettingStarted/20-migrate-legacy-peer"
        sample = lesson + "/solution/python"
        entries = ci.discover([sample + "/requirements.txt"], cfg)
        chosen = ci.select(entries, [
            lesson + "/remote-observations/2026-12-05-learn-explicit-legacy.json"
        ], cfg)
        self.assertEqual([entry["path"] for entry in chosen], [sample])
        self.assertEqual(ci.commands_for(chosen[0], ci.ROOT, cfg)["test"], [
            ["python", "-W", "error", "-m", "unittest", "-v", "test_migration"]
        ])

    def test_real_git_diff_tracks_both_sides_of_renamed_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=CI test", "-c",
                     "user.email=ci@example.invalid", *args],
                    cwd=root, text=True, stderr=subprocess.PIPE).strip()

            git("init", "--quiet")
            for path in ("old", "new"):
                (root / path).mkdir()
                (root / path / "package.json").write_text("{}", encoding="utf-8")
            (root / "old" / "source.js").write_text("content", encoding="utf-8")
            git("add", ".")
            git("commit", "--quiet", "-m", "Fixture base")
            base = git("rev-parse", "HEAD")
            git("mv", "old/source.js", "new/source.js")
            git("commit", "--quiet", "-m", "Fixture rename")
            changed = ci.changed_files(root, base, git("rev-parse", "HEAD"))
            self.assertEqual(set(changed), {"old/source.js", "new/source.js"})
            entries = ci.discover(["old/package.json", "new/package.json"], config())
            self.assertEqual(len(ci.select(entries, changed, config())), 2)

    def test_git_diff_includes_both_sides_of_rename(self):
        with patch.object(ci.subprocess, "run", return_value=
                          subprocess.CompletedProcess([], 0, b"old/a\0new/a\0")) as run:
            self.assertEqual(ci.changed_files(Path("."), "a" * 40, "b" * 40),
                             ["old/a", "new/a"])
            self.assertIn("--no-renames", run.call_args.args[0])

    def test_invalid_revision_is_not_interpolated(self):
        with self.assertRaisesRegex(ValueError, "SHA"):
            ci.changed_files(Path("."), "--output=unsafe", "b" * 40)


class InventoryTests(unittest.TestCase):
    def test_orphan_locks_and_missing_candidate_manifests_are_visible(self):
        entries = ci.discover(["app/package-lock.json", "rust/Cargo.lock"],
                              config(["lesson/python"]))
        self.assertEqual({e["path"]: e["status"] for e in entries},
                         {"app": "orphan-lock", "rust": "orphan-lock",
                          "lesson/python": "missing-manifest"})
        self.assertEqual(len(ci.select(entries, [], config(), full=True)), 3)

    def test_documentary_dependency_is_covered_but_not_executed(self):
        cfg = config()
        cfg["audit_candidates"]["documentary"] = ["05-AdvancedTopics"]
        entries = ci.discover(["05-AdvancedTopics/requirements.txt"], cfg)
        self.assertEqual(entries[0]["validation"], "dependency-only")
        self.assertEqual(ci.select(entries, [], cfg, full=True), [])
        ci.dependabot_coverage(entries, """updates:
  - package-ecosystem: pip
    directories:
      - "/05-AdvancedTopics/**"
""")
        with self.assertRaisesRegex(ValueError, "pip:05-AdvancedTopics"):
            ci.dependabot_coverage(entries, "")

    def test_documentary_orphan_lock_still_fails_instead_of_being_excluded(self):
        cfg = config()
        cfg["audit_candidates"]["documentary"] = ["inspector"]
        entries = ci.discover(["inspector/package-lock.json"], cfg)
        self.assertEqual(len(ci.select(entries, [], cfg, full=True)), 1)
        with self.assertRaisesRegex(ValueError, "orphan-lock"):
            ci.commands_for(entries[0], ci.ROOT, cfg)

    def test_every_supported_manifest_and_lock_is_detected(self):
        paths = ["a/package.json", "b/package-lock.json", "c/requirements-dev.txt",
                 "d/pyproject.toml", "e/uv.lock", "f/app.csproj",
                 "g/packages.lock.json", "h/pom.xml", "i/Cargo.toml",
                 "j/Cargo.lock"]
        self.assertEqual(len(ci.discover(paths, config())), len(paths))

    def test_new_manifest_outside_dependabot_globs_fails(self):
        entries = ci.discover(["12-NewTopic/app/package.json"], config())
        with self.assertRaisesRegex(ValueError, "12-NewTopic"):
            ci.dependabot_coverage(entries, """updates:
  - package-ecosystem: npm
    directories:
      - "/03-GettingStarted/**"
""")

    def test_audit_mapping_has_unique_candidates(self):
        cfg = json.loads((ci.ROOT / ".github/samples.json").read_text(
            encoding="utf-8"))
        paths = [path for paths in cfg["audit_candidates"].values()
                 for path in paths]
        self.assertEqual(len(paths), len(set(paths)))


class ExecutionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.sample = self.root / "sample"
        self.sample.mkdir()

    def entry(self, manifest):
        return ci.discover(["sample/" + manifest], config())[0]

    def test_missing_npm_test_fails_before_install(self):
        (self.sample / "package.json").write_text(
            '{"scripts":{"build":"tsc"}}', encoding="utf-8")
        with patch.object(ci, "execute") as execute:
            with self.assertRaisesRegex(ValueError, "npm run test"):
                ci.run(self.entry("package.json"), self.root, config())
            execute.assert_not_called()

    def test_orphan_is_not_treated_as_an_application(self):
        with self.assertRaisesRegex(ValueError, "orphan-lock"):
            ci.commands_for(self.entry("package-lock.json"), self.root, config())

    def test_non_test_dotnet_project_does_not_pass_without_tests(self):
        (self.sample / "app.csproj").write_text(
            '<Project Sdk="Microsoft.NET.Sdk"/>', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "test-project"):
            ci.commands_for(self.entry("app.csproj"), self.root, config())

    def test_dotnet_zero_test_success_is_a_failure(self):
        with patch.object(ci, "execute"):
            with self.assertRaisesRegex(ValueError, "zero tests"):
                ci.run_dotnet_tests(["dotnet", "test", "Tests.csproj"],
                                    self.sample)

    def test_dotnet_requires_fresh_executed_trx_results(self):
        def write_results(command, directory):
            results = Path(command[command.index("--results-directory") + 1])
            (results / "test.trx").write_text(
                '<TestRun xmlns="http://microsoft.com/schemas/VisualStudio/'
                'TeamTest/2010"><ResultSummary><Counters executed="2"/>'
                '</ResultSummary></TestRun>', encoding="utf-8")

        with patch.object(ci, "execute", side_effect=write_results):
            ci.run_dotnet_tests(["dotnet", "test", "Tests.csproj"], self.sample)

    def test_dotnet_console_suite_builds_members_and_runner_before_execution(self):
        cfg = config()
        cfg["suites"] = {"sample": {
            "ecosystem": "nuget", "members": ["server"],
            "projects": ["server/server.csproj", "sample/SmokeTests.csproj"],
            "runner": "SmokeTests.csproj"}}
        commands = ci.commands_for(self.entry("SmokeTests.csproj"), self.root, cfg)
        self.assertEqual(len(commands["install"]), 2)
        self.assertEqual(len(commands["build"]), 2)
        self.assertIn("--no-build", commands["test"][0])
        self.assertEqual(commands["test"][0][:2], ["dotnet", "run"])

    def npm_suite(self):
        cfg = config()
        cfg["suites"] = {"tests/javascript": {
            "ecosystem": "npm", "working_directory": ".",
            "manifest_required": False, "members": ["client", "plain"],
            "projects": ["client", "plain"], "test_projects": ["client"],
            "build_checks": {"plain": ["node", "--check", "plain/index.js"]},
            "runner": "tests/javascript/protocol.test.mjs"}}
        (self.root / "tests" / "javascript").mkdir(parents=True)
        (self.root / "tests" / "javascript" / "protocol.test.mjs").write_text(
            "", encoding="utf-8")
        (self.root / "client").mkdir()
        (self.root / "client" / "package.json").write_text(
            '{"scripts":{"build":"tsc","test":"node --test"}}', encoding="utf-8")
        (self.root / "plain").mkdir()
        (self.root / "plain" / "package.json").write_text("{}", encoding="utf-8")
        entry = next(e for e in ci.discover([], cfg)
                     if e["path"] == "tests/javascript")
        return cfg, entry

    def test_shared_npm_runner_restores_every_project_and_runs_unique_tests(self):
        cfg, entry = self.npm_suite()
        commands = ci.commands_for(entry, self.root, cfg)
        self.assertEqual(len(commands["install"]), 2)
        self.assertEqual(len(commands["build"]), 2)
        self.assertEqual(len(commands["test"]), 2)
        self.assertIn(["node", "--check", "plain/index.js"], commands["build"])
        self.assertEqual(commands["test"][-1], [
            "node", "--test",
            str(Path("tests") / "javascript" / "protocol.test.mjs")])
        self.assertEqual(ci.working_directory(entry, self.root, cfg), self.root)

    def test_shared_npm_runner_cannot_hide_orphan_member_manifest(self):
        cfg, entry = self.npm_suite()
        (self.root / "plain" / "package.json").unlink()
        with self.assertRaisesRegex(ValueError, "missing npm suite member manifest"):
            ci.commands_for(entry, self.root, cfg)

    def test_shared_npm_runner_never_silently_skips_missing_build(self):
        cfg, entry = self.npm_suite()
        cfg["suites"]["tests/javascript"]["build_checks"] = {}
        with self.assertRaisesRegex(ValueError, "npm build command is missing"):
            ci.commands_for(entry, self.root, cfg)

    def test_shared_npm_runner_rejects_unmatched_test_project_instead_of_skipping(self):
        cfg, entry = self.npm_suite()
        cfg["suites"]["tests/javascript"]["test_projects"].append("typo")
        with self.assertRaisesRegex(ValueError, "mappings lack projects: typo"):
            ci.commands_for(entry, self.root, cfg)

    def test_cargo_zero_tests_is_a_failure(self):
        entry = self.entry("Cargo.toml")
        with patch.object(ci, "execute", return_value=
                          subprocess.CompletedProcess([], 0, "0 tests\n")):
            with self.assertRaisesRegex(ValueError, "zero tests"):
                ci.run(entry, self.root, config())

    def test_maven_clean_build_and_verify_require_tests(self):
        commands = ci.commands_for(self.entry("pom.xml"), self.root, config())
        self.assertEqual(commands["build"], [[
            "mvn", "-B", "-ntp", "clean", "package", "-DskipTests"]])
        self.assertEqual(commands["test"], [[
            "mvn", "-B", "-ntp", "verify", "-DfailIfNoTests=true"]])

    def test_native_test_failure_is_not_swallowed(self):
        (self.sample / "package.json").write_text(
            '{"scripts":{"build":"tsc","test":"node --test"}}', encoding="utf-8")
        with patch.object(ci, "execute", side_effect=[
                None, None, subprocess.CalledProcessError(1, ["npm", "test"])]):
            with self.assertRaises(subprocess.CalledProcessError):
                ci.run(self.entry("package.json"), self.root, config())

    def test_unittest_empty_discovery_native_failure_is_propagated(self):
        command = [ci.sys.executable, "-m", "unittest", "discover",
                   "-s", str(self.sample), "-p", "test_*.py", "-v"]
        cfg = config()
        cfg["commands"] = {"sample": {
            "install": [[ci.sys.executable, "-c", "pass"]],
            "build": [[ci.sys.executable, "-c", "pass"]],
            "test": [command]}}
        with self.assertRaises(subprocess.CalledProcessError) as error:
            ci.run(self.entry("requirements.txt"), self.root, cfg)
        self.assertEqual(error.exception.returncode, 5)

    def test_custom_commands_require_all_three_real_phases(self):
        cfg = config()
        cfg["commands"] = {"sample": {"install": [["tool", "install"]],
                                       "build": [], "test": [["tool", "test"]]}}
        with self.assertRaisesRegex(ValueError, "command arrays"):
            ci.commands_for(self.entry("requirements.txt"), self.root, cfg)

    def test_python_zero_collection_exit_code_is_propagated(self):
        (self.sample / "requirements.txt").write_text("", encoding="utf-8")
        with patch.object(ci, "execute", side_effect=[
                None, None, None,
                subprocess.CalledProcessError(5, ["python", "-m", "pytest"])]):
            with self.assertRaises(subprocess.CalledProcessError) as error:
                ci.run(self.entry("requirements.txt"), self.root, config())
            self.assertEqual(error.exception.returncode, 5)


if __name__ == "__main__":
    unittest.main()
