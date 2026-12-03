"""Generate product descriptions through client-supplied LLM input (MRTR)."""

from typing import Annotated

from mcp.server import MCPServer
from mcp.server.mcpserver import RequestStateSecurity, Resolve, Sample
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import CreateMessageResult, SamplingMessage, TextContent
from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    description: str


def request_description(product_name: str, keywords: str) -> Sample:
    """The deterministic question binds every recorded answer to its inputs."""
    return Sample(
        [SamplingMessage(role="user", content=TextContent(
            type="text", text=f"Describe the product {product_name!r} using these keywords: {keywords}",
        ))],
        max_tokens=200,
    )


def create_server(*, state_security: RequestStateSecurity | None = None) -> MCPServer:
    """Keep the demo catalog inside one server instance, not a module global."""
    server = MCPServer("Product descriptions", request_state_security=state_security)
    products: list[Product] = []

    @server.tool()
    def create_product(
        product_name: str,
        keywords: str,
        description: Annotated[CreateMessageResult, Resolve(request_description)],
    ) -> Product:
        """Ask the client's model for a description, then create the product."""
        if not isinstance(description.content, TextContent) or not description.content.text.strip():
            raise ToolError("A nonempty text description is required")
        product = Product(id=len(products) + 1, name=product_name, description=description.content.text)
        products.append(product)
        return product

    @server.tool()
    def get_products() -> list[Product]:
        """List the products created in this process."""
        return list(products)

    return server


mcp = create_server()


if __name__ == "__main__":
    mcp.run()
