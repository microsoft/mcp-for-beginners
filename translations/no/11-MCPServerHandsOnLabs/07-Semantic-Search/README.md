# Integrering av semantisk søk

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
De [leverandør- og repository-adapterne](../../../../11-MCPServerHandsOnLabs/solution/retail.py) og
[innlesingskommandoen](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) er den kjørbare kilden for dette trinnet.
Beregn 45–90 minutter, utenom oppsett og klargjøring av skytjenester. Fullfør
[verktøyutvikling](../06-Tools/README.md). Aktiv innlesing og søk krever
databasen fra lab 04 og den valgfrie leverandørkonfigurasjonen fra lab 03;
adaptertestene krever ingen av tjenestene.

## Læringsmål

- Integrer Azure OpenAI-embeddings i Microsoft Foundry.
- Bruk cosinuslikhet med pgvector.
- Bygg produktsøk med naturlig språk.
- Kombiner signaler fra fulltekstsøk og vektorer.
- Mål og optimaliser vektorspørringer.
- Generer anbefalinger basert på produktsimilaritet.

## Sørg for at innlesing og gjenfinning er kompatible

En embedding er en numerisk representasjon, ikke en dokumentidentifikator eller en
tillatelse. Sammenlign bare vektorer hvis de er produsert med kompatible
modell-/og distribusjonsinnstillinger og dimensjoner. Dette eksemplet ber om 1536 dimensjoner
og lagrer `vector(1536)`. Velg en distribusjon som støtter denne forespørselen;
ikke gå ut fra at den er kompatibel basert på distribusjonsnavnet brukeren har valgt.

