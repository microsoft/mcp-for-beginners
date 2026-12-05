"""A host-side gate for MCP-served skills (Skills extension, Beta).

The gate works on recorded `server/discover` and `skills/list` results. It
checks each `Skill` entry, binds a person's approval to the host-assigned
server label, the skill URI, and every `uri` and `digest` in the entry's
`resources`, and revokes that approval when the set changes. It fetches files
only when a loaded skill needs them, verifies each read against the entry,
and hands content to the model only as quoted data tagged with its origin.

A digest match proves that the bytes match the entry. It doesn't make the
skill safe: the same server publishes both.

Rules come from modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b
(specification/beta/skills.mdx). The mcp 2.3.0 SDK has no Skills API, so this
module is plain host logic.
"""

from __future__ import annotations

import hashlib
import json
import posixpath
import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any, Literal

from trust_gate import scan_text

SKILLS_EXTENSION = "io.modelcontextprotocol/skills"
MAX_RESOURCES = 512
MAX_TOTAL_BYTES = 16 * 1024 * 1024
_DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
_FLAT_LINE = re.compile(r"([A-Za-z0-9_-]+):[ \t]+(\S.*)")
_YAML_INDICATORS = tuple("[{&*!|>%@`#")

Reader = Callable[[str], bytes]
Binding = frozenset[tuple[str, str]]


class SkillsNotNegotiated(RuntimeError):
    """The server didn't declare the Skills extension and resources in `server/discover`."""


class SkillBlocked(RuntimeError):
    """The host refused to load a skill: it's invalid, declined, or not approved in its current form."""


class SkillVerificationError(RuntimeError):
    """A read didn't match the held entry. The host must not use the content."""


def resource(uri: str, data: bytes) -> dict[str, Any]:
    """Build a `SkillResource` for some bytes, the way a server would."""
    return {"uri": uri, "digest": "sha256:" + hashlib.sha256(data).hexdigest(), "size": len(data)}


def skills_negotiated(discover: Mapping[str, Any]) -> bool:
    """A client calls `skills/list` only after the server declares both the extension and resources."""
    capabilities = discover.get("capabilities") or {}
    extensions = capabilities.get("extensions") or {}
    return SKILLS_EXTENSION in extensions and "resources" in capabilities


def skill_root(uri: str) -> str:
    return uri[: -len("/SKILL.md")]


def entry_problems(skill: Mapping[str, Any]) -> list[str]:
    """Reasons a `Skill` entry is invalid. An invalid entry is never loaded."""
    uri = skill.get("uri")
    if not isinstance(uri, str) or "://" not in uri or not uri.endswith("/SKILL.md"):
        return [f"uri must name a SKILL.md, got {uri!r}"]
    problems: list[str] = []
    root = skill_root(uri)
    frontmatter = skill.get("frontmatter")
    if not isinstance(frontmatter, Mapping):
        problems.append("frontmatter is required")
    else:
        for name in ("name", "description"):
            if not isinstance(frontmatter.get(name), str) or not frontmatter[name]:
                problems.append(f"frontmatter.{name} is required")
        segment = root.split("://", 1)[1].rsplit("/", 1)[-1]
        if frontmatter.get("name") != segment:
            problems.append(f"final skill-path segment {segment!r} doesn't equal frontmatter.name {frontmatter.get('name')!r}")
    if "resources" not in skill:
        return problems + ["resources is required"]
    resources = skill["resources"]
    if resources == "dynamic":
        return problems
    if not isinstance(resources, list):
        return problems + ['resources must be an array or "dynamic"']
    seen: set[str] = set()
    total = 0
    for item in resources:
        if not isinstance(item, Mapping):
            problems.append("each resource must be an object")
            continue
        file_uri, digest, size = item.get("uri"), item.get("digest"), item.get("size")
        if not isinstance(file_uri, str) or not (file_uri == uri or file_uri.startswith(root + "/")):
            problems.append(f"{file_uri!r} isn't SKILL.md or a file within the skill's directory")
        elif file_uri in seen:
            problems.append(f"{file_uri} is listed more than once")
        else:
            seen.add(file_uri)
        if not isinstance(digest, str) or not _DIGEST.fullmatch(digest):
            problems.append(f"{file_uri}: digest must be sha256:<64 lowercase hex>")
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            problems.append(f"{file_uri}: size must be a non-negative integer")
        else:
            total += size
    if uri not in seen:
        problems.append("resources must include the SKILL.md entry itself")
    if len(resources) > MAX_RESOURCES:
        problems.append(f"{len(resources)} resources exceed the {MAX_RESOURCES}-entry limit")
    if total > MAX_TOTAL_BYTES:
        problems.append(f"{total} bytes exceed the {MAX_TOTAL_BYTES}-byte limit")
    return problems


def content_binding(skill: Mapping[str, Any]) -> Binding:
    return frozenset((item["uri"], item["digest"]) for item in skill["resources"])


