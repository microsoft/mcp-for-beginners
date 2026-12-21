# Razvoj alata

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Svi alati nalaze se u [kanonskom poslužitelju](../../../../11-MCPServerHandsOnLabs/solution/server.py); nemojte sastavljati
drugu aplikaciju od djelomičnih isječaka.
Odvojite 45–90 minuta, ne računajući pripremu. Dovršite
[implementaciju poslužitelja](../05-MCP-Server/README.md) i instalirajte
[zahtjeve za testiranje](../solution/README.md#run-without-external-services).

## Ciljevi učenja

- Osmislite alate s parametrima koji se provjeravaju.
- Implementirajte pristup bazi podataka otporan na SQL injection.
- Omogućite korisnu introspekciju sheme.
- Izradite prilagođenu analitiku prodaje.
- Jasno prikazujte pogreške i degradirajte uslugu bez izmišljanja podataka.
- Ograničite rad alata i mjerite performanse.

## Odaberite usko definiran ugovor

| Alat | Obavezni poslovni argumenti | Rezultat |
| --- | --- | --- |
| `health` | `store_id` | Spremnost baze podataka |
| `schema` | `store_id` | Vidljiva maloprodajna tablica/metapodaci stupaca |
| `sales_summary` | `start`, `end`; `store_id` zadani ili odabrani putem MRTR-a | Agregati prihoda 50 najprodavanijih proizvoda |
| `search_products` | `store_id`, `query`; neobavezni, ograničeni `limit`, `mode` | Semantička ili hibridna podudaranja proizvoda |
| `recommend_products` | `store_id`, pozitivna `product_id`; neobavezni, ograničeni `limit` | Slični ovlašteni proizvodi, isključujući početni |

Datumi opisuju poluotvoreni interval `[start, end)` od najviše 366 dana. Tekst
ima 1–1000 znakova; ograničenja rezultata su od 1 do 50. Identifikatori trgovina imaju
ograničen oblik, ali **popis dopuštenih identifikatora za principal**, a ne taj oblik, dodjeljuje pristup.

Napomene alata samo za čitanje pomažu hostovima u donošenju odluka. Ne provode
dopuštenja. To čine autorizacija, transakcije samo za čitanje, dodjele SELECT-a, RLS
i parametrizacija.

## Zamijenite proizvoljni SQL imenovanim upitima

Aplikacija podržava otkrivanje sheme i analizu prihoda putem izričitih
operacija. Model ne može slati SQL, odabrati ulogu
veze, izravno postaviti kontekst RLS-a ni navesti proizvoljne identifikatore.

Pregledajte `SALES_SQL` i `SEARCH_SQL` u [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID-ovi trgovina, datumi, vektori, tekst i ograničenja prosljeđuju se kao vrijednosti. Blokirani popis ključnih riječi
ili provjera niza »samo SELECT« nije SQL parser ni sigurnosna granica.

Da biste dodali novo izvješće, navedite njegove poslovne parametre, napišite fiksni upit,
ograničite spojeve prema najmoprimcu i testirajte autorizaciju i vezanje SQL parametara prije registracije
alata. Ako se identifikatori moraju mijenjati, mapirajte mali izričiti enum na fiksne SQL
fragmente; rezervirana mjesta služe za vezanje vrijednosti, a ne sintakse SQL-a.

## Slijedite tijek MRTR-a

Pozovite `sales_summary` s datumima, ali bez trgovine:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Ovo je objekt parametara poziva alata, a ne potpuni sirovi omot JSON-RPC-a.
SDK dodaje metapodatke trenutačnog zahtjeva.

Poslužitelj vraća `input_required` s `inputRequests.store` unosom čiji je
način `elicitation/create` a čiji je `params.requestedSchema` objekt
sheme. Kompatibilni klijent prikuplja odabir, a zatim ponovno poziva isti alat
i argumente s `inputResponses`. Neprozirne vrijednosti odjekujte `requestState` neizmijenjenima ako ih je
vratio SDK.

Rukovatelj koristi `ctx.input_responses` i `types.ElicitResult` u Pythonu,
a ne nagađa atribute u stilu camelCase na žici. Provjerava prihvaćanje/odbijanje/otkazivanje,
provjerava odabranu vrijednost i ponovno provodi autorizaciju prije upita. Ne obavlja se nikakav rad s bazom podataka
tijekom pitanja ni pri otkazivanju.

Za trenutačni tijek nije potreban aplikacijski identifikator nastavka: datumi ostaju
izričiti, a odgovor s trgovinom nije mogućnost pristupa. Nemojte vjerovati ponovljenim ni
nezahtijevanim odgovorima za unos kao autorizaciji. Ako kasnija vježba uvede rad koji zahtijeva
odobrenje, povežite stanje/odobrenja s autentificiranim pozivateljem i
točnom radnjom; ovaj primjer odabira trgovine nije odobrenje za nuspojave.

## Vraćajte činjenice i korisne pogreške

Izvješće koristi `CallToolResult` sa sadržajem čitljivim ljudima i
`structured_content`. Ostali alati vraćaju rječnike koje SDK omata u
trenutačne rezultate. Odbijena trgovina, nevažeći raspon, nedostajuće ugrađivanje ili pogreška ovisnosti
predstavljaju pogrešku, a ne uspješan prazan povratni rezultat.

Pretraživanje ne vraća neprimjetno rezultate po ključnim riječima ako usluga ugrađivanja zakaže.
Učinite pogrešku vidljivom kako bi je host mogao objasniti, ponoviti pokušaj prema izričitoj
ograničenoj politici ili odabrati drugi alat. Nemojte modelu otkrivati odgovore pružatelja ni
pojedinosti o vezi s bazom podataka.

## Vježba

U direktoriju `solution`pokrenite testove MRTR-a i provjere valjanosti:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Usporedite pozive s nedostajućom trgovinom, otkazanom trgovinom i neovlaštenom trgovinom u
[izvornom kodu testova](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Provjerite
da odabir Redmonda uz principalu koji ima dopušten pristup samo Seattleu ne pristupa ni
repozitoriju ni pružatelju.

Osmislite ograničeno izvješće o zalihama koristeći postojeći stupac zaliha proizvoda.
Navedite ugovor o autorizaciji i izlazu prije nego što ga dodate. Mjerite
upit na stvarnim podacima, umjesto da vremena iz malih izvanmrežnih testova smatrate rezultatima
testiranja opterećenja.

Provjerite razumijevanje: zahtjev za odabir trgovine putem MRTR-a daje ulazne podatke,
a ne dopuštenje. Poslužitelj mora autorizirati odabranu trgovinu prije pristupa
repozitoriju ili pružatelju.

## Što ste naučili

Dobri alati izlažu poslovne operacije, a ne sirove ovlasti.
[Prethodno: implementacija poslužitelja](../05-MCP-Server/README.md) |
[Sljedeće: semantičko pretraživanje](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->