Appens leverandøradapter bruker ressursens endepunkt pluss
`/openai/v1/embeddings`. Forespørselens `model` er det faktiske distribusjonsnavnet.
Den henter et separat Entra-tilgangstoken for leverandøren og videresender ikke
et MCP-token. Se [den offisielle veiledningen for embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Det finnes ingen reservefunksjon som bruker tilfeldige vektorer eller oppdiktede rangeringer. HTTP-feil vises som
feil; vektorer med ugyldig format, ikke-endelige verdier, nullverdier eller feil lengde avvises.
Testen med injisert leverandør kontrollerer formen på den utgående forespørselen og svaret,
men det kreves et direkte kall med
riktig legitimasjon for å kontrollere en faktisk distribusjon og identitet.

## Generer produktvektorer

Fullfør [databaseoppsettet](../04-Database/README.md) og
[leverandørkonfigurasjonen](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Gå gjennom beskrivelsene før du sender dem til en ekstern leverandør. De
inkluderte postene er syntetiske; ekte katalog-/og kundedata kan ha ytterligere krav til
datalagringssted og konfidensialitet.

Oppgi `INGEST_DATABASE_URL` bare til operatørens innlesingsprosess, ved å bruke
den separate, begrensede innloggingen som arver rettigheter `mcp_ingest` fra lab 04. Den kan lese
produktbeskrivelser og opprette eller oppdatere embeddings med butikkomfattede policyer, men kan ikke
endre salgs- eller kundedata. Dette er separat fra kjøretidsinnloggingen. Innlesingen
mottar ikke vilkårlig tekst fra en MCP-kaller og eksponeres ikke som et verktøy.

Kjør `solution`slik:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Oppgi også `DATABASE_URL` og `ALLOWED_STORES` som beskrevet i
[løsningsoppsettet](../solution/README.md#run-against-real-dependencies), og
leverandørinnstillingene fra lab 03. Innlesingsprogrammet viser ingen melding om at det er fullført:
normal avslutning betyr at det er ferdig; ved feil skrives en feilmelding ut. Fjern
innlesings-DSN-en fra terminalen etterpå med `Remove-Item Env:INGEST_DATABASE_URL`.

Innlesingen avgrenser hver transaksjon etter butikk, kaller den faktiske leverandøren utenfor
transaksjonen og binder deretter den returnerte vektoren som en SQL-verdi. Den
holder ikke en databasetransaksjon åpen mens den venter på en ekstern embedding-forespørsel.
Hvis du kjører dette på nytt, oppdateres eksisterende `(store_id, product_id)` embeddings.

Det lille laboratorieeksemplet bruker én konfigurert distribusjon og ingen embedding-buffer. Ved
migrering av modell bygger du opp vektorkorpuset på nytt i en versjonert tabell,/indeks og
bytter spørringer atomisk; ikke bland gamle og/nye vektorer. En buffer-nøkkel i produksjon
må inkludere leietaker,/dataklassifisering, modellversjon, dimensjoner og
normalisert tekst, med begrenset størrelse, utløpstid og ugyldiggjøring.

## Sammenlign semantisk søk og hybridsøk

Kall `search_products` via en kompatibel vert, for eksempel det valgfrie
[VS Code-oppsettet](../09-VS-Code/README.md), med:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Dette er argumentobjektet til verktøyet. Verktøyet kontrollerer autorisasjonen **før**
det kaller leverandøren, slik at avviste butikker verken bruker leverandørressurser eller
foretar databaselesinger. Den medfølgende `client.py` demonstrerer `sales_summary` bare dette;
den utfører ikke dette søket. Hvis du ikke har en kompatibel vert, bruker du de frakoblede
leverandør- og protokolltestene i stedet; de tester ikke direkte søk.

Semantisk modus rangerer etter `1 - cosine_distance`. Hybridmodus kombinerer denne poengsummen
med PostgreSQLs fulltekstrangering ved hjelp av eksplisitte eksempelvekter på 0,7 og 0,3.
Disse poengsummene er ikke kalibrerte sannsynligheter for relevans, og vektene er ikke
et optimalt valg basert på dokumentasjon. En deterministisk uavgjortregel basert på produkt-ID stabiliserer
rangeringen for like poengsummer.

Den faste hybridspørringen prioriterer tydelighet og nøyaktig evaluering på et lite datasett.
Den hevder ikke å gi effektiv kandidatgjenfinning med HNSW. For større datamengder bør du sammenligne
kandidatmengder filtrert etter leietaker, sammenslåing med reciprok rangering og nøyaktige referanseverdier
før du endrer søkeatferden. Sammenslåing med reciprok rangering kombinerer rangeringer
ved å bruke hvert elements plassering i listene; gjenfinningsgrad måler hvor mange relevante
elementer et søk finner. Evaluer gjenfinningsgraden etter RLS-filtrering.

## Anbefal relaterte produkter

`recommend_products(store_id, product_id, limit)` leser vektoren til startproduktet
i samme butikkomfang, søker etter lignende produkter og utelater startproduktet.
En produkt-ID fra en annen butikk omgår verken RLS eller appens butikksjekk.
Manglende embeddings gir eksplisitte feil.

Søkeresultatet inneholder kildeprodukt-ID-er, navn, beskrivelser og likhet. En vert
kan bruke disse opplysningene som kontekst for generering med utvidet gjenfinning, med kildehenvisninger
og skille mellom instruksjoner og/data. Dette eksemplet finner ikke på en distribusjon av en chatmodell eller sender søkeresultater i det stille til en annen leverandør.
en andre leverandører.

## Prøv selv

Forbered et lite relevanssett: søketekst, autorisert butikk, forventede produkter
og bevisst irrelevante elementer. Sammenlign semantisk gjenfinningsgrad og hybrid gjenfinningsgrad ved en
fast grense, og mål forsinkelse og leverandørkostnad. Ta med tomme resultater og en butikk uten
vektorer. Ikke oppgi målinger basert på simulerte leverandørsvar.

Kjør testene av leverandøradapteren fra `solution` først:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testene skal fullføres uten feil; de bruker en injisert leverandør.
Etter aktiv innlesing kontrollerer du antall vektorer/og dimensjoner per butikk, og kjører søk
med kjøretidsrollen. Noter den faktiske modellen,/distribusjons-/versjonen og datoene sammen med
målingene dine.

Kontroller forståelsen: Hvis embeddings fra leverandøren ikke kan genereres, returnerer søket en
feil i stedet for oppdiktede resultater. En aktiv relevanssammenligning krever
ekte vektorer generert med kompatible modell- og dimensjonsinnstillinger.

## Dette har du lært

Nyttig gjenfinning krever kompatible vektorer, isolering mellom leietakere og målt
relevans. [Forrige: verktøyutvikling](../06-Tools/README.md) |
[Neste: testing og feilsøking](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->