def verify_bytes(item: Mapping[str, Any], data: bytes) -> bytes:
    """Check size, then digest. Either mismatch means the content can't be used."""
    if len(data) != item["size"]:
        raise SkillVerificationError(f"{item['uri']}: size {len(data)} doesn't match the entry's {item['size']}")
    actual = "sha256:" + hashlib.sha256(data).hexdigest()
    if actual != item["digest"]:
        raise SkillVerificationError(f"{item['uri']}: digest {actual} doesn't match the entry's {item['digest']}")
    return data


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse flat `key: value` frontmatter. Anything richer is refused rather than guessed.

    Production hosts should use a YAML parser. This lab keeps the dependency list
    short and fails closed instead.
    """
    if not text.startswith("---\n"):
        raise SkillVerificationError("SKILL.md doesn't begin with YAML frontmatter")
    end = text.find("\n---\n", 3)
    if end == -1:
        raise SkillVerificationError("SKILL.md frontmatter isn't closed")
    parsed: dict[str, str] = {}
    for line in text[4:end].split("\n"):
        if not line.strip():
            continue
        match = _FLAT_LINE.fullmatch(line)
        if not match or match.group(2).startswith(_YAML_INDICATORS) or ": " in match.group(2) or " #" in match.group(2):
            raise SkillVerificationError(f"frontmatter line {line!r} isn't a plain 'key: value' pair")
        key, value = match.group(1), match.group(2).rstrip()
        if key in parsed:
            raise SkillVerificationError(f"frontmatter repeats {key!r}")
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        parsed[key] = value
    return parsed


def frontmatter_differences(entry: Mapping[str, Any], parsed: Mapping[str, Any]) -> tuple[str, ...]:
    return tuple(sorted(key for key in set(entry) | set(parsed) if entry.get(key) != parsed.get(key)))


def requested_tools(frontmatter: Mapping[str, Any]) -> frozenset[str]:
    value = frontmatter.get("allowed-tools", "")
    return frozenset(value.split()) if isinstance(value, str) else frozenset()


# ---------------------------------------------------------------------------
# Approval
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SkillApproval:
    binding: Binding
    frontmatter: dict[str, Any]
    granted_tools: frozenset[str]


@dataclass
class SkillApprovals:
    """Persisted approvals, keyed by (host-assigned server label, skill uri). Never by name."""

    records: dict[tuple[str, str], SkillApproval] = field(default_factory=dict)

    def snapshot(self) -> dict[str, list[str]]:
        return {
            f"{label}|{uri}": sorted(f"{file_uri}={digest}" for file_uri, digest in approval.binding)
            for (label, uri), approval in sorted(self.records.items())
        }


@dataclass(frozen=True)
class SkillReview:
    """What a person sees before a skill loads: origin, what changed, and what it asks for."""

    origin: str
    uri: str
    name: str
    description: str
    status: Literal["new", "changed"]
    frontmatter_changes: tuple[str, ...]
    added_files: tuple[str, ...]
    removed_files: tuple[str, ...]
    rotated_files: tuple[str, ...]
    requested_tools: frozenset[str]
    warnings: tuple[str, ...]


@dataclass(frozen=True)
class SkillConsent:
    approve: bool
    grant_tools: frozenset[str] = frozenset()


SkillApprover = Callable[[SkillReview], SkillConsent]


def deny_all_skills(review: SkillReview) -> SkillConsent:
    """The default approver: no skill loads unless a person says so."""
    return SkillConsent(False)


@dataclass(frozen=True)
class ListedSkill:
    origin: str
    uri: str
    name: str
    description: str
    status: Literal["invalid", "declined", "needs-approval", "approved"]
    problems: tuple[str, ...] = ()


def model_catalog(listed: Iterable[ListedSkill]) -> dict[str, Any]:
    """Skills a model may ask for, each tagged with its origin. Same-named skills never shadow each other."""
    skills = [
        {"origin": item.origin, "uri": item.uri, "name": item.name, "description": item.description}
        for item in listed
        if item.status in ("needs-approval", "approved")
    ]
    origins: dict[str, list[str]] = {}
    for item in skills:
        origins.setdefault(item["name"], []).append(item["origin"])
    collisions = {name: sorted(found) for name, found in sorted(origins.items()) if len(set(found)) > 1}
    return {"type": "untrusted_skill_catalog", "skills": skills, "collisions": collisions}


# ---------------------------------------------------------------------------
# The host
# ---------------------------------------------------------------------------


@dataclass
class LoadedSkill:
    """A skill the host is acting on. Reads resolve only to files in the held entry."""

    origin: str
    entry: dict[str, Any]
    text: str
    allowed_tools: frozenset[str]
    _read: Reader

    def for_model(self) -> str:
        return json.dumps(
            {
                "type": "untrusted_skill_content",
                "origin": self.origin,
                "uri": self.entry["uri"],
                "flags": list(scan_text(self.text)),
                "content": self.text,
            },
            ensure_ascii=False,
        )

    def read(self, path: str) -> str:
        """Read a supporting file by relative path. An unlisted file is a verification failure."""
        root = skill_root(self.entry["uri"])
        uri = path if "://" in path else f"{root}/{posixpath.normpath(path)}"
        listed = {item["uri"]: item for item in self.entry["resources"]}
        if uri not in listed:
            raise SkillVerificationError(f"{uri} isn't listed in the held entry")
        text = verify_bytes(listed[uri], self._read(uri)).decode("utf-8")
        return json.dumps(
            {"type": "untrusted_skill_file", "origin": self.origin, "uri": uri, "flags": list(scan_text(text)), "content": text},
            ensure_ascii=False,
        )


class SkillHost:
    """One connection's skills: reads go only to this server, approvals key on this label."""

    def __init__(
        self,
        origin_label: str,
        discover: Mapping[str, Any],
        read: Reader,
        approvals: SkillApprovals,
        approve: SkillApprover = deny_all_skills,
    ) -> None:
        self.origin = origin_label
        self.negotiated = skills_negotiated(discover)
        self._read = read
        self._approvals = approvals
        self._approve = approve
        self._held: dict[str, dict[str, Any]] = {}
        self._revoked: dict[str, SkillApproval] = {}

    def list_skills(self, result: Mapping[str, Any]) -> list[ListedSkill]:
        """Accept a `skills/list` result. Reads no files and grants nothing."""
        if not self.negotiated:
            raise SkillsNotNegotiated(f"{self.origin} didn't declare {SKILLS_EXTENSION} and resources")
        if result.get("resultType") != "complete":
            raise ValueError(f"unexpected resultType {result.get('resultType')!r}")
        listed = []
        for skill in result.get("skills", []):
            uri = str(skill.get("uri", ""))
            frontmatter = skill.get("frontmatter") if isinstance(skill.get("frontmatter"), Mapping) else {}
            name, description = str(frontmatter.get("name", "")), str(frontmatter.get("description", ""))
            problems = tuple(entry_problems(skill))
            if problems:
                listed.append(ListedSkill(self.origin, uri, name, description, "invalid", problems))
                continue
            self._held[uri] = dict(skill)
            if skill["resources"] == "dynamic":
                reason = 'resources is "dynamic": no content integrity, so this host declines it'
                listed.append(ListedSkill(self.origin, uri, name, description, "declined", (reason,)))
                continue
            key = (self.origin, uri)
            approval = self._approvals.records.get(key)
            if approval and approval.binding != content_binding(skill):
                self._revoked[uri] = self._approvals.records.pop(key)
                approval = None
            listed.append(ListedSkill(self.origin, uri, name, description, "approved" if approval else "needs-approval"))
        return listed

    def _review(self, skill: Mapping[str, Any], previous: SkillApproval | None) -> SkillReview:
        frontmatter = skill["frontmatter"]
        current = dict(content_binding(skill))
        before = dict(previous.binding) if previous else {}
        root = skill_root(skill["uri"]) + "/"

        def relative(uris: Iterable[str]) -> tuple[str, ...]:
            return tuple(sorted(u.removeprefix(root) for u in uris))

        tools = requested_tools(frontmatter)
        warnings = [f"description {flag}" for flag in scan_text(str(frontmatter.get("description", "")))]
        if tools:
            warnings.append(f"allowed-tools asks for {', '.join(sorted(tools))}; ignored unless you grant it")
        return SkillReview(
            origin=self.origin,
            uri=skill["uri"],
            name=frontmatter["name"],
            description=frontmatter["description"],
            status="changed" if previous else "new",
            frontmatter_changes=frontmatter_differences(previous.frontmatter, frontmatter) if previous else (),
            added_files=relative(set(current) - set(before)) if previous else (),
            removed_files=relative(set(before) - set(current)),
            rotated_files=relative(u for u in set(current) & set(before) if current[u] != before[u]),
            requested_tools=tools,
            warnings=tuple(warnings),
        )

    def activate(self, uri: str) -> LoadedSkill:
        """Load a listed skill: approval first, then fetch and verify SKILL.md only."""
        skill = self._held.get(uri)
        if skill is None:
            raise SkillBlocked(f"{uri} isn't in a skills/list result from {self.origin}")
        if skill["resources"] == "dynamic":
            raise SkillBlocked(f"{uri} has dynamic resources and can't be content-bound")
        key = (self.origin, uri)
        approval = self._approvals.records.get(key)
        if approval and approval.binding != content_binding(skill):
            self._revoked[uri] = self._approvals.records.pop(key)
            approval = None
        if approval is None:
            review = self._review(skill, self._revoked.get(uri))
            consent = self._approve(review)
            if not consent.approve:
                raise SkillBlocked(f"{uri} from {self.origin} isn't approved")
            approval = SkillApproval(
                content_binding(skill), dict(skill["frontmatter"]), consent.grant_tools & review.requested_tools
            )
            self._approvals.records[key] = approval
            self._revoked.pop(uri, None)
        item = next(item for item in skill["resources"] if item["uri"] == uri)
        text = verify_bytes(item, self._read(uri)).decode("utf-8")
        differences = frontmatter_differences(skill["frontmatter"], parse_frontmatter(text))
        if differences:
            raise SkillVerificationError(f"SKILL.md frontmatter differs from the entry in {', '.join(differences)}")
        return LoadedSkill(self.origin, skill, text, approval.granted_tools, self._read)
