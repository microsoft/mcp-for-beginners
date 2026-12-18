# Patakaran ng Gateway sa Python

> Nakabatay ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng policy gateway, MCP server, at provider stub sa loopback, pagkatapos ay
panoorin kung paano ipinapakita ng host client ang mga header, itinataas ang mga scope, nagdadala ng trace, at ligtas na inuulit ang
nabigong write. Basahin muna ang [pangkalahatang-ideya ng aralin](../../README.md) bago magsimula.

## Mga paunang kailangan at pag-setup

Gamitin ang Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
MCP SDK 2.3.0 lang ang naka-pin. Ini-import din ng lab ang `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, at `opentelemetry-api`, na
ini-install ng bersiyong iyon ng SDK.

## Patakbuhin

```powershell
python -W error client.py
```

Sinisimulan ng client ang provider, MCP server, at gateway sa mga libreng
loopback port, nagpapatakbo ng isang walkthrough, at nagpi-print ng limang JSON line. Ihambing ang mga ito
sa [inaasahang output](../../README.md#run-the-lab).

Para manatiling tumatakbo ang stack upang makapagpadala ka ng sarili mong mga request, patakbuhin ang
`python gateway.py --port 8765`. Ipi-print nito ang URL ng gateway at ang issuer ng lab,
at tatakbo ito hanggang pindutin mo ang Ctrl+C. Sa ibang terminal sa direktoryong ito, gumawa ng
lab token para sa gateway na iyon:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Ipadala ito bilang `Authorization: Bearer <token>` kasama ng mga routing header na inilalarawan ng
aralin. Tinatanggihan ng gateway ang anumang request na may `Origin` header,
kaya gumamit ng client na hindi browser, gaya ng `curl`.

## Mga File

| File | Nilalaman |
| --- | --- |
| `gateway.py` | Ang policy gateway, ang `running_stack()` helper, at ang fault na nagtatapon ng tugon. |
| `server.py` | `MCPServer` kasama ang `get_forecast` at `book_slot`, ang idempotent na `BookingStore`, at `ProviderStub`. |
| `client.py` | `HostClient`: pag-mirror ng header, limitadong step-up, konteksto ng trace, at ligtas na mga retry. |
| `tokens.py` | Ang issuer ng lab: mga HS256 token, hierarchy ng scope, pahintulot, at pagpapalitan ng code gamit ang `iss`. |
| `tracing.py` | W3C `traceparent` pag-parse, pag-filter ng baggage, at log ng span na nasa memorya. |
| `test_gateway.py` | 44 na test na pinangkat ayon sa pamantayan. |

## I-verify

```powershell
python -W error -m unittest -v test_gateway
```

Asahang papasa ang 44 na test. Offline ang mga ito at nagbi-bind lamang sa `127.0.0.1` sa
mga ephemeral port. `python -m pytest -q` pinapatakbo ang parehong mga test.

| Klase ng test | Pamantayan |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, at tumutugma ang bersiyon ng protocol sa body; `tools/list` nang wala ang `Mcp-Name` ay pumapasa. |
| `McpParamTests` | Isang wastong `Region` annotation, mga di-wastong annotation, at mga hindi pagtutugma ng header/at body. |
| `AuthorizationTests` | Magkakahiwalay ang mga pagkabigo sa issuer, audience, expiry, at signature (401) sa mga pagkabigo sa scope (403); hindi kailanman nagbibigay ng pahintulot ang mga header. |
| `StepUpTests` | Challenge, pahintulot, pagsasama ng mga scope, isang retry, pagtanggi, limitadong mga retry, at RFC 9207 `iss`. |
| `TraceTests` | Parehong trace ID at mga parent link sa provider, pinananatili ang `tracestate`, at inaalis ang sensitibong baggage. |
| `DroppedResponseTests` | Isang bagong request ID na may parehong operation key ay lumilikha ng iisang booking. |
| `DemoTests` | `client.py` ini-print ang output na nakadokumento sa aralin. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->