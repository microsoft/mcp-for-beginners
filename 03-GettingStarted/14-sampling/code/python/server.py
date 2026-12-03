"""Blog abstracts through modern multi-round-trip client input."""

from typing import Annotated

from mcp.server import MCPServer
from mcp.server.auth.provider import TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import RequestStateSecurity, Resolve, Sample
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import CreateMessageResult, SamplingMessage, TextContent
from pydantic import BaseModel


class BlogPost(BaseModel):
    id: int
    title: str
    content: str
    abstract: str


def request_abstract(title: str, content: str) -> Sample:
    return Sample(
        [SamplingMessage(role="user", content=TextContent(
            type="text", text=f"Write a short abstract. Title: {title}. Draft: {content}",
        ))],
        max_tokens=100,
    )


def create_server(
    *,
    state_security: RequestStateSecurity | None = None,
    token_verifier: TokenVerifier | None = None,
    auth: AuthSettings | None = None,
) -> MCPServer:
    server = MCPServer(
        "Blog abstracts", request_state_security=state_security,
        token_verifier=token_verifier, auth=auth,
    )
    posts: list[BlogPost] = []

    @server.tool()
    def create_blog(
        title: str,
        content: str,
        abstract: Annotated[CreateMessageResult, Resolve(request_abstract)],
    ) -> BlogPost:
        """Ask the client for an abstract before creating the blog post."""
        if not isinstance(abstract.content, TextContent) or not abstract.content.text.strip():
            raise ToolError("A nonempty text abstract is required")
        post = BlogPost(id=len(posts) + 1, title=title, content=content, abstract=abstract.content.text)
        posts.append(post)
        return post

    @server.tool()
    def get_blogs() -> list[BlogPost]:
        """List the posts created in this process."""
        return list(posts)

    return server


mcp = create_server()
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)
app = mcp.streamable_http_app(
    stateless_http=True, host="127.0.0.1", transport_security=security,
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
