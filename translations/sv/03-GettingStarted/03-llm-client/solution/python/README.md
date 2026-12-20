# Anslut en modell till MCP-verktyg

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Anslut en modell till en lokal MCP-kalkylator via en Python-klient.

## Vad du lär dig

Låt modellen välja ett verktyg och returnera resultatet för ett slutligt svar.

## Förkunskaper

Använd CPython **3.13.17**, **mcp==2.3.0**, och **openai==3.44.0**.
Du behöver en OpenAI-kompatibel leverantör och en konfigurerad modell.
Granska [Python-klientexemplet](../../../02-client/solution/python/README.md)
för upptäckt och stdio (standard in- och utdata).

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

På macOS eller Linux använder du `source .venv/bin/activate` och
`[ -e .env ] || cp .env.example .env`. Kopieringssteget bevarar en befintlig
`.env` fil.
Fyll i `OPENAI_BASE_URL`, `OPENAI_API_KEY`och `OPENAI_MODEL` i `.env`.
Använd en OpenAI-kompatibel slutpunkt, till exempel din Azure OpenAI-resurs
`https://<resource>.openai.azure.com/openai/v1/`, och namnet på din distribuerade modell.
Checka aldrig in `.env` eller skicka leverantörens autentiseringsuppgift till MCP-servern.
Håll filen privat; anrop till leverantören kan medföra kostnader.
Leverantören tar emot prompten, verktygsbeskrivningarna och verktygsresultaten. Använd
icke-känsliga exempel och granska leverantörens policyer för datahantering.

```powershell
python client.py
```

Granska det föreslagna verktygsnamnet och argumenten och ange sedan `y` för att godkänna
anropet. Ett avslag eller indata utan interaktivitet leder till ett säkert avbrott utan att anropa
verktyget. Klienten skriver ut modellens slutliga svar till `Add 2 to 20`. Det korrekta
aritmetiska resultatet är `22`, men modellens formulering och beteende kan variera.

Klienten startar `server.py` via stdio och identifierar uttryckligen den moderna
servern, presenterar dess verktygsscheman för modellen, frågar innan det valda MCP-
verktyget körs och returnerar verktygsresultatet till leverantören för ett slutligt svar.
Okända verktygsnamn och felaktigt formaterade JSON-argument ger ett tydligt fel.

## Felsökning

Om en obligatorisk `OPENAI_` variabel saknas kontrollerar du att `.env` finns i den här
katalogen och innehåller slutpunkten, API-nyckeln och namnet på den distribuerade modellen. Om
leverantören avvisar en begäran kontrollerar du dessa värden och distributionens
tillgänglighet utan att dela din nyckel.

## Vad du lär dig och verifierar

Modellen väljer verktyget; MCP-klienten kör det. Ett verktygsschema beskriver
dess indataparametrar. Genom att behålla det ursprungliga verktygsanropet från assistenten och dess
`tool_call_id` (identifierare som kopplar ett resultat till anropet) i leverantörens
konversation kan modellen använda resultatet i stället för att gissa.

Kör [de delade Python-testerna](../../../tests/python/README.md) från
förvarets rotkatalog. Den offline-mockade leverantören begär `add(2, 20)` via en
riktig SDK-klient och verifierar att `22` returneras till leverantören.
Körning i molnet i realtid kräver leverantörens autentiseringsuppgifter och en distribuerad modell.

Källmönster: [officiell SDK-klient](https://py.sdk.modelcontextprotocol.io/client/).

## Kontrollera dina kunskaper

Vem kör verktyget som modellen väljer? MCP-klienten anropar MCP-servern,
och returnerar sedan resultatet till modellen.

## Sammanfattning

Klienten kör det verktyg som modellen har valt och returnerar resultatet till modellen.

## Nästa steg

Fortsätt med [att använda en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->