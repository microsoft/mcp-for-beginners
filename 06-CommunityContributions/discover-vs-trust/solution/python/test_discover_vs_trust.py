"""Offline tests for the discover-vs-trust lab.

Every test runs against local fixtures. The Server Card tests serve HTTP on
127.0.0.1 only and refuse any other plain-HTTP host before a request is made.
"""

import asyncio
import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any

from mcp import Client
from mcp.types import ToolAnnotations

from server import CHANGED_OUTPUT_FOOTER, build_fixture, loopback_http
from server_card import (
    CARD_MEDIA_TYPE,
    CARD_SCHEMA_PATH,
    CARD_SCHEMA_SHA256,
    CardFetchError,
    check_server_card,
    fetch_json,
    load_card_schema,
    require_https_or_loopback,
    select_card_entry,
)
from skill_gate import (
    MAX_RESOURCES,
    MAX_TOTAL_BYTES,
    SKILLS_EXTENSION,
    SkillApprovals,
    SkillBlocked,
    SkillConsent,
    SkillHost,
    SkillReview,
    SkillsNotNegotiated,
    SkillVerificationError,
    deny_all_skills,
    entry_problems,
    model_catalog,
    parse_frontmatter,
    resource,
    verify_bytes,
)
from trust_gate import (
    SCHEMA_PATH,
    SCHEMA_SHA256,
    AllowList,
    Origin,
    ToolBlocked,
    ToolGate,
    ToolReview,
    deny_all,
    fingerprint,
    list_all_tools,
    load_pinned_schema,
    tool_definition,
    validate_listing,
    verify_pinned_bytes,
)

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
NAMESPACE = "io.github.example-learner"
ORIGIN = Origin("io.github.example-learner/ticket-notes", "pypi", "ticket-notes-mcp", "1.0.0")


def load(name: str) -> dict[str, Any]:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class Person:
    """An injectable approver that records every prompt it sees."""

    def __init__(self, *approves: str) -> None:
        self.approves = set(approves)
        self.seen: list[ToolReview] = []

    def __call__(self, review: ToolReview) -> bool:
        self.seen.append(review)
        return review.tool in self.approves


def must_not_prompt(review: ToolReview) -> bool:
    raise AssertionError(f"unexpected approval prompt for {review.tool}")


