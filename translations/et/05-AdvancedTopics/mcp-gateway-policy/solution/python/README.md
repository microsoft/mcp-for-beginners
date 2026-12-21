# Lüüsi poliitika Pythonis

> See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita loopback-aadressil poliitikalüüs, MCP-server ja teenusepakkuja asendusserver ning seejärel
jälgi, kuidas host-klient peegeldab päiseid, tõstab skoopide taset, kannab jälge ja proovib
kadunud kirjutustoimingut turvaliselt uuesti. Loe kõigepealt [õppetunni ülevaadet](../../README.md) läbi.

## Eeltingimused ja seadistus

Kasuta Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveeri käsuga `source .venv/bin/activate` selle asemel.
Ainus fikseeritud sõltuvus on MCP SDK 2.3.0. Labor impordib ka `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`ja `opentelemetry-api`mille
see SDK väljalase paigaldab.

## Käivita

```powershell
python -W error client.py
```

Klient käivitab teenusepakkuja, MCP-serveri ja lüüsi vabadel loopback-portidel,
käivitab ühe läbikäigu ja väljastab viis JSON-rida. Võrdle neid
väljundiga [oodatava](../../README.md#run-the-lab).

Et hoida kogu pinu töös ja saata ise päringuid, käivita
`python gateway.py --port 8765`. See väljastab lüüsi URL-i ja labori väljastaja,
ning töötab, kuni vajutad Ctrl+C. Ava selles kataloogis teises terminalis ja genereeri
selle lüüsi jaoks labori token:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Saada see kujul `Authorization: Bearer <token>` koos marsruutimise päistega, mida
Õppetund kirjeldab. Lüüs lükkab tagasi kõik päringud, millel on `Origin` päis,
seega kasuta brauserivälist klienti, näiteks `curl`.

## Failid

| Fail | Sisu |
| --- | --- |
| `gateway.py` | Poliitikalüüs, `running_stack()` abiline ja kaotatud vastuse tõrge. |
| `server.py` | `MCPServer` koos `get_forecast` ja `book_slot`, idempotentne `BookingStore`ning `ProviderStub`. |
| `client.py` | `HostClient`: päiste peegeldamine, piiratud astmeline tõstmine, jälje kontekst ja turvalised korduskatsed. |
| `tokens.py` | Labori väljastaja: HS256 tokenid, skoopide hierarhia, nõusolek ja koodivahetus koos `iss`. |
| `tracing.py` | W3C `traceparent` parsimine, pagasi filtreerimine ja mälusisene jäljelogi. |
| `test_gateway.py` | 44 testi, rühmitatud kriteeriumi järgi. |

## Kontrollimine

```powershell
python -W error -m unittest -v test_gateway
```

Eeldatavasti läbivad kõik 44 testi. Need töötavad võrguta ja seovad ainult aadressi `127.0.0.1` külge, kasutades
Käsk `python -m pytest -q` käivitab samad testid.

| Testiklass | Kriteerium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, ning protokolliversioon vastavad päringu sisule; `tools/list` ilma `Mcp-Name` läbib testi. |
| `McpParamTests` | Kehtiv `Region` annotatsioon, vigased annotatsioonid ja päise/sisu mittevastavused. |
| `AuthorizationTests` | Väljastaja, sihtrühma, aegumise ja allkirja vead (401) on skoopide vigadest eraldi (403); päised ei anna kunagi autoriseerimisõigust. |
| `StepUpTests` | Väljakutse, nõusolek, skoopide ühend, üks korduskatse, keeldumine, piiratud korduskatsed ja RFC 9207 `iss`. |
| `TraceTests` | Sama jälje ID ja vanemlingid säilivad teenusepakkuja kaudu; alles jäetakse `tracestate`, tundlik pagas eemaldatakse. |
| `DroppedResponseTests` | Uus päringu ID sama toimingu võtmega tagab ühe broneeringu. |
| `DemoTests` | `client.py` väljastab õppetunnis dokumenteeritud väljundi. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->