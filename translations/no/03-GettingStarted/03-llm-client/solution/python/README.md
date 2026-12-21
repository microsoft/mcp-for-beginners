# Koble en modell til MCP-verktøy

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koble en modell til en lokal MCP-kalkulator via en Python-klient.

## Dette lærer du

La modellen velge et verktøy og returnere resultatet for et endelig svar.

## Forutsetninger

Bruk CPython **3.13.17**, **mcp==2.3.0**, og **openai==3.44.0**.
Du trenger en OpenAI-kompatibel leverandør og en konfigurert modell.
Se gjennom [Python-klienteksempelet](../../../02-client/solution/python/README.md)
for oppdagelse og stdio (standard input og output).

## Konfigurer og kjør

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

På macOS eller Linux bruker du `source .venv/bin/activate` og
`[ -e .env ] || cp .env.example .env`. Kopieringstrinnet bevarer en eksisterende
`.env` fil.
Fyll inn `OPENAI_BASE_URL`, `OPENAI_API_KEY`, og `OPENAI_MODEL` i `.env`.
Bruk et OpenAI-kompatibelt endepunkt, for eksempel Azure OpenAI-ressursens
`https://<resource>.openai.azure.com/openai/v1/`, og navnet på den distribuerte modellen.
Aldri sjekk inn `.env` eller send leverandørlegitimasjonen til MCP-serveren.
Hold filen privat; forespørsler til leverandøren kan medføre kostnader.
Leverandøren mottar ledeteksten, verktøybeskrivelsene og verktøyresultatene. Bruk
ikke-sensitive eksempler, og gå gjennom leverandørens retningslinjer for datahåndtering.

```powershell
python client.py
```

Gå gjennom det foreslåtte verktøynavnet og argumentene, og skriv deretter inn `y` for å godkjenne
kallet. Et avslag eller ikke-interaktiv inndata medfører sikker avvisning uten å kalle
verktøyet. Klienten skriver modellens endelige svar til `Add 2 to 20`. Det korrekte
aritmetiske resultatet er `22`, men modellens formulering og atferd kan variere.

Klienten starter `server.py` via stdio, oppdager eksplisitt den moderne
serveren, gjør verktøyskjemaene tilgjengelige for modellen, spør før det valgte MCP-
verktøyet kjøres, og returnerer verktøyresultatet til leverandøren for et endelig svar.
Ukjente verktøynavn og feilformaterte JSON-argumenter håndteres med eksplisitt feil.

## Feilsøking

Hvis en nødvendig `OPENAI_` variabel mangler, kontroller at `.env` finnes i denne
katalogen og inneholder endepunktet, API-nøkkelen og navnet på den distribuerte modellen. Hvis
leverandøren avviser en forespørsel, kontroller disse verdiene og distribusjonens
tilgjengelighet uten å dele nøkkelen din.

## Dette lærer og verifiserer du

Modellen velger verktøyet; MCP-klienten kjører det. Et verktøyskjema beskriver
inndataparametrene. Når det opprinnelige verktøykallet fra assistenten og dets
`tool_call_id` (identifikatoren som knytter et resultat til kallet) beholdes i leverandørens
samtale, kan modellen bruke resultatet i stedet for å gjette.

Kjør [de delte Python-testene](../../../tests/python/README.md) fra
rotkatalogen til repositoriet. Den frakoblede leverandør-mocken sender forespørsler `add(2, 20)` gjennom en
ekte SDK-klient og kontrollerer at `22` returneres til leverandøren.
Kjøring mot en aktiv skytjeneste krever leverandørlegitimasjon og en distribuert modell.

Kildemønster: [den offisielle SDK-klienten](https://py.sdk.modelcontextprotocol.io/client/).

## Test forståelsen din

Hvem kjører verktøyet modellen velger? MCP-klienten kaller MCP-serveren,
og returnerer deretter resultatet til modellen.

## Oppsummering

Klienten kjører verktøyet modellen valgte, og returnerer resultatet til modellen.

## Hva nå

Fortsett med [ved å bruke en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->