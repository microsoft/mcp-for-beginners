# Enterprise-autentisering i Python

> Den här lektionen riktar sig mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör användardelegering, tillägget för klientautentiseringsuppgifter och Enterprise-Managed
Authorization mot en lokal IdP, en lokal MCP-auktoriseringsserver och två
lokala MCP-servrar. Läs [lektionens översikt](../../README.md) först.

> [!CAUTION]
> Det här är undervisningsexempel, inte produktionskod. De signerar token med
> ES256-nycklar som genereras tillfälligt i minnet, använder en fast klocka och skickar
> ”HTTP”-förfrågningar via funktionsanrop. De publicerar ingen JWKS, roterar inte
> nycklar, lagrar inte hemligheter säkert och öppnar ingen socket. Använd din identitetsleverantör och
> MCP SDK:s OAuth-stöd i riktiga driftsättningar.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktivera med `source .venv/bin/activate` i stället.
Den enda versionslåsningen är MCP SDK 2.3.0. Det installerar även PyJWT och `cryptography`, som
fixturerna använder för att signera token. För att köra testerna med pytest installerar du även
`"pytest>=9.2.0,<10"`Python-standardbibliotekets `unittest` körning fungerar också.

## Kör

```powershell
python -W error demo.py
```

Demon kör åtta scenarier och skriver ut en JSON-rapport. Rapporten innehåller aldrig
en token. Jämför den med
[det förväntade resultatet](../../README.md#expected-output).

För att återskapa HTTP-transkripten i `../../transcripts`, kör:

```powershell
python -W error demo.py --write-transcripts
```

Ett test jämför de incheckade transkripten med nygenererade utdata, så återskapa dem
när du ändrar en fixtur.

## Verifiera

```powershell
python -W error -m pytest -q
```

Eller, utan pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Förvänta dig 33 godkända tester. De behöver inget nätverk: ett test inaktiverar sockets och
kör varje scenario. Varje test avslutas med en granskning som kontrollerar varje utfärdad eller
godkänd token mot gränser hämtade från konfigurationen, så ett flöde som utökar
åtkomsten gör att testet som körde det misslyckas. Se
[Verifiera beteendet](../../README.md#verify-the-behavior) för testerna som kopplats
till varje kriterium.

## Innehållet i den här katalogen

| Fil | Vad den gör |
| --- | --- |
| `idp.py` | Enterprise-IdP. Loggar in användare och byter sedan en ID-token mot en ID-JAG (RFC 8693) enligt gruppolicy. |
| `authorization_server.py` | MCP-auktoriseringsserver med en sökvägsbaserad issuer. Stödjer `authorization_code` med PKCE, `refresh_token`, `client_credentials`och JWT-bärarbeviljandet för ID-JAG:er. Avböjer refresh tokens om det inte har konfigurerats. |
| `resource_server.py` | HTTP-lager för MCP-servern. Kontrollerar `typ`, `iss`, `aud`, scope och `Mcp-Method` samt `Mcp-Name` headers, och tillhandahåller metadata för skyddade resurser. |
| `discovery.py` | Bygger metadata-URL:er i SEP-2351-ordning och kontrollerar metadata `issuer`. |
| `client.py` | De tre klienterna: användardelegering, tjänst och EMA-agent. Även RFC 9207-kontrollen, tilläggsförhandling, reservlösning och autentiseringsuppgifter knutna till issuer. |
| `world.py` | Kopplar samman parterna i en värld i minnet, skickar förfrågningar vidare efter värd och sökväg och avvisar alla värdar den inte äger. |
| `tokens.py` | Hjälpfunktioner för JWT-signering och verifiering, endast avsedda för undervisning. |
| `wire.py` | Små HTTP-liknande förfrågnings- och svarstyper. |
| `asgi.py` | En ASGI-adapter så att MCP SDK:s OAuth-leverantörer kan anropa fixturerna i processen. |
| `demo.py` | Kör scenarierna, skriver ut rapporten och återger transkripten. |
| `test_enterprise_auth.py` | Testerna. |

## Prova en annan fixturinställning

`world.build_world()` tar sökordsargument som ändrar en sak i taget.
Till exempel kan du inaktivera ID-JAG-profilen i auktoriseringsserverns metadata
och ge EMA-agenten en reservklient. Kör från den här katalogen:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Förväntad utdata:

```text
200 ['fallback:authorization_code']
```

Utan `fallback=`, kastar agenten `ExtensionUnavailable` innan den skickar
någon tokenbegäran. Läs `build_world` i `world.py` för de andra inställningarna, till exempel
som `metadata_location`, `issue_refresh_tokens`, `include_iss`, och
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->