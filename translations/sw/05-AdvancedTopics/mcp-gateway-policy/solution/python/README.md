# Sera ya lango katika Python

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha lango la sera, seva ya MCP, na kigezo cha mtoa huduma kwenye loopback, kisha
tazama mteja mwenyeji akiakisi vichwa, akiongeza viwango vya upeo, akibeba ufuatiliaji, na kujaribu tena
uandishi uliopotea kwa usalama. Soma [muhtasari wa somo](../../README.md) kwanza.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa `source .venv/bin/activate` badala yake.
Mtego pekee ni MCP SDK 2.3.0. Maabara pia huleta `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, na `opentelemetry-api`, ambazo
toleo hilo la SDK husakinisha.

## Endesha

```powershell
python -W error client.py
```

Mteja huwasha mtoa huduma, seva ya MCP, na lango kwenye bandari za loopback zisizotumika,
huendesha mwongozo mmoja, na kuchapisha mistari mitano ya JSON. Zilinganishe
na [matokeo yanayotarajiwa](../../README.md#run-the-lab).

Ili kuweka stack ikiendelea kufanya kazi ili uweze kutuma maombi yako mwenyewe, endesha
`python gateway.py --port 8765`. Huchapisha URL ya lango na mtoaji wa tokeni wa maabara,
na huendelea hadi ubonyeze Ctrl+C. Katika terminal nyingine kwenye saraka hii, tengeneza
tokeni ya maabara kwa lango hilo:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Itume kama `Authorization: Bearer <token>` pamoja na vichwa vya uelekezaji ambavyo
somo linaeleza. Lango hukataa ombi lolote ambalo lina `Origin` , kwa hiyo tumia mteja asiye wa kivinjari kama vile
mteja asiye wa kivinjari kama vile `curl`.

## Faili

| Faili | Kilichomo |
| --- | --- |
| `gateway.py` | Lango la sera, `running_stack()` kisaidizi, na hitilafu ya jibu lililodondoshwa. |
| `server.py` | `MCPServer` pamoja na `get_forecast` na `book_slot`, ile isiyorudia kitendo, `BookingStore`, na `ProviderStub`. |
| `client.py` | `HostClient`: uakisi wa vichwa, uongezaji wa upeo wenye kikomo, muktadha wa ufuatiliaji, na majaribio tena salama. |
| `tokens.py` | Mtoaji wa maabara: tokeni za HS256, ngazi za upeo, ridhaa, na ubadilishanaji wa msimbo wenye `iss`. |
| `tracing.py` | uchanganuzi wa W3C, uchujaji wa baggage, na kumbukumbu ya span iliyo kwenye kumbukumbu. `traceparent` majaribio 44 yaliyopangwa kulingana na kigezo. |
| `test_gateway.py` | majaribio 44 yaliyopangwa kulingana na kigezo. |

## Thibitisha

```powershell
python -W error -m unittest -v test_gateway
```

Tarajia majaribio 44 yapite. Hayahitaji mtandao na hufungamana tu na `127.0.0.1` kwenye
bandari za muda. `python -m pytest -q` huendesha majaribio yaleyale.

| Darasa la jaribio | Kigezo |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, na toleo la itifaki vinalingana na mwili; `tools/list` bila `Mcp-Name` hufaulu. |
| `McpParamTests` | Maelezo halali ya `Region` maelezo, maelezo batili, na kutolingana kwa kichwa/na mwili. |
| `AuthorizationTests` | Makosa ya mtoaji, hadhira, kuisha kwa muda, na sahihi (401) yanatofautishwa na makosa ya upeo (403); vichwa havitoi idhini. |
| `StepUpTests` | Changamoto, ridhaa, muungano wa upeo, jaribio moja tena, kukataa, majaribio tena yenye kikomo, na RFC 9207 `iss`. |
| `TraceTests` | Kitambulisho kilekile cha ufuatiliaji na viungo vya mzazi kupitia mtoa huduma, vikihifadhiwa `tracestate`, huku baggage nyeti ikiondolewa. |
| `DroppedResponseTests` | Kitambulisho kipya cha ombi chenye ufunguo uleule wa operesheni huweka nafasi moja ya kuhifadhi. |
| `DemoTests` | `client.py` huchapisha matokeo yaliyoandikwa kwenye somo. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->