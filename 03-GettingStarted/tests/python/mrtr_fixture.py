"""Test-only elicitation server for sealed continuation and auth regressions."""

from typing import Annotated

from mcp.server import MCPServer
from mcp.server.auth.provider import TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import Elicit, RequestStateSecurity, Resolve
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import BaseModel


class Approval(BaseModel):
    confirmed: bool


def request_approval(value: str) -> Elicit[Approval]:
    return Elicit(f"Approve recording {value!r}?", Approval)


def create_server(
    *,
    state_security: RequestStateSecurity | None = None,
    token_verifier: TokenVerifier | None = None,
    auth: AuthSettings | None = None,
) -> MCPServer:
    server = MCPServer(
        "Continuation test fixture", request_state_security=state_security,
        token_verifier=token_verifier, auth=auth,
    )
    records: list[dict[str, int | str]] = []

    @server.tool()
    def record(
        value: str, approval: Annotated[Approval, Resolve(request_approval)],
    ) -> dict[str, int | str]:
        if not approval.confirmed:
            raise ToolError("Not approved; no record created")
        entry = {"id": len(records) + 1, "value": value}
        records.append(entry)
        return entry

    @server.tool()
    def list_records() -> list[dict[str, int | str]]:
        return list(records)

    return server


security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


if __name__ == "__main__":
    create_server().run()