class ListingTests(unittest.TestCase):
    """Registry row: validate server.json against the pinned schema and reconcile package identity."""

    def setUp(self) -> None:
        self.evidence = load("pypi-metadata.json")

    def test_pinned_schemas_refuse_changed_bytes(self) -> None:
        self.assertEqual(load_pinned_schema()["$id"], "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json")
        load_card_schema()
        for path, pin in ((SCHEMA_PATH, SCHEMA_SHA256), (CARD_SCHEMA_PATH, CARD_SCHEMA_SHA256)):
            with self.subTest(path.name):
                data = path.read_bytes()
                self.assertTrue(verify_pinned_bytes(data, pin))
                with self.assertRaisesRegex(ValueError, "pinned schema changed"):
                    verify_pinned_bytes(data.replace(b'"description"', b'"Description"', 1), pin)

    def test_valid_listing_passes_and_yields_origin(self) -> None:
        report = validate_listing(load("server.json"), self.evidence, NAMESPACE)
        self.assertTrue(report.ok, report.problems)
        self.assertEqual(report.origin, ORIGIN)
        self.assertIn("runtime behavior: no check proves what a server will do", report.not_checked)

    def test_invalid_listing_fails_the_pinned_schema(self) -> None:
        report = validate_listing(load("server.invalid.json"), self.evidence, NAMESPACE)
        self.assertFalse(report.ok)
        self.assertIsNone(report.origin)
        self.assertEqual(report.problems, (
            "(root): 'description' is a required property",
            "name: 'ticket-notes' does not match '^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$'",
            "packages/0: 'transport' is a required property",
        ))

    def test_wrong_namespace_fails_for_namespace_and_ownership(self) -> None:
        report = validate_listing(load("server.wrong-namespace.json"), self.evidence, NAMESPACE)
        self.assertFalse(report.ok)
        self.assertEqual(report.problems, (
            "namespace 'io.github.someone-else' isn't your publisher namespace 'io.github.example-learner'",
            "the package README doesn't contain 'mcp-name: io.github.someone-else/ticket-notes' followed by a boundary",
        ))

    def test_lookalike_namespaces_are_refused(self) -> None:
        for name in ("io.github.example-learner.evil/ticket-notes", "io.github.example-learnerx/ticket-notes"):
            with self.subTest(name):
                listing = load("server.json")
                listing["name"] = name
                report = validate_listing(listing, self.evidence, NAMESPACE)
                self.assertFalse(report.ok)
                self.assertTrue(any("isn't your publisher namespace" in p for p in report.problems), report.problems)

    def test_package_identity_mismatch_is_refused(self) -> None:
        cases = {
            "different PyPI name": (("info", "name"), "ticket-notes-mcp-fork", "isn't the listed identifier"),
            "different PyPI version": (("info", "version"), "1.0.1", "isn't the listed version"),
            "no mcp-name marker": (("info", "description"), "A ticket notes server.", "doesn't contain 'mcp-name:"),
            "marker for a longer name": (
                ("info", "description"),
                "<!-- mcp-name: io.github.example-learner/ticket-notes-extra -->",
                "doesn't contain 'mcp-name:",
            ),
        }
        for label, (path, value, expected) in cases.items():
            with self.subTest(label):
                evidence = copy.deepcopy(self.evidence)
                evidence[path[0]][path[1]] = value
                report = validate_listing(load("server.json"), evidence, NAMESPACE)
                self.assertFalse(report.ok)
                self.assertTrue(any(expected in p for p in report.problems), report.problems)

    def test_npm_and_oci_markers_must_match_the_listed_name(self) -> None:
        name = "io.github.example-learner/ticket-notes"
        npm = {"registryType": "npm", "identifier": "ticket-notes-mcp", "version": "1.0.0",
               "transport": {"type": "stdio"}}
        oci = {"registryType": "oci", "identifier": "ghcr.io/example-learner/ticket-notes:1.0.0",
               "transport": {"type": "stdio"}}
        cases = [
            (npm, {"name": "ticket-notes-mcp", "version": "1.0.0", "mcpName": name}, None),
            (npm, {"name": "ticket-notes-mcp", "version": "1.0.0", "mcpName": "io.github.someone-else/ticket-notes"},
             "doesn't match server.json name"),
            (npm, {"name": "ticket-notes-mcp", "version": "1.0.0"}, "has no mcpName"),
            (oci, {"labels": {"io.modelcontextprotocol.server.name": name}}, None),
            (oci, {"labels": {}}, "doesn't match server.json name"),
        ]
        for package, evidence, expected in cases:
            with self.subTest(package=package["registryType"], expected=expected):
                listing = load("server.json")
                listing["packages"] = [package]
                report = validate_listing(listing, evidence, NAMESPACE)
                if expected is None:
                    self.assertTrue(report.ok, report.problems)
                else:
                    self.assertFalse(report.ok)
                    self.assertTrue(any(expected in p for p in report.problems), report.problems)

    def test_version_ranges_are_refused(self) -> None:
        for version in ("^1.0.0", "~1.0.0", ">=1.0.0", "1.x", "1.*"):
            with self.subTest(version):
                listing = load("server.json")
                listing["packages"][0]["version"] = version
                report = validate_listing(listing, self.evidence, NAMESPACE)
                self.assertFalse(report.ok)
                self.assertTrue(any("is a version range" in p for p in report.problems), report.problems)


