# Integracija semantičkog pretraživanja

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Sljedeći [adapteri davatelja i repozitorija](../../../../11-MCPServerHandsOnLabs/solution/retail.py) te
[naredba za unos podataka](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) izvršivi su izvor za ovu fazu.
Odvojite 45–90 minuta, ne računajući postavljanje i dodjelu resursa u oblaku. Dovršite
[razvoj alata](../06-Tools/README.md). Za unos podataka uživo i pretraživanje potrebno je
baza podataka iz laboratorijske vježbe 04 i neobavezna konfiguracija davatelja iz laboratorijske vježbe 03;
testovi adaptera ne zahtijevaju nijednu od tih usluga.

## Ciljevi učenja

- Integrirati Azure OpenAI ugradnje u Microsoft Foundry.
- Koristiti kosinusnu sličnost pgvectora.
- Izraditi pretraživanje proizvoda prirodnim jezikom.
- Kombinirati signale cjelovitog teksta i vektora.
- Mjeriti i optimizirati vektorske upite.
- Generirati preporuke na temelju sličnosti proizvoda.

## Održavati kompatibilnost unosa i dohvaćanja

Ugradnja je numerički prikaz, a ne identifikator dokumenta niti
dopuštenje. Uspoređujte vektore samo ako su dobiveni pomoću kompatibilnih
postavki modela/implementacije i dimenzija. Ovaj primjer traži 1536 dimenzija
i pohranjuje `vector(1536)`. Odaberite implementaciju koja podržava taj zahtjev;
nemojte zaključivati o kompatibilnosti na temelju naziva implementacije koji je odabrao korisnik.

