# Return MCP content wey get different media types

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0**, wey dem lock for
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Finish [Module 09](../../09-CaseStudy/README.md),
then prepare di [local test environment](../README.md#run-and-validate).
Multimodal content dey combine formats like text, images, and audio.
MIME type dey identify content format, like `image/png`.
Server-side request forgery (SSRF) dey make server fetch network destination wey e no suppose
go.
Pulse-code modulation (PCM) dey represent sound as series of digital samples.

## Wetin you go learn

- Know di difference between image/and audio transport, model analysis, or generation.
- Return plenty content blocks wey each get im own type from one tool.
- Keep MIME types and check payload size and where e come from.
- Design accessible text alternative for output wey no be text.

## Run di example

Di `media_preview` tool wey dey inside [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
dey return actual `CallToolResult` wey get text, PNG wey dem encode with base64, and
short PCM WAV. Di SDK dey serialize `mimeType` and di required
`resultType: "complete"` field.

Di media na **synthetic**: one-pixel image and 0.1 seconds of
silence. E no mean say image understanding, speech recognition, or live
provider generation happen. Di text wey follow dey describe exactly wetin dem return.

From `05-AdvancedTopics`, run:

```powershell
python -m pytest tests\test_advanced.py -q
```

Di official SDK client dey call di tool; di test dey decode di image wey come back
and WAV, check di PNG signature, and read di audio frame count. To explore
di server with interactive way, set up your MCP host make e launch
`samples\advanced_server.py` with di same Python environment.
Expect pytest pass/and fail summary; test wey pass confirm say dis fixture get
payloads, e no confirm say model understand dem. If `mcp` no fit import,
activate di environment wey dey inside di [module setup](../README.md#run-and-validate).

## Analysis and generation boundaries

MCP content blocks dey carry data wey get different types. Provider still gats do image
analysis, transcription, or synthesis. Use deployment wey dem configure and wey
support di modality plus im documented API. No assume say any chat or
Responses model dey support audio or image generation.

Di [direct-provider lesson](../mcp-sampling/README.md) dey show credential
isolation and provider injection with text-generation tool wey dem test. Use
those boundaries wen you dey add media provider: test di exact request shape,
model/deployment capability, response conversion, and error path. Di local
example no test live image or audio analysis and generation; dem
need provider wey dem configure.

## Security and usability

Allowlist MIME types wey you support and decode/then check payloads before processing dem.
Set limits for encoded size, decoded dimensions, audio duration, and provider
cost. No load any path or follow media URLs wey model provide without
authorization and SSRF controls. Scan untrusted codecs or isolate dem as
your deployment require.

Treat text wey dey inside media and transcribed speech as untrusted input. Dem fit carry
instructions, but those instructions no dey override application policy.
No put sensitive media for logs, and get consent before you send am to
external provider. Return useful text alternative and preserve source
attribution and timestamps where e apply.

## Exercise

Replace di synthetic image with local fixture wey dey allowlist. Add size
limit and tests for invalid payload and MIME type. Then design
transcription tool wey use provider, with clear data-retention and approval
requirements; no label am verified until you test di live API.

## Check and recap

If you receive PNG content block, e mean say model don interpret di image? No.
MCP dey transport content wey get type; separate model or provider dey do
analysis. Di fixture get one synthetic pixel, silence, and text
alternative wey dey describe dem.

## Wetin dey next

**Previous:** [integration](../mcp-integration/README.md) ·
**Next:** [explicit context](../mcp-root-contexts/README.md).
To refresh your authorization knowledge, go back to di [Stage 3 OAuth lesson](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->