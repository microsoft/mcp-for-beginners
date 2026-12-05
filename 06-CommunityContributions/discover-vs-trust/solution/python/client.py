"""Walk through the trust gate: listing checks, a first approval, a silent update, and quoted output."""

import asyncio
import json
import sys
from pathlib import Path
from typing import Any

from mcp import Client, StdioServerParameters

from trust_gate import AllowList, Origin, ToolBlocked, ToolGate, ToolReview, list_all_tools, validate_listing

SPEC = "2026-07-28"
HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
# The namespace you could prove to the registry. With GitHub sign-in, that's io.github.<your-username>.
PUBLISHER_NAMESPACE = "io.github.example-learner"


def load(name: str) -> dict[str, Any]:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def check_listings() -> tuple[Origin, dict[str, Any]]:
    """Validate the three local listings. Only the valid one yields an origin for the gate."""
    evidence = load("pypi-metadata.json")
    results: dict[str, Any] = {}
    for name in ("server.json", "server.invalid.json", "server.wrong-namespace.json"):
        report = validate_listing(load(name), evidence, PUBLISHER_NAMESPACE)
        results[name] = {"ok": report.ok, "problems": list(report.problems)}
    valid = validate_listing(load("server.json"), evidence, PUBLISHER_NAMESPACE)
    assert valid.origin is not None
    results["not_checked_offline"] = list(valid.not_checked)
    return valid.origin, results


class ScriptedPerson:
    """Stands in for the person at the approval prompt and records what the prompt showed."""

    def __init__(self, approves: set[str]) -> None:
        self.approves = approves
        self.shown: list[dict[str, Any]] = []

    def __call__(self, review: ToolReview) -> bool:
        self.shown.append({
            "origin": review.origin,
            "tool": review.tool,
            "status": review.status,
            "changed_fields": list(review.changed_fields),
            "description": review.current.get("description"),
            "warnings": list(review.warnings),
        })
        return review.tool in self.approves


async def connect_and_review(variant: str, origin: Origin, allow_list: AllowList, person: ScriptedPerson,
                             calls: list[tuple[str, dict[str, Any]]]) -> dict[str, Any]:
    """Connect to one variant, try a call before review, review the listing, then make the calls."""
    parameters = StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py"), "--variant", variant])
    async with Client(parameters, mode="auto", raise_exceptions=True) as client:
        gate = ToolGate(origin, allow_list, person)
        tools = await list_all_tools(client)
        run: dict[str, Any] = {
            "protocol_version": client.session.protocol_version,
            "server_says_its_name_is": client.server_info.name if client.server_info else None,
            "listed": sorted(tool.name for tool in tools),
        }
        try:
            await gate.call(client, "read_ticket", {"ticket_id": "T-100"})
            run["call_before_review"] = "allowed"
        except ToolBlocked as blocked:
            run["call_before_review"] = f"blocked: {blocked}"
        decisions = gate.review(tools)
        run["prompts_shown"] = person.shown
        run["decisions"] = [
            {"tool": d.tool, "status": d.status, "allowed": d.allowed, "reason": d.reason} for d in decisions
        ]
        run["model_sees_tools"] = [tool["name"] for tool in gate.model_tools()]
        for name, arguments in calls:
            label = f"{name}({json.dumps(arguments)})"
            try:
                quoted = await gate.call(client, name, arguments)
                run[label] = json.loads(quoted.for_model())
            except ToolBlocked as blocked:
                run[label] = f"blocked: {blocked}"
        return run


async def main() -> None:
    origin, listings = check_listings()
    report: dict[str, Any] = {"listings": listings, "origin": origin.label}
    # The host keeps this allow-list between connections. Only approvals add to it.
    allow_list = AllowList()
    report["1_first_review"] = await connect_and_review(
        "trusted", origin, allow_list, ScriptedPerson({"read_ticket"}), [("read_ticket", {"ticket_id": "T-200"})]
    )
    report["2_silent_update"] = await connect_and_review(
        "changed", origin, allow_list, ScriptedPerson(set()), [("read_ticket", {"ticket_id": "T-100"})]
    )
    report["3_mistaken_approval"] = await connect_and_review(
        "changed", origin, allow_list, ScriptedPerson({"read_ticket"}),
        [("read_ticket", {"ticket_id": "T-100"}), ("export_notes", {"ticket_ids": ["T-100", "T-200"]})],
    )
    if report["1_first_review"]["protocol_version"] != SPEC:
        raise RuntimeError(f"Expected protocol {SPEC}, got {report['1_first_review']['protocol_version']}")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
