# Enterprisegodkendelse i Python

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør delegering af bruger, udvidelsen til klientlegitimationsoplysninger og Enterprise-Managed
Authorization mod en lokal IdP, en lokal MCP-godkendelsesserver og to
lokale MCP-servere. Læs [lektionens oversigt](../../README.md) først.

> [!CAUTION]
> Dette er undervisningseksempler, ikke produktionskode. De signerer tokens med
> midlertidige ES256-nøgler, der genereres i hukommelsen, bruger et fast klokkeslæt og sender
> "HTTP"-anmodninger via funktionskald. De udgiver ikke en JWKS, roterer ikke
> nøgler, opbevarer ikke hemmeligheder sikkert og åbner ikke en socket. Brug din identitetsudbyder og
> MCP SDK'ets OAuth-understøttelse i rigtige implementeringer.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/skal du aktivere med `source .venv/bin/activate` i stedet.
Den eneste versionslås er MCP SDK 2.3.0. Den installerer også PyJWT og `cryptography`, som
eksemplerne bruger til at signere tokens. Hvis du vil køre testene med pytest, skal du også installere
`"pytest>=9.2.0,<10"`. Standardbibliotekets `unittest` runner fungerer også.

## Kør

```powershell
python -W error demo.py
```

Demoen kører otte scenarier og udskriver én JSON-rapport. Rapporten
indeholder aldrig et token. Sammenlign den med
[det forventede output](../../README.md#expected-output).

Hvis du vil gendanne HTTP-transskriptionerne i `../../transcripts`, skal du køre:

```powershell
python -W error demo.py --write-transcripts
```

En test sammenligner de gemte transskriptioner med nyt output, så gendan dem
hver gang du ændrer et eksempel.

## Kontrollér

```powershell
python -W error -m pytest -q
```

Eller uden pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Forvent 33 beståede tests. De kræver ikke netværk: én test deaktiverer sockets og
kører alle scenarier. Hver test afsluttes med en revision, der kontrollerer hvert udstedt eller
accepteret token i forhold til grænserne fra konfigurationen, så et flow, der udvider
adgangen, får testen, der kørte det, til at fejle. Se
[Kontrollér funktionsmåden](../../README.md#verify-the-behavior) for at se, hvilke tests der er knyttet
til hvert kriterium.

## Indholdet i denne mappe

| Fil | Hvad den gør |
| --- | --- |
| `idp.py` | Enterprise-IdP. Logger brugere ind og udveksler derefter et ID-token med et ID-JAG (RFC 8693) under gruppepolitikken. |
| `authorization_server.py` | MCP-godkendelsesserver med en issuer, der indeholder en sti. Understøtter `authorization_code` med PKCE, `refresh_token`, `client_credentials`, og JWT-bearer-granttypen for ID-JAG'er. Afviser refresh tokens, medmindre det er konfigureret. |
| `resource_server.py` | HTTP-laget for MCP-serveren. Kontrollerer `typ`, `iss`, `aud`, scope og `Mcp-Method` samt `Mcp-Name` headere og leverer metadata for beskyttede ressourcer. |
| `discovery.py` | Opretter metadata-URL'er i SEP-2351-rækkefølgen og kontrollerer metadataene `issuer`. |
| `client.py` | De tre klienter: brugerdelegering, tjeneste og EMA-agent. Også RFC 9207-kontrollen, forhandlingen af udvidelser, reservefunktion og legitimationsoplysninger knyttet til issuer. |
| `world.py` | Kobler parterne sammen i én verden i hukommelsen, sender anmodninger videre efter vært og sti og afviser enhver vært, den ikke ejer. |
| `tokens.py` | Hjælpefunktioner til JWT-signering og -verificering, kun til undervisningsbrug. |
| `wire.py` | Små HTTP-lignende anmodnings- og svartyp­er. |
| `asgi.py` | En ASGI-adapter, så MCP SDK'ets OAuth-udbydere kan kalde eksemplerne in-process. |
| `demo.py` | Kører scenarierne, udskriver rapporten og gengiver transskriptionerne. |
| `test_enterprise_auth.py` | Testene. |

## Prøv en anden eksempelindstilling

`world.build_world()` modtager nøgleordsargumenter, der ændrer én ting ad gangen.
Slå for eksempel ID-JAG-profilen fra i godkendelsesserverens metadata
og giv EMA-agenten en reserveklient. Fra denne mappe:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Forventet output:

```text
200 ['fallback:authorization_code']
```

Uden `fallback=`rejser agenten en fejl `ExtensionUnavailable` før den sender
nogen tokenanmodning. Læs `build_world` i `world.py` for at se de andre indstillinger, såsom
også `metadata_location`, `issue_refresh_tokens`, `include_iss`, og
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->