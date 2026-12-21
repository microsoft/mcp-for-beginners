# Tillståndslös kärna i Python

Den här lektionen är inriktad på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig upptäckt, metadata per anrop, explicita handtag och repliköverskridande
auktorisering. Läs [lektionen och varningen om identitet endast för lokal användning](../../README.md)
innan du kör HTTP-läget.

## Förkunskaper och installation

Använd Python 3.13.17. Skapa och aktivera en virtuell miljö i den här katalogen,
och installera sedan de exakta versionerna:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS//Linux aktiverar du med `source .venv/bin/activate` i stället.
De låsta versionerna är MCP SDK 2.3.0, Uvicorn 0.54.0 och httpx2 2.17.0.
SDK:ns lägsta stödda version är 2.0.0; 2.3.0 är målet för det här kodarkivet.

## Kör

```powershell
python -W error client.py
```

Förvänta dig upptäckt av `2026-07-28`, avvisning av den avsiktligt ej stödda
versionen (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`och
`Documents: guide`. Båda STDIO-anropen rapporterar replika `stdio`.

För HTTP ska servern fortsätta köras:

```powershell
python -W error server.py --http
```

I en annan terminal med samma miljö:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Förvänta dig olika repliker för skapandet och fortsättningen, samt `Documents: guide`.
Stoppa servern med Ctrl+C.

Gatewayen vidarebefordrar svarschunkar omedelbart, inklusive prenumerations
bekräftelser. Endast `subscriptions/listen` har ingen lästimeout; vanliga
anrop behåller en timeout på fem sekunder mot uppströmsservern. Den stänger uppströmssvaret
när nedströmsströmmen avslutas. Se [lektion 3.19](../../../19-subscriptions/README.md)
för ändringshändelser och ny listning; katalogen i den här korgen ändras inte.
Den uttryckliga serverversionen tillhandahåller de rekommenderade metadata för svarsidentitet
Den identiteten ersätter aldrig den pedagogiska autentiseringsuppgiften.

## Verifiera

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Förvänta dig fem godkända tester och två listade verktyg. Testerna startar och stoppar sina
egna servrar. API:ts ursprung och evidensbegränsningar finns i [lektionen](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->