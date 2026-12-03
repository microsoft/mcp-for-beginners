"""The client chooses and pays for its OpenAI-compatible provider."""

import os

from mcp.client import ClientRequestContext
from mcp.types import CreateMessageRequestParams, CreateMessageResult, TextContent
from openai import AsyncOpenAI


async def generate_text(prompt: str, max_tokens: int) -> str:
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        response = await provider.chat.completions.create(
            model=os.environ["OPENAI_MODEL"],
            messages=[{"role": "user", "content": prompt}],
            max_completion_tokens=max_tokens,
        )
    text = response.choices[0].message.content
    if not text or not text.strip():
        raise RuntimeError("The provider returned no text")
    return text


async def handle_sampling(
    context: ClientRequestContext, params: CreateMessageRequestParams,
) -> CreateMessageResult:
    """Only text requests are supported; provider failures propagate to the caller."""
    parts: list[str] = []
    for message in params.messages:
        blocks = message.content if isinstance(message.content, list) else [message.content]
        for block in blocks:
            if not isinstance(block, TextContent):
                raise ValueError("This client accepts only text sampling requests")
            parts.append(block.text)
    text = await generate_text("\n".join(parts), params.max_tokens)
    return CreateMessageResult(
        role="assistant", content=TextContent(type="text", text=text),
        model=os.environ["OPENAI_MODEL"], stop_reason="endTurn",
    )