Adapter davatelja u aplikaciji koristi krajnju točku resursa i
`/openai/v1/embeddings`Vrijednost polja `model` stvarni je naziv implementacije.
Zasebno dohvaća pristupni token Entra za davatelja i ne prosljeđuje
MCP token. Pogledajte [službeni vodič za ugradnje](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Nema zamjene nasumičnim vektorima ni izmišljenim rangiranjem. HTTP pogreške prikazuju se kao
vidljive pogreške; neispravni, konačno nebrojivi, nulti vektori ili vektori pogrešne duljine odbacuju se.
Test s umetnutim davateljem provjerava odlazni zahtjev i oblik odgovora,
no provjera stvarne implementacije i identiteta zahtijeva poziv uživo s
odgovarajućim vjerodajnicama.

## Generiranje vektora proizvoda

Dovršite [postavljanje baze podataka](../04-Database/README.md) i
[konfiguraciju davatelja](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Pregledajte opise prije slanja bilo kojem vanjskom davatelju. Uključeni
zapisi su sintetički; stvarni podaci kataloga/i kupaca mogu podlijegati dodatnim
zahtjevima za lokaciju pohrane podataka i povjerljivost.

Navedite `INGEST_DATABASE_URL` samo za proces unosa podataka kojim upravlja operater, koristeći
zasebnu ograničenu prijavu koja nasljeđuje `mcp_ingest` iz laboratorijske vježbe 04. Ona može čitati
opise proizvoda i dodavati ili ažurirati ugradnje u okviru pravila ograničenih na trgovinu, ali ne može
mijenjati podatke o prodaji ili kupcima. To je odvojeno od prijave za izvođenje. Unos podataka
ne prima proizvoljan tekst od pozivatelja MCP-a i nije izložen kao alat.

U `solution`, pokrenite:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Navedite i `DATABASE_URL` te `ALLOWED_STORES` kako je opisano u
[postavljanju rješenja](../solution/README.md#run-against-real-dependencies), kao i
postavke davatelja iz laboratorijske vježbe 03. Program za unos podataka ne prikazuje poruku o uspješnom dovršetku:
normalan završetak znači da je dovršio rad; u slučaju pogreške ispisuje se poruka. Nakon toga uklonite
DSN za unos podataka iz terminala pomoću `Remove-Item Env:INGEST_DATABASE_URL`.

Unos podataka ograničava svaku transakciju na jednu trgovinu, poziva stvarnog davatelja izvan
transakcije, a zatim povezuje vraćeni vektor kao SQL vrijednost. Ne
drži otvorenu transakciju baze podataka dok čeka vanjski zahtjev za ugradnju.
Ponovnim pokretanjem ažuriraju se postojeće `(store_id, product_id)` ugradnje.

Mala laboratorijska vježba koristi jednu konfiguriranu implementaciju i nema predmemoriju ugradnji. Pri
migraciji modela ponovno izgradite korpus vektora u tablici s verzioniranom/indeksnom strukturom i
atomarno prebacite upite; nemojte miješati stare i/nove vektore. Ključ produkcijske predmemorije
mora sadržavati klijenta,/klasifikaciju podataka, verziju modela, dimenzije i
normalizirani tekst, uz ograničenu veličinu, rok isteka i poništavanje.

## Usporedba semantičkog i hibridnog dohvaćanja

Pozovite `search_products` putem kompatibilnog hosta, primjerice neobaveznog
[postavljanja VS Codea](../09-VS-Code/README.md), s ovim argumentima:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Ovo je objekt argumenata alata. Alat provjerava autorizaciju **prije**
pozivanja davatelja, pa se za odbijene trgovine ne troši ni rad davatelja ni
čitanje baze podataka. Dostavljeni `client.py` prikazuje `sales_summary` samo;
ne izvršava ovo pretraživanje. Bez kompatibilnog hosta upotrijebite izvanmrežne
testove davatelja i protokola; oni ne provode pretraživanje uživo.

Semantički način rangira prema `1 - cosine_distance`. Hibridni način kombinira taj rezultat
s rangom PostgreSQL pretraživanja cijelog teksta, koristeći izričite težine primjera 0,7 i 0,3.
Ti rezultati nisu kalibrirane vjerojatnosti relevantnosti, a težine nisu
optimalne na temelju dokaza. Determinističko razrješavanje izjednačenja prema ID-u proizvoda stabilizira
rangiranje kod jednakih rezultata.

Fiksni hibridni upit daje prednost jasnoći i točnom vrednovanju na malom skupu podataka.
Ne tvrdi da omogućuje učinkovito dohvaćanje kandidata HNSW-om. Za veće skupove podataka usporedite
skupove kandidata filtrirane prema klijentu, spajanje recipročnih rangova i točne referentne rezultate
prije promjene ponašanja dohvaćanja. Spajanje recipročnih rangova kombinira rangiranja
prema položaju svake stavke na popisima; odziv mjeri koliko relevantnih
stavki pretraživanje pronalazi. Procijenite odziv nakon filtriranja prema RLS-u.

## Preporuka srodnih proizvoda

`recommend_products(store_id, product_id, limit)` čita vektor početnog proizvoda
u kontekstu iste trgovine, upituje slične proizvode i izuzima početni proizvod.
ID proizvoda iz druge trgovine ne zaobilazi RLS ni provjeru trgovine
u aplikaciji. Nedostajuće ugradnje prijavljuju se kao izričite pogreške.

Pretraživanje vraća izvorne ID-jeve proizvoda, nazive, opise i sličnost. Host
može upotrijebiti te činjenice kao kontekst za generiranje potpomognuto dohvaćanjem, uz citate
i odvajanje uputa od/podataka. Ovaj primjer ne izmišlja implementaciju modela za razgovor niti tiho šalje rezultate pretraživanja drugom davatelju.
—

## Vježba

Pripremite mali skup za procjenu relevantnosti: tekst upita, ovlaštenu trgovinu, očekivane proizvode
i namjerno nerelevantne stavke. Usporedite odziv semantičkog i hibridnog pretraživanja pri
fiksnom ograničenju broja rezultata, latenciju i trošak davatelja. Uključite prazne rezultate i trgovinu bez
vektora. Nemojte prikazivati mjerenja na temelju lažnih odgovora davatelja.

Najprije pokrenite testove adaptera davatelja iz `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testovi bi trebali završiti bez pogrešaka; koriste umetnutog davatelja.
Nakon unosa podataka uživo provjerite broj vektora i/dimenzije po trgovini te pokrenite pretraživanje
koristeći ulogu za izvođenje. Zabilježite stvarnu verziju modela/implementacije/i datume uz
svoja mjerenja.

Provjerite razumijevanje: ako ugradnje davatelja ne uspiju, pretraživanje vraća
pogrešku umjesto izmišljenih rezultata. Za usporedbu relevantnosti uživo potrebni su
stvarni vektori generirani kompatibilnim postavkama modela i dimenzija.

## Što ste naučili

Za korisno dohvaćanje potrebni su kompatibilni vektori, izolacija klijenata i izmjerena
relevantnost. [Prethodno: razvoj alata](../06-Tools/README.md) |
[Sljedeće: testiranje i otklanjanje pogrešaka](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->