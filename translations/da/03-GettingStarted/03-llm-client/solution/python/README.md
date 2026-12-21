# Forbind en model med MCP-værktøjer

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Forbind en model med en lokal MCP-lommeregner via en Python-klient.

## Det lærer du

Lad modellen vælge et værktøj og returnere resultatet til et endeligt svar.

## Forudsætninger

Brug CPython **3.13.17**, **mcp==2.3.0**, og **openai==3.44.0**.
Du skal bruge en OpenAI-kompatibel udbyder og en konfigureret model.
Gennemgå [Python-klienteksemplet](../../../02-client/solution/python/README.md)
til værktøjsopdagelse og stdio (standard input og output).

## Opsætning og kørsel

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

På macOS eller Linux skal du bruge `source .venv/bin/activate` og
`[ -e .env ] || cp .env.example .env`. Kopieringstrinnet bevarer en eksisterende
`.env` fil.
Udfyld `OPENAI_BASE_URL`, `OPENAI_API_KEY`, og `OPENAI_MODEL` i `.env`.
Brug et OpenAI-kompatibelt slutpunkt, f.eks. dit Azure OpenAI-ressources
`https://<resource>.openai.azure.com/openai/v1/`, og navnet på din udrullede model.
Commitér aldrig `.env` eller send udbyderens legitimationsoplysninger til MCP-serveren.
Hold filen privat; forespørgsler til udbyderen kan medføre omkostninger.
Udbyderen modtager prompten, værktøjsbeskrivelserne og værktøjsresultaterne. Brug
ikke-følsomme eksempler, og gennemgå udbyderens politikker for datahåndtering.

```powershell
python client.py
```

Gennemgå det foreslåede værktøjsnavn og argumenterne, og indtast `y` for at godkende
kaldet. Et afslag eller ikke-interaktivt input medfører, at handlingen afvises uden at kalde
værktøjet. Klienten udskriver modellens endelige svar til `Add 2 to 20`. Det korrekte
aritmetiske resultat er `22`, men modellens formulering og adfærd kan variere.

Klienten starter `server.py` via stdio og finder eksplicit den moderne
server, annoncerer dens værktøjsskemaer til modellen, spørger før den udfører det valgte MCP-
værktøj og returnerer værktøjsresultatet til udbyderen for et endeligt svar.
Ukendte værktøjsnavne og ugyldige JSON-argumenter giver en eksplicit fejl.

## Fejlfinding

Hvis en påkrævet `OPENAI_` variabel mangler, skal du kontrollere, at `.env` findes i denne
mappe og indeholder slutpunktet, API-nøglen og navnet på den udrullede model. Hvis
udbyderen afviser en anmodning, skal du kontrollere værdierne og udrulningens
tilgængelighed uden at dele din nøgle.

## Hvad du lærer og verificerer

Modellen vælger værktøjet; MCP-klienten udfører det. Et værktøjsskema beskriver
dets inputparametre. Hvis du beholder det oprindelige assistent-værktøjskald og dets
`tool_call_id` (identifikator, der knytter et resultat til kaldet) i udbyderens
samtale kan modellen bruge resultatet i stedet for at gætte.

Kør [de delte Python-tests](../../../tests/python/README.md) fra
repository-roden. Den offline udbyder-mock anmoder `add(2, 20)` gennem en
ægte SDK-klient og verificerer, at `22` returneres til udbyderen.
Kørsel i cloudmiljøet i realtid kræver udbyderens legitimationsoplysninger og en udrullet model.

Kildemønster: [officiel SDK-klient](https://py.sdk.modelcontextprotocol.io/client/).

## Tjek din forståelse

Hvem udfører det værktøj, modellen vælger? MCP-klienten kalder MCP-serveren,
og returnerer derefter resultatet til modellen.

## Opsummering

Klienten udfører det værktøj, modellen har valgt, og returnerer resultatet til modellen.

## Næste trin

Fortsæt med [at bruge en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->