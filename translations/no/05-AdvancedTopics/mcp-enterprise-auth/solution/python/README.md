# Enterprise-autentisering i Python

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør brukerdelegering, utvidelsen for klientlegitimasjon og Enterprise-Managed
Authorization mot en lokal IdP, en lokal MCP-autorisasjonsserver og to
lokale MCP-servere. Les [leksjonsoversikten](../../README.md) først.

> [!CAUTION]
> Dette er undervisningseksempler, ikke produksjonskode. De signerer tokener med
> midlertidige ES256-nøkler som genereres i minnet, bruker en fast klokke og sender
> «HTTP»-forespørsler via funksjonskall. De publiserer ikke en JWKS, roterer ikke
> nøkler, lagrer ikke hemmeligheter på en sikker måte og åpner ingen sokkel. Bruk identitetsleverandøren din og
> OAuth-støtten i MCP SDK i reelle utrullinger.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktiver med `source .venv/bin/activate` i stedet.
Den eneste låste avhengigheten er MCP SDK 2.3.0. Den installerer også PyJWT og `cryptography`, som
eksempeloppsettene bruker til å signere tokener. Hvis du vil kjøre testene med pytest, installerer du også
`"pytest>=9.2.0,<10"`. Standardbibliotekets `unittest` runner fungerer også.

## Kjør

```powershell
python -W error demo.py
```

Demoen kjører åtte scenarioer og skriver ut én JSON-rapport. Rapporten inneholder aldri
et token. Sammenlign den med
[forventet utdata](../../README.md#expected-output).

Hvis du vil generere HTTP-transkripsjonene på nytt i `../../transcripts`, kjør:

```powershell
python -W error demo.py --write-transcripts
```

En test sammenligner de innsendte transkripsjonene med nye utdata, så generer dem på nytt
hver gang du endrer et eksempeloppsett.

## Verifisering

```powershell
python -W error -m pytest -q
```

Eller, uten pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Forvent 33 tester som består. De trenger ikke nettverk: én test deaktiverer sokler og
kjører alle scenarioene. Hver test avsluttes med en revisjon som kontrollerer hvert utstedte eller
godtatte token opp mot grenser hentet fra konfigurasjonen, slik at en flyt som utvider
tilgangen, får testen som kjørte den, til å feile. Se
[Verifiser virkemåten](../../README.md#verify-the-behavior) for testene som er knyttet
til hvert kriterium.

## Hva finnes i denne katalogen

| Fil | Hva den gjør |
| --- | --- |
| `idp.py` | Enterprise-IdP. Logger brukere inn og utveksler deretter et ID-token mot et ID-JAG (RFC 8693) i henhold til gruppepolicy. |
| `authorization_server.py` | MCP-autorisasjonsserver med en issuer som inneholder en bane. Støtter `authorization_code` med PKCE, `refresh_token`, `client_credentials`og JWT bearer-grantet for ID-JAG-er. Avslår fornyingstokener med mindre dette er konfigurert. |
| `resource_server.py` | HTTP-lag for MCP-serveren. Kontrollerer `typ`, `iss`, `aud`, omfang og `Mcp-Method` samt `Mcp-Name` headere, og leverer metadata for beskyttede ressurser. |
| `discovery.py` | Bygger metadata-URL-er i SEP-2351-rekkefølge og kontrollerer metadataene `issuer`. |
| `client.py` | De tre klientene: brukerdelegering, tjeneste og EMA-agent. Også RFC 9207-kontrollen, forhandlingen om utvidelser, reservealternativet og legitimasjon knyttet til issuer. |
| `world.py` | Kobler partene sammen i én verden i minnet, sender forespørsler basert på vert og bane og avviser verter den ikke eier. |
| `tokens.py` | Hjelpefunksjoner for JWT-signering og -verifisering, kun til undervisning. |
| `wire.py` | Små forespørsels- og svartypene som etterligner HTTP. |
| `asgi.py` | En ASGI-adapter som gjør at MCP SDKs OAuth-leverandører kan kalle eksempeloppsettene direkte i prosessen. |
| `demo.py` | Kjører scenarioene, skriver ut rapporten og gjengir transkripsjonene. |
| `test_enterprise_auth.py` | Testene. |

## Prøv en annen innstilling for eksempeloppsettet

`world.build_world()` tar navngitte argumenter som endrer én ting om gangen.
Du kan for eksempel slå av ID-JAG-profilen i metadataene til autorisasjonsserveren
og gi EMA-agenten en reserveklient. Fra denne katalogen:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Forventet utdata:

```text
200 ['fallback:authorization_code']
```

Uten `fallback=`, utløser agenten `ExtensionUnavailable` før den sender
noen tokenforespørsel. Les `build_world` i `world.py` for de andre innstillingene, for eksempel
som `metadata_location`, `issue_refresh_tokens`, `include_iss`, og
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->