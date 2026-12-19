# Valgfri øvelse: lokalt kodeopslag over stdio

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug CPython **3.13.17** og **mcp==2.3.0**, som i
[opsætningen af Python-klienten](../README.md). Du skal også bruge Git.

Opret et midlertidigt Git-arkiv, vælg det eksplicit, og brug en MCP
klient til at finde og kalde et lokalt opslagsværktøj. Du behøver ikke en cloudkonto.
Når den fastlåste afhængighed er installeret, kræver øvelsen ingen netværksadgang.

## Klargør et midlertidigt arkiv

Vælg fra denne mappe en **ny, tom** mappe. Disse eksempler opretter en
mappe med navnet `lookup-fixture` i systemets midlertidige mappe og kopierer
kun det medfølgende eksempel ind i den. Hvis stien allerede findes, skal du vælge en anden.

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

Klienten starter `server.py` med den valgte mappe, sender en faktisk
`server/discover`, viser `find_symbol`, og kalder den med `parse_config`. Den
resultatet identificerer definitionen på linje 1 og et kald på linje 6 i
`load_config`Prøv at redigere det midlertidige `example.py` og kør klienten igen.
Når du er færdig, skal du kun fjerne den midlertidige mappe, du oprettede.

## Forstå begrænsningerne

- Det er ikke det samme som sandboxing at vælge en mappe. Serverprocessen har de
  operativsystemtilladelser, som brugeren, der startede den, har. Brug en midlertidig mappe,
  undersøg enhver server, før du kører den, og brug isolation på operativsystemniveau efter behov.
- Denne testopsætning læser kun `example.py` og opretter ikke et indeks eller en cache.
  Andre lokale servere til kodeopslag kan skrive indekser eller cacher. `git init`
  skriver selv en `.git` mappe.
- Denne klient opretter ikke forbindelse til en model. En klient, der er forbundet til en model, kan sende
  returnerede kildelinjer til sin udbyder. Gennemgå data og tilladelser, før du
  aktiverer en sådan integration; send ikke hemmeligheder.
- Værktøjet fortolker Python-syntaks uden at køre filen. Det rapporterer direkte
  navnekald, ikke en komplet eller verificeret kaldgraf: aliaser, metoder,
  dynamiske kald, importer og kørselsadfærd kræver særskilt analyse.
  Kald i funktionsdekoratorer og standardværdier tilskrives den omsluttende
  funktion eller modulniveau, hvis der ikke er en sådan. Det læser højst 64 KiB
  og afviser filer med symbolske links såsom `example.py`.

Kør [de fælles Python-tests for modul 03](../../../../tests/python/README.md)
for at afprøve registrering, kald og fejlhåndtering. Som eksempel fra fællesskabet er
[Sem](https://github.com/Ataraxy-Labs/sem) en open source-server til kodeopslag,
der anvender beslægtede idéer på rigtige arkiver. Den er hverken påkrævet eller
anbefalet i denne øvelse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->