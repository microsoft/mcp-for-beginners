# Valgfri øvelse: lokalt kodeoppslag via stdio

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk CPython **3.13.17** og **mcp==2.3.0**, som i
[Python-klientoppsettet](../README.md). Du trenger også Git.

Opprett et midlertidig Git-repositorium, velg det uttrykkelig, og bruk en MCP
klient til å oppdage og kalle et lokalt oppslagsverktøy. Ingen skykonto er nødvendig.
Etter at du har installert den fastlåste avhengigheten, trenger øvelsen ikke nettverkstilgang.

## Klargjør et midlertidig repositorium

Velg en **ny, tom** mappe. Disse eksemplene oppretter en
mappe kalt `lookup-fixture` i systemets midlertidige katalog og kopierer
bare det medfølgende eksempelet inn i den. Hvis denne banen allerede finnes, velger du en annen.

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

Klienten starter `server.py` med den valgte katalogen, sender en reell
`server/discover`, viser `find_symbol`og kaller den for `parse_config`. Resultatet
identifiserer definisjonen på linje 1 og et kall på linje 6 i
`load_config`. Prøv å redigere det midlertidige `example.py` og kjør klienten på nytt.
Når du er ferdig, fjerner du bare den midlertidige mappen du opprettet.

## Forstå grensene

- Å velge en mappe er ikke det samme som sandboxing. Serverprosessen har operativsystemtillatelsene til brukeren som startet den. Bruk en midlertidig mappe,
  undersøk alle servere før du kjører dem, og bruk isolering på operativsystemnivå ved behov.
  Denne testfixturen leser bare
- og oppretter ikke en indeks eller hurtigbuffer. `example.py` Andre lokale kodeoppslagsservere kan skrive indekser eller hurtigbuffere.
  Den `git init`
  skriver selv en `.git` katalog.
- Denne klienten kobler seg ikke til en modell. En modelltilkoblet klient kan sende
  returnerte kildelinjer til leverandøren sin. Gå gjennom data og tillatelser før
  du aktiverer en slik integrasjon; ikke send hemmeligheter.
- Verktøyet analyserer Python-syntaks uten å kjøre filen. Det rapporterer direkte
  navnekall, ikke en fullstendig eller verifisert kallgraf: aliaser, metoder,
  dynamiske kall, importer og kjøretidsatferd krever separat analyse.
  Kall i funksjonsdekoratorer og standardverdier tilordnes den omsluttende
  funksjonen, eller modulomfang hvis det ikke finnes en. Den leser maksimalt 64 KiB
  og avviser en symlenke `example.py`.

Kjør [de delte Python-testene for modul 03](../../../../tests/python/README.md)
for å teste oppdaging, kall og feilhåndtering. Som et eksempel fra fellesskapet,
[Sem](https://github.com/Ataraxy-Labs/sem) er en åpen kildekode-server for kodeoppslag
som bruker beslektede ideer på ekte repositorier. Den er ikke nødvendig eller
anbefalt av denne øvelsen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->