# Return multimodal MCP content

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0**, pinned in
[requirements.txt](../requirements.txt).

## Learning objectives

- Distinguish image/audio transport from model analysis or generation.
- Return multiple typed content blocks from one tool.
- Preserve MIME types and validate payload size and provenance.
- Design an accessible text alternative for non-text output.

## Runnable replacement

The earlier snippets mixed invented MCP adapters and provider APIs. The
`media_preview` tool in [advanced_server.py](../samples/advanced_server.py)
returns an actual `CallToolResult` containing text, a base64-encoded PNG, and
a short PCM WAV. The SDK serializes `mimeType` and the required
`resultType: "complete"` field.

The media is explicitly **synthetic**: a one-pixel image and 0.1 seconds of
silence. It isn't a claim of image understanding, speech recognition, or live
provider generation. The accompanying text describes exactly what was returned.

From `05-AdvancedTopics`, run:

```powershell
python -m pytest tests\test_advanced.py -q
```

The official SDK client calls the tool; the test decodes the returned image
and WAV, checks the PNG signature, and reads the audio frame count. To explore
the server interactively, configure your MCP host to launch
`samples\advanced_server.py` with the same Python environment.

## Analysis and generation boundaries

MCP content blocks transport typed data. A provider must still perform image
analysis, transcription, or synthesis. Use a configured deployment that
supports the modality and its documented API. Don't assume that any chat or
Responses model supports audio or image generation.

The [direct-provider lesson](../mcp-sampling/README.md) demonstrates credential
isolation and provider injection with a tested text-generation tool. Apply
those boundaries when adding a media provider: test the exact request shape,
model/deployment capability, response conversion, and error path. **Live
image/audio analysis and generation are UNVERIFIED without a configured
provider.**

## Security and usability

Allowlist supported MIME types and decode/validate payloads before processing.
Set limits for encoded size, decoded dimensions, audio duration, and provider
cost. Don't load arbitrary paths or follow model-supplied media URLs without
authorization and SSRF controls. Scan or isolate untrusted codecs as required
by your deployment.

Treat embedded text and transcribed speech as untrusted input. They can carry
instructions, but those instructions don't override application policy.
Keep sensitive media out of logs and obtain consent before sending it to an
external provider. Return a meaningful text alternative and preserve source
attribution and timestamps where applicable.

## Exercise

Replace the synthetic image with an allowlisted local fixture. Add a size
limit and tests for an invalid payload and MIME type. Then design a
provider-backed transcription tool with explicit data-retention and approval
requirements; don't label it verified until you exercise the live API.

## What's next

Continue to the [OAuth-protected MCP sample](../mcp-oauth2-demo/README.md).
