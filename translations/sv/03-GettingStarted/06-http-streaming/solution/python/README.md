# Strömma MCP-förlopp via HTTP

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal HTTP-server och klient som rapporterar förloppet under ett verktygsanrop.

## Det här får du lära dig

Ta emot förloppsaviseringar som är begränsade till en begäran via Streamable HTTP.
Aviseringarna hör till verktygsbegäran som utlöste dem.

## Förkunskaper

Använd CPython **3.13.17** och **mcp==2.3.0**.

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Aktivera på macOS eller Linux med `source .venv/bin/activate`.
Kör i en andra terminal med samma miljö `python client.py`.
Slutpunkten är `http://127.0.0.1:8000/mcp`.
Räkna med ökande förloppsrapporter `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, följt
av de bearbetade filnamnen och meddelandet `hello`.

## Vad du lär dig

`process_files` simulerar arbete; den läser inte filer från disk.
`ctx.report_progress` skickar aviseringar som Server-Sent Events (SSE) i
HTTP POST-svaret. En vanlig FastAPI- `/stream` route är inte en MCP-
implementering och används inte här. Den gamla `welcome.html` tillhandahålls inte av
det här exemplet.

Servern är tillståndslös: varje begäran har sin egen protokollkontext. Den
binder endast till loopback (den lokala datorn) och validerar Host- och Origin-
headers för att begränsa vilka adresser och webbläsarursprung den godtar.
Klienten använder modern upptäckt och metadata per begäran. Den skickar inte
`initialize`, använder ingen sessionsheader och öppnar ingen fristående GET-ström.
Aktivera inte `json_response=True` när du behöver strömmat förlopp.
Den här oautentiserade lokala lektionen är inte en internetdistribution; gå vidare till
auktoriseringslektionen innan du gör en slutpunkt tillgänglig för andra användare.

Kör [de gemensamma Python-testerna](../../../tests/python/README.md) från
lagringsplatsens rot. De verifierar verkligt HTTP-förlopp, routningsheaders, versions-
fel och avvisade Host-/och Origin-värden.

Källmönster: [SDK-förlopp](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
och [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Felsökning

Om klienten inte kan ansluta kontrollerar du att servern fortfarande körs i den
första terminalen och att port 8000 inte redan används. Om importerna misslyckas
aktiverar du miljön där du installerade kraven.

## Kontrollera vad du har lärt dig

Läser `process_files` filer från disk? Nej. Den simulerar arbete och rapporterar
förlopp för de angivna namnen.

## Sammanfattning

Klienten tar emot förlopp som är begränsat till en begäran medan den lokala HTTP-servern körs.

## Vad händer härnäst

Fortsätt med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->