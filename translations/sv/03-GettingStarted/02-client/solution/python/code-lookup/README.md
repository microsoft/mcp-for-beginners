# Valfri övning: lokal kodsökning via stdio

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd CPython **3.13.17** och **mcp==2.3.0**, som i
[Konfiguration av Python-klienten](../README.md). Du behöver också Git.

Skapa ett tillfälligt Git-arkiv, välj det uttryckligen och använd en MCP
klient för att hitta och anropa ett lokalt sökverktyg. Inget molnkonto behövs.
När det låsta beroendet har installerats behöver övningen ingen nätverksåtkomst.

## Förbered ett tillfälligt arkiv

Välj från den här katalogen en **ny, tom** mapp. Exemplen skapar en
mapp med namnet `lookup-fixture` i systemets temporära katalog och kopierar
endast det medföljande exemplet dit. Om sökvägen redan finns väljer du en annan.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS eller Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klienten startar `server.py` med den valda katalogen, skickar en riktig
`server/discover`, listar `find_symbol`, och anropar den för `parse_config`.
Resultatet identifierar dess definition på rad 1 och ett anrop på rad 6 inuti
`load_config`. Testa att redigera det tillfälliga `example.py` och kör om klienten.
När du är klar tar du endast bort den tillfälliga mapp du skapade.

## Förstå begränsningarna

- Att välja en mapp är inte sandboxing. Serverprocessen har de
  operativsystembehörigheter som tillhör användaren som startade den. Använd en tillfällig mapp,
  granska alla servrar innan du kör dem och använd isolering på OS-nivå vid behov.
- Den här testfixturen läser endast `example.py` och skapar inget index eller någon cache.
  Andra lokala kodsökningsservrar kan skriva index eller cache. `git init`
  själv skriver en `.git` katalog.
- Den här klienten ansluter inte till en modell. En modellansluten klient kan skicka
  returnerade källrader till sin leverantör. Granska data och behörigheter innan
  du aktiverar en sådan integration; skicka inte hemligheter.
- Verktyget parsar Python-syntax utan att köra filen. Det rapporterar direkta
  anrop av namn, inte en fullständig eller verifierad anropsgraf: alias, metoder,
  dynamiska anrop, importer och körningsbeteende kräver separat analys.
  Anrop i funktionsdekoratorer och standardvärden tillskrivs den omslutande
  funktionen eller modulomfånget om ingen sådan finns. Det läser högst 64 KiB
  och avvisar en symlänkad `example.py`.

Kör [de delade Python-testerna för modul 03](../../../../tests/python/README.md)
för att testa identifiering, anrop och felhantering. Som ett communityexempel,
[Sem](https://github.com/Ataraxy-Labs/sem) är en kodsökningsserver med öppen källkod
som tillämpar liknande idéer på riktiga arkiv. Den krävs inte och rekommenderas inte
i den här övningen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->