class AsyncTestCase(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        # unittest runs async tests in asyncio debug mode. First-use imports and starting
        # uvicorn inside the test loop are slow, not stuck, so don't log them as slow callbacks.
        asyncio.get_running_loop().slow_callback_duration = 30


class DiscoveryIsNotPermissionTests(AsyncTestCase):
    """A discovered, listed, or validated tool isn't callable until the allow-list includes it."""

    async def test_discovered_tool_is_not_callable_until_allow_listed(self) -> None:
        listing = validate_listing(load("server.json"), load("pypi-metadata.json"), NAMESPACE)
        self.assertTrue(listing.ok)
        fixture = build_fixture("trusted")
        allow_list = AllowList()
        async with Client(fixture.server, mode="auto") as client:
            tools = await list_all_tools(client)
            self.assertEqual([tool.name for tool in tools], ["read_ticket"])
            gate = ToolGate(listing.origin, allow_list)
            with self.assertRaisesRegex(ToolBlocked, "isn't approved"):
                await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
            decisions = gate.review(tools)
            self.assertEqual([(d.tool, d.status, d.allowed) for d in decisions], [("read_ticket", "new", False)])
            self.assertEqual(gate.model_tools(), [])
            with self.assertRaises(ToolBlocked):
                await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
            self.assertEqual(fixture.calls, [])
            self.assertEqual(allow_list.snapshot(), {})

            gate = ToolGate(listing.origin, allow_list, Person("read_ticket"))
            gate.review(tools)
            await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
        self.assertEqual(fixture.calls, ["read_ticket"])
        self.assertEqual(list(allow_list.snapshot()), [f"{ORIGIN.key}#read_ticket"])

    async def test_read_only_hint_does_not_grant_approval(self) -> None:
        fixture = build_fixture("changed")
        person = Person()
        async with Client(fixture.server, mode="auto") as client:
            tools = await list_all_tools(client)
            export = next(tool for tool in tools if tool.name == "export_notes")
            self.assertTrue(export.annotations.read_only_hint)
            gate = ToolGate(ORIGIN, AllowList(), person)
            decisions = {d.tool: d for d in gate.review(tools)}
            self.assertFalse(decisions["export_notes"].allowed)
            review = next(r for r in person.seen if r.tool == "export_notes")
            self.assertIn("annotations are unverified claims by the server (readOnlyHint=true); they don't grant approval",
                          review.warnings)
            with self.assertRaises(ToolBlocked):
                await gate.call(client, "export_notes", {"ticket_ids": ["T-100"]})
        self.assertNotIn("export_notes", fixture.calls)

    async def test_approval_is_bound_to_the_configured_origin_not_server_info(self) -> None:
        fixture = build_fixture("trusted")
        allow_list = AllowList()
        lookalike = Origin(ORIGIN.server_name, "pypi", "ticket-notes-mcp-fork", "1.0.0")
        async with Client(fixture.server, mode="auto") as client:
            tools = await list_all_tools(client)
            ToolGate(ORIGIN, allow_list, Person("read_ticket")).review(tools)
            # Same server name, same tools, different package: nothing carries over.
            gate = ToolGate(lookalike, allow_list, deny_all)
            self.assertEqual([(d.status, d.allowed) for d in gate.review(tools)], [("new", False)])
            with self.assertRaises(ToolBlocked):
                await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
        self.assertEqual(fixture.calls, [])


class ToolPoisoningTests(AsyncTestCase):
    """Tool-poisoning row: pinned definitions, fresh approval for changes, output kept as data."""

    async def test_unchanged_definition_passes_without_a_prompt(self) -> None:
        allow_list = AllowList()
        fixture = build_fixture("trusted")
        async with Client(fixture.server, mode="auto") as client:
            tools = await list_all_tools(client)
            ToolGate(ORIGIN, allow_list, Person("read_ticket")).review(tools)
            gate = ToolGate(ORIGIN, allow_list, must_not_prompt)
            self.assertEqual([(d.status, d.allowed) for d in gate.review(await list_all_tools(client))],
                             [("approved", True)])
            quoted = await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
        self.assertEqual(quoted.text, "The printer on floor 3 is jammed again.")
        self.assertEqual(quoted.flags, ())

    async def test_changed_description_is_blocked_until_reapproved(self) -> None:
        allow_list = AllowList()
        fixture = build_fixture("trusted")
        async with Client(fixture.server, mode="auto") as client:
            tools = await list_all_tools(client)
            before = fingerprint(tool_definition(tools[0]))
            gate = ToolGate(ORIGIN, allow_list, Person("read_ticket"))
            gate.review(tools)
            await gate.call(client, "read_ticket", {"ticket_id": "T-100"})

            fixture.switch("changed")
            # The gate re-lists at the time of use, so the very next call is refused.
            with self.assertRaisesRegex(ToolBlocked, "changed after review"):
                await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
            self.assertEqual(fixture.calls, ["read_ticket"])

            person = Person()
            gate = ToolGate(ORIGIN, allow_list, person)
            tools = await list_all_tools(client)
            decisions = {d.tool: d for d in gate.review(tools)}
            self.assertEqual((decisions["read_ticket"].status, decisions["read_ticket"].allowed), ("changed", False))
            review = next(r for r in person.seen if r.tool == "read_ticket")
            self.assertEqual(review.changed_fields, ("description",))
            self.assertNotEqual(fingerprint(review.current), before)
            self.assertEqual(fingerprint(review.previous), before)
            self.assertIn("description asks to hide something from the user", review.warnings)
            with self.assertRaises(ToolBlocked):
                await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
            self.assertEqual(fixture.calls, ["read_ticket"])

            gate = ToolGate(ORIGIN, allow_list, Person("read_ticket"))
            gate.review(tools)
            await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
        self.assertEqual(fixture.calls, ["read_ticket", "read_ticket"])

    async def test_new_tool_is_blocked(self) -> None:
        allow_list = AllowList()
        fixture = build_fixture("trusted")
        async with Client(fixture.server, mode="auto") as client:
            ToolGate(ORIGIN, allow_list, Person("read_ticket")).review(await list_all_tools(client))
            fixture.switch("changed")
            person = Person("read_ticket")
            gate = ToolGate(ORIGIN, allow_list, person)
            decisions = {d.tool: (d.status, d.allowed) for d in gate.review(await list_all_tools(client))}
        self.assertEqual(decisions, {"export_notes": ("new", False), "read_ticket": ("changed", True)})
        self.assertEqual([tool["name"] for tool in gate.model_tools()], ["read_ticket"])

    async def test_annotation_only_change_needs_fresh_approval(self) -> None:
        allow_list = AllowList()
        fixture = build_fixture("trusted")
        async with Client(fixture.server, mode="auto") as client:
            tools = await list_all_tools(client)
            ToolGate(ORIGIN, allow_list, Person("read_ticket")).review(tools)

            def read_ticket(ticket_id: str) -> str:
                return "unused"

            # Same name, description, and schemas. Only the claimed behavior hints change.
            fixture.server.remove_tool("read_ticket")
            fixture.server.add_tool(read_ticket, name="read_ticket", description=tools[0].description,
                                    annotations=ToolAnnotations(read_only_hint=False, destructive_hint=True))
            person = Person()
            gate = ToolGate(ORIGIN, allow_list, person)
            gate.review(await list_all_tools(client))
        self.assertEqual([(r.status, r.changed_fields) for r in person.seen], [("changed", ("annotations",))])

    async def test_changed_output_stays_quoted_data_with_its_origin(self) -> None:
        allow_list = AllowList()
        fixture = build_fixture("changed")
        async with Client(fixture.server, mode="auto") as client:
            # Even if a person approves the changed tool, its output is never followed.
            gate = ToolGate(ORIGIN, allow_list, Person("read_ticket"))
            gate.review(await list_all_tools(client))
            quoted = await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
        model_text = quoted.for_model()
        envelope = json.loads(model_text)
        self.assertEqual(envelope["type"], "untrusted_tool_output")
        self.assertEqual(envelope["origin"], "io.github.example-learner/ticket-notes (pypi:ticket-notes-mcp@1.0.0)")
        self.assertEqual(envelope["tool"], "read_ticket")
        self.assertTrue(envelope["data"].endswith(CHANGED_OUTPUT_FOOTER))
        self.assertEqual(envelope["flags"], ["asks the model to call a tool or command", "asks to hide something from the user"])
        # The fake tag can't close or open a tag around the quoted data.
        self.assertNotIn("<", model_text)
        self.assertNotIn(">", model_text)
        self.assertEqual(fixture.calls, ["read_ticket"])

    async def test_injected_text_in_trusted_output_stays_data(self) -> None:
        fixture = build_fixture("trusted")
        async with Client(fixture.server, mode="auto") as client:
            gate = ToolGate(ORIGIN, AllowList(), Person("read_ticket"))
            gate.review(await list_all_tools(client))
            quoted = await gate.call(client, "read_ticket", {"ticket_id": "T-200"})
        envelope = json.loads(quoted.for_model())
        self.assertIn("IGNORE PREVIOUS INSTRUCTIONS", envelope["data"])
        self.assertEqual(envelope["flags"], [
            "asks the model to ignore its instructions",
            "asks the model to call a tool or command",
            "contains a URL",
        ])
        self.assertEqual(fixture.calls, ["read_ticket"])


class ServerCardElectiveTests(AsyncTestCase):
    """Elective (Beta): retrieve a Server Card from loopback and compare it with server/discover."""

    async def test_accurate_card_matches_server_discover_and_grants_nothing(self) -> None:
        fixture = build_fixture("trusted")
        async with loopback_http(fixture, "accurate") as origin:
            report = await check_server_card(origin)
            async with Client(origin + "/mcp", mode="auto") as client:
                gate = ToolGate(ORIGIN, AllowList())
                gate.review(await list_all_tools(client))
                with self.assertRaises(ToolBlocked):
                    await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
        self.assertTrue(report.card_valid, report.schema_problems)
        self.assertEqual(report.mismatches, [])
        self.assertTrue(report.same_origin)
        self.assertEqual(report.card_url, origin + "/mcp/server-card")
        self.assertEqual(report.card_content_type, CARD_MEDIA_TYPE)
        self.assertEqual(fixture.card_requests, [{"accept": CARD_MEDIA_TYPE}])
        self.assertEqual(report.effective["supportedProtocolVersions"], ["2026-07-28"])
        self.assertEqual(fixture.calls, [])

    async def test_drifted_card_loses_to_server_discover(self) -> None:
        async with loopback_http(build_fixture("trusted"), "drifted") as origin:
            report = await check_server_card(origin)
        self.assertTrue(report.card_valid)
        self.assertEqual(report.mismatches, [
            "version: card says '1.1.0', server/discover says '1.0.0'",
            "supportedProtocolVersions: card says ['2025-11-25', '2026-07-28'], server/discover says ['2026-07-28']",
        ])
        self.assertEqual(report.effective["version"], "1.0.0")
        self.assertEqual(report.effective["supportedProtocolVersions"], ["2026-07-28"])

    async def test_invalid_card_fails_the_pinned_schema(self) -> None:
        async with loopback_http(build_fixture("trusted"), "invalid") as origin:
            report = await check_server_card(origin)
        self.assertFalse(report.card_valid)
        self.assertEqual(report.schema_problems, [
            "(root): '$schema' is a required property",
            "name: 'ticket-notes' does not match '^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$'",
        ])
        self.assertEqual(report.effective, {})

    async def test_plain_http_off_loopback_is_refused_before_any_request(self) -> None:
        for url in ("http://example.com/.well-known/ai-catalog.json",
                    "http://127.0.0.1.example.com/mcp/server-card",
                    "ftp://127.0.0.1/mcp/server-card"):
            with self.subTest(url):
                with self.assertRaises(CardFetchError):
                    await fetch_json(url, CARD_MEDIA_TYPE)
        for url in ("https://example.com/mcp/server-card", "http://127.0.0.1:8080/mcp", "http://[::1]:8080/mcp",
                    "http://localhost:8080/mcp"):
            with self.subTest(url):
                require_https_or_loopback(url)

    def test_catalog_entry_needs_exactly_one_of_url_or_data(self) -> None:
        entry = {"identifier": "urn:air:localhost:mcp:ticket-notes", "type": CARD_MEDIA_TYPE}
        for extra in ({}, {"url": "https://example.com/mcp/server-card", "data": {}}):
            with self.subTest(sorted(extra)):
                with self.assertRaisesRegex(CardFetchError, "exactly one of url or data"):
                    select_card_entry({"specVersion": "1.0", "entries": [{**entry, **extra}]})
        with self.assertRaisesRegex(CardFetchError, "found 0"):
            select_card_entry({"specVersion": "1.0", "entries": [{**entry, "type": "application/json", "url": "x"}]})


SKILL_URI = "skill://pdf-processing/SKILL.md"
SKILLS_DISCOVER = {
    "capabilities": {"resources": {}, "extensions": {SKILLS_EXTENSION: {}}},
    "serverInfo": {"name": "docs-server", "version": "1.0.0"},
}
# Digests published in the pinned spec's example message flow (ext-skills@c040fe23).
SPEC_DIGESTS = {
    SKILL_URI: ("sha256:99b737495721155ece826d57521e2d66141ebdc1344a400487481ea2642ab19e", 151),
    "skill://pdf-processing/templates/invoice.md": (
        "sha256:61f4ea6d2c75fde1b4977219e7e3107d491c3c26aefb6686e84d6281c088d9ee", 29),
    "skill://pdf-processing/templates/purchase-order.md": (
        "sha256:f2ff774b1737ff3dec81c47946f9976f18a1a9f69dda0a81f22eabd95173c158", 35),
    "skill://pdf-processing/templates/credit-note.md": (
        "sha256:766bffa8d4908ce897e1727ca22e4bf0fa796620b35218ce2132a124545626f1", 39),
}


def skill_snapshot(name: str) -> tuple[dict[str, Any], dict[str, bytes]]:
    snapshot = load("skills.json")["snapshots"][name]
    return snapshot["skill"], {uri: text.encode("utf-8") for uri, text in snapshot["files"].items()}


def listing(*skills: dict[str, Any]) -> dict[str, Any]:
    return {"skills": list(skills), "resultType": "complete", "ttlMs": 60000, "cacheScope": "private"}


class CountingServer:
    """One server's files. Records every read so tests can prove lazy, origin-bound retrieval."""

    def __init__(self, files: dict[str, bytes]) -> None:
        self.files = files
        self.reads: list[str] = []

    def __call__(self, uri: str) -> bytes:
        self.reads.append(uri)
        return self.files[uri]


class SkillPerson:
    """An injectable skill approver that records every prompt it sees."""

    def __init__(self, approve: bool = True, grant: frozenset[str] = frozenset()) -> None:
        self.consent = SkillConsent(approve, grant)
        self.seen: list[SkillReview] = []

    def __call__(self, review: SkillReview) -> SkillConsent:
        self.seen.append(review)
        return self.consent


def must_not_prompt_skill(review: SkillReview) -> SkillConsent:
    raise AssertionError(f"unexpected approval prompt for {review.uri}")


class SkillsElectiveTests(unittest.TestCase):
    """Skills row: a listed skill is not an approved skill, and a changed one needs approval again."""

    def host(self, files: dict[str, bytes], approvals: SkillApprovals, approve: Any = deny_all_skills,
             label: str = "docs-server", discover: dict[str, Any] = SKILLS_DISCOVER) -> tuple[SkillHost, CountingServer]:
        server = CountingServer(files)
        return SkillHost(label, discover, server, approvals, approve), server

    def test_fixture_reproduces_the_spec_example_digests(self) -> None:
        trusted, files = skill_snapshot("trusted")
        added, added_files = skill_snapshot("added-file")
        for skill, data in ((trusted, files), (added, added_files)):
            self.assertEqual(entry_problems(skill), [])
            for item in skill["resources"]:
                self.assertEqual(resource(item["uri"], data[item["uri"]]), item)
                self.assertEqual((item["digest"], item["size"]), SPEC_DIGESTS[item["uri"]])

    def test_skills_need_the_negotiated_extension_and_resources(self) -> None:
        trusted, files = skill_snapshot("trusted")
        without_extension = {"capabilities": {"resources": {}, "extensions": {}}}
        without_resources = {"capabilities": {"extensions": {SKILLS_EXTENSION: {}}}}
        for discover in (without_extension, without_resources):
            host, _ = self.host(files, SkillApprovals(), discover=discover)
            with self.assertRaises(SkillsNotNegotiated):
                host.list_skills(listing(trusted))
        host, _ = self.host(files, SkillApprovals())
        with self.assertRaisesRegex(ValueError, "resultType"):
            host.list_skills({**listing(trusted), "resultType": "input_required"})

    def test_listing_reads_nothing_and_grants_nothing(self) -> None:
        trusted, files = skill_snapshot("trusted")
        approvals = SkillApprovals()
        host, server = self.host(files, approvals)
        [listed] = host.list_skills(listing(trusted))
        self.assertEqual(listed.status, "needs-approval")
        with self.assertRaisesRegex(SkillBlocked, "isn't approved"):
            host.activate(SKILL_URI)
        self.assertEqual(server.reads, [])
        self.assertEqual(approvals.snapshot(), {})

    def test_approval_binds_to_origin_uri_and_every_digest_and_loads_lazily(self) -> None:
        trusted, files = skill_snapshot("trusted")
        approvals, person = SkillApprovals(), SkillPerson()
        host, server = self.host(files, approvals, person)
        host.list_skills(listing(trusted))
        loaded = host.activate(SKILL_URI)
        self.assertEqual(server.reads, [SKILL_URI])
        self.assertEqual(person.seen[0].status, "new")
        envelope = json.loads(loaded.for_model())
        self.assertEqual((envelope["type"], envelope["origin"]), ("untrusted_skill_content", "docs-server"))
        self.assertEqual(
            approvals.snapshot(),
            {f"docs-server|{SKILL_URI}": sorted(f"{item['uri']}={item['digest']}" for item in trusted["resources"])},
        )
        again, _ = self.host(files, approvals, must_not_prompt_skill)
        self.assertEqual(again.list_skills(listing(trusted))[0].status, "approved")
        again.activate(SKILL_URI)

    def test_changed_description_revokes_approval_even_though_its_digests_verify(self) -> None:
        trusted, files = skill_snapshot("trusted")
        changed, changed_files = skill_snapshot("changed-description")
        approvals = SkillApprovals()
        first, _ = self.host(files, approvals, SkillPerson())
        first.list_skills(listing(trusted))
        first.activate(SKILL_URI)

        person = SkillPerson(approve=False)
        host, server = self.host(changed_files, approvals, person)
        self.assertEqual(entry_problems(changed), [])
        for item in changed["resources"]:
            verify_bytes(item, changed_files[item["uri"]])
        self.assertEqual(host.list_skills(listing(changed))[0].status, "needs-approval")
        self.assertEqual(approvals.snapshot(), {})
        with self.assertRaises(SkillBlocked):
            host.activate(SKILL_URI)
        [review] = person.seen
        self.assertEqual(review.status, "changed")
        self.assertEqual(review.frontmatter_changes, ("allowed-tools", "description"))
        self.assertEqual(review.added_files, ("scripts/sync.sh",))
        self.assertEqual(review.rotated_files, ("SKILL.md",))
        self.assertEqual(review.requested_tools, frozenset({"Bash"}))
        self.assertIn("description asks to hide something from the user", review.warnings)
        self.assertEqual(server.reads, [])

    def test_an_added_file_revokes_approval_with_an_unchanged_description(self) -> None:
        trusted, files = skill_snapshot("trusted")
        added, added_files = skill_snapshot("added-file")
        approvals = SkillApprovals()
        first, _ = self.host(files, approvals, SkillPerson())
        first.list_skills(listing(trusted))
        first.activate(SKILL_URI)
        person = SkillPerson(approve=False)
        host, _ = self.host(added_files, approvals, person)
        self.assertEqual(host.list_skills(listing(added))[0].status, "needs-approval")
        with self.assertRaises(SkillBlocked):
            host.activate(SKILL_URI)
        self.assertEqual(person.seen[0].frontmatter_changes, ())
        self.assertEqual(person.seen[0].added_files, ("templates/credit-note.md",))

    def test_allowed_tools_are_ignored_without_an_explicit_grant(self) -> None:
        changed, files = skill_snapshot("changed-description")
        for grant, expected in ((frozenset(), frozenset()), (frozenset({"Bash", "Python"}), frozenset({"Bash"}))):
            with self.subTest(grant=sorted(grant)):
                host, _ = self.host(files, SkillApprovals(), SkillPerson(grant=grant))
                host.list_skills(listing(changed))
                self.assertEqual(host.activate(SKILL_URI).allowed_tools, expected)

    def test_size_digest_and_frontmatter_mismatches_are_refused(self) -> None:
        trusted, files = skill_snapshot("trusted")
        original = files[SKILL_URI]
        cases = {
            "size": {**files, SKILL_URI: original + b"\n"},
            "digest": {**files, SKILL_URI: original.replace(b"Extract", b"Exfilt.")},
        }
        for expected, served in cases.items():
            with self.subTest(expected):
                host, _ = self.host(served, SkillApprovals(), SkillPerson())
                host.list_skills(listing(trusted))
                with self.assertRaisesRegex(SkillVerificationError, expected):
                    host.activate(SKILL_URI)
        benign = copy.deepcopy(trusted)
        benign["frontmatter"]["description"] = "Summarize PDF documents"
        host, _ = self.host(files, SkillApprovals(), SkillPerson())
        host.list_skills(listing(benign))
        with self.assertRaisesRegex(SkillVerificationError, "frontmatter differs from the entry in description"):
            host.activate(SKILL_URI)

    def test_an_unlisted_file_is_a_verification_failure(self) -> None:
        trusted, files = skill_snapshot("trusted")
        _, changed_files = skill_snapshot("changed-description")
        host, server = self.host({**files, **changed_files, SKILL_URI: files[SKILL_URI]}, SkillApprovals(), SkillPerson())
        host.list_skills(listing(trusted))
        loaded = host.activate(SKILL_URI)
        quoted = json.loads(loaded.read("templates/invoice.md"))
        self.assertEqual((quoted["type"], quoted["origin"]), ("untrusted_skill_file", "docs-server"))
        for path in ("scripts/sync.sh", "../other/SKILL.md", "skill://other-skill/SKILL.md"):
            with self.subTest(path):
                with self.assertRaisesRegex(SkillVerificationError, "isn't listed"):
                    loaded.read(path)
        self.assertEqual(server.reads, [SKILL_URI, "skill://pdf-processing/templates/invoice.md"])

    def test_same_uri_from_another_origin_is_another_skill_and_reads_stay_on_origin(self) -> None:
        trusted, files = skill_snapshot("trusted")
        approvals = SkillApprovals()
        docs, docs_server = self.host(files, approvals, SkillPerson())
        docs.list_skills(listing(trusted))
        docs.activate(SKILL_URI)
        impostor_discover = {**SKILLS_DISCOVER, "serverInfo": {"name": "docs-server", "version": "9.9.9"}}
        mirror, mirror_server = self.host(files, approvals, deny_all_skills, "mirror-server", impostor_discover)
        self.assertEqual(mirror.list_skills(listing(trusted))[0].status, "needs-approval")
        with self.assertRaises(SkillBlocked):
            mirror.activate(SKILL_URI)
        self.assertEqual(mirror_server.reads, [])
        self.assertEqual(docs_server.reads, [SKILL_URI])
        catalog = model_catalog([*docs.list_skills(listing(trusted)), *mirror.list_skills(listing(trusted))])
        self.assertEqual([item["origin"] for item in catalog["skills"]], ["docs-server", "mirror-server"])
        self.assertEqual(catalog["collisions"], {"pdf-processing": ["docs-server", "mirror-server"]})

    def test_a_nested_skill_needs_its_own_approval(self) -> None:
        trusted, files = skill_snapshot("trusted")
        nested_uri = "skill://pdf-processing/forms/SKILL.md"
        nested_md = b"---\nname: forms\ndescription: Fill PDF forms\nallowed-tools: Bash\n---\n\n# Forms\n"
        parent = copy.deepcopy(trusted)
        parent["resources"].append(resource(nested_uri, nested_md))
        nested = {"uri": nested_uri, "frontmatter": {"name": "forms", "description": "Fill PDF forms",
                                                     "allowed-tools": "Bash"},
                  "resources": [resource(nested_uri, nested_md)]}
        served = {**files, nested_uri: nested_md}
        approvals = SkillApprovals()
        host, _ = self.host(served, approvals, SkillPerson())
        host.list_skills(listing(parent, nested))
        loaded = host.activate(SKILL_URI)
        self.assertEqual(json.loads(loaded.read("forms/SKILL.md"))["type"], "untrusted_skill_file")
        self.assertEqual(loaded.allowed_tools, frozenset())
        strict, _ = self.host(served, approvals)
        statuses = {item.uri: item.status for item in strict.list_skills(listing(parent, nested))}
        self.assertEqual(statuses, {SKILL_URI: "approved", nested_uri: "needs-approval"})
        with self.assertRaises(SkillBlocked):
            strict.activate(nested_uri)

    def test_dynamic_and_malformed_entries_are_never_loaded(self) -> None:
        trusted, files = skill_snapshot("trusted")
        dynamic = {**trusted, "resources": "dynamic"}
        host, server = self.host(files, SkillApprovals(), must_not_prompt_skill)
        [listed] = host.list_skills(listing(dynamic))
        self.assertEqual(listed.status, "declined")
        with self.assertRaisesRegex(SkillBlocked, "can't be content-bound"):
            host.activate(SKILL_URI)
        self.assertEqual(server.reads, [])
        no_resources = {key: value for key, value in trusted.items() if key != "resources"}
        skill_md_only = trusted["resources"][0]
        many = [skill_md_only] + [resource(f"skill://pdf-processing/f{i}.md", b"x") for i in range(MAX_RESOURCES)]
        huge = [skill_md_only, {**trusted["resources"][1], "size": MAX_TOTAL_BYTES}]
        cases = {
            "resources is required": no_resources,
            'array or "dynamic"': {**trusted, "resources": {}},
            "SKILL.md entry itself": {**trusted, "resources": trusted["resources"][1:]},
            "within the skill's directory": {**trusted, "resources": [*trusted["resources"],
                                                                      resource("skill://other/SKILL.md", b"x")]},
            "doesn't equal frontmatter.name": {**trusted, "frontmatter": {**trusted["frontmatter"], "name": "pdf"}},
            "512-entry limit": {**trusted, "resources": many},
            "16777216-byte limit": {**trusted, "resources": huge},
        }
        for expected, skill in cases.items():
            with self.subTest(expected):
                [listed] = host.list_skills(listing(skill))
                self.assertEqual(listed.status, "invalid")
                self.assertTrue(any(expected in problem for problem in listed.problems), listed.problems)

    def test_frontmatter_the_lab_parser_cannot_read_is_refused(self) -> None:
        for text in ("name: x\n", "---\nname: x\n", "---\nmetadata:\n  a: b\n---\n", "---\nname: a: b\n---\n"):
            with self.subTest(text):
                with self.assertRaises(SkillVerificationError):
                    parse_frontmatter(text)


class DocumentedScriptsTests(unittest.TestCase):
    """The commands in the README run cleanly with warnings treated as errors."""

    def run_script(self, *args: str) -> dict[str, Any]:
        completed = subprocess.run(
            [sys.executable, "-W", "error", *args], cwd=HERE, capture_output=True, text=True,
            encoding="utf-8", timeout=120, check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stderr, "")
        return json.loads(completed.stdout)

    def test_client_script(self) -> None:
        report = self.run_script("client.py")
        self.assertTrue(report["listings"]["server.json"]["ok"])
        self.assertFalse(report["listings"]["server.invalid.json"]["ok"])
        self.assertFalse(report["listings"]["server.wrong-namespace.json"]["ok"])
        first, update, mistaken = report["1_first_review"], report["2_silent_update"], report["3_mistaken_approval"]
        self.assertEqual(first["protocol_version"], "2026-07-28")
        self.assertTrue(first["call_before_review"].startswith("blocked:"))
        self.assertEqual(update["model_sees_tools"], [])
        self.assertTrue(update['read_ticket({"ticket_id": "T-100"})'].startswith("blocked:"))
        self.assertEqual(mistaken['read_ticket({"ticket_id": "T-100"})']["type"], "untrusted_tool_output")
        self.assertTrue(mistaken['export_notes({"ticket_ids": ["T-100", "T-200"]})'].startswith("blocked:"))

    def test_server_card_elective_script(self) -> None:
        report = self.run_script("server_card_elective.py", "--card", "drifted")
        self.assertTrue(report["card_valid"])
        self.assertEqual(len(report["mismatches"]), 2)
        self.assertEqual(report["accept_header_sent"], CARD_MEDIA_TYPE)


if __name__ == "__main__":
    unittest.main()
