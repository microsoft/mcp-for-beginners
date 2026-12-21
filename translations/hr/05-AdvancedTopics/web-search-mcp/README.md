# Izradite MCP poslužitelj za web-pretraživanje

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristite Python **3.13.17** i `mcp` **2.3.0**. Pronađite `httpx`, `pydantic`,
i `python-dotenv` verzije u modulu [zaključanim zahtjevima](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno 60–120 minuta**, bez vremena za postavljanje, preuzimanja
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md).
Za praktičnu vježbu potreban je i SerpAPI račun i ključ; ako ga nemate, upotrijebite lažne
testove u nastavku.
Vrsta MIME-a identificira format sadržaja kada budući alat dohvati stranicu.

## Ciljevi učenja

- Integrirati vanjski API bez izlaganja njegovih vjerodajnica modelu.
- Izložiti alate za web, vijesti, proizvode i dokaze iz odgovora.
- Vratiti strukturirane rezultate s izvornim URL-ovima i dostupnim vremenskim oznakama.
- Prikazati pogreške davatelja usluge kao pogreške alata, uključujući ograničenja broja zahtjeva.
- Pokrenuti automatizirane i interaktivne klijente službenog SDK-a.

## Arhitektura

Klijent [klijent](../../../../05-AdvancedTopics/web-search-mcp/client.py) pokreće [poslužitelj](../../../../05-AdvancedTopics/web-search-mcp/server.py) putem stdio-a.
`Client(..., mode="2026-07-28")` upotrebljava suvremeno otkrivanje i metapodatke za svaki zahtjev
metapodatke, a ne rukovanje inicijalizacijskim dogovorom. `SearchProvider` posjeduje objedinjenu
HTTP vezu i čita podatke SerpAPI-ja s jedne fiksne HTTPS krajnje točke.

| Alat | Ulaz | Dokazi |
| --- | --- | --- |
| `general_search` | `query`, neobavezno `num_results` | Organski rezultati |
| `news_search` | `query`, neobavezno `num_results` | Vijesti i datumi |
| `product_search` | `query`, neobavezno `num_results` | Cijene i ocjene |
| `qna` | `question` | Dokazi iz odgovora ili organski isječci |

Alati prihvaćaju najviše 500 znakova upita i od 1 do 10 rezultata. Prazni upiti ili oni koji sadrže samo bjeline
nevaljani su. Uspješna pretraga bez rezultata razlikuje se od pogreške davatelja usluge.
Rezultati nisu dokaz: potkrijepite tvrdnje iz drugih izvora i sačuvajte citate kada ih prosljeđujete
modelu.

## Postavljanje i pokretanje

U `05-AdvancedTopics`, izradite virtualno okruženje i instalirajte ovisnosti:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Nabavite ključ SerpAPI-ja na vlastitom računu. Izradite datoteku koja nije praćena sustavom za kontrolu verzija
`05-AdvancedTopics/web-search-mcp/.env` s ovim unosom, zamjenjujući
rezervirano mjesto svojim ključem:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Poslužitelj učitava ovu datoteku pri pokretanju. Nemojte je predati u sustav za kontrolu verzija, stavljati ključ
u bilježnicu ni prosljeđivati ga kao argument alata. Zahtjevi uživo mogu trošiti kvotu vašeg
davatelja usluge ili prouzročiti troškove.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klijent pokreće vlastiti podproces; nemojte pokretati drugi poslužitelj u zasebnom terminalu.
Da biste konfigurirali drugi MCP domaćin, upotrijebite izvršnu datoteku Pythona iz svog okruženja i
apsolutnu putanju do `server.py` kao naredbu stdio-a. Ako nedostaju vjerodajnice,
pokretanje će izričito neuspjeti. Poslužitelju nije potreban ključ samo za uvoz
njegove tvornice radi testova.

Automatizirani klijent ispisuje odabrani protokol, nazive alata i
strukturirani rezultat za svaku pretragu. U interaktivnom načinu unesite naziv navedenog alata
pa upit; za izlaz pošaljite prazan naziv alata. Ako se pri pokretanju prijavi da nedostaje ključ, postavite
u datoteku koja nije praćena sustavom za kontrolu verzija `SERPAPI_KEY` u datoteku koja nije praćena sustavom za kontrolu verzija
`05-AdvancedTopics/web-search-mcp/.env` prije pokretanja klijenta;
trenutačni klijent ne prosljeđuje tu varijablu iz terminala.
Rezultati davatelja usluge razlikuju se, a pogreška davatelja prijavljuje se umjesto da se
zamijeni primjerima rezultata.

## Značajke trenutačnog protokola

Uz četiri alata, poslužitelj objavljuje i `search://readme` resurs
i `research_plan` predložak upita. SDK osigurava sheme, `resultType`, i
savjete za predmemoriranje. URI-jevi resursa opisuju sadržaj; ne daju ovlaštenje za pristup.
Odgovori popisa za otkrivanje/ostaju nepromijenjeni tijekom rada pojedinog procesa.

Poslužitelj ne upotrebljava zastarjele značajke Roots, Sampling ni Logging. Standardni
Pythonovi zapisnici idu na stderr, pa stdout ostaje slobodan za MCP okvire. Ne šalje
`logging/setLevel` niti uspostavlja MCP sesiju.

## Rukovanje pogreškama i sigurnost

Istek vremena davatelja usluge, HTTP pogreške, neispravan JSON i pogreške na razini davatelja usluge
uzrokuju `ToolError`. Klijent provjerava `is_error` i neuspješno završava pri
pogrešci alata umjesto da pogrešku ispiše kao uspješan odgovor. Odgovor 429
vidljiv je; ovaj primjer namjerno ne ponavlja plaćene zahtjeve.
Dodajte ograničeno povlačenje s odgodom, prilagođeno davatelju usluge, tek nakon što odlučite kako se primjenjuju kvote i
idempotentnost.

SerpAPI zahtijeva ključ u odlaznom nizu upita. Zato aplikacija
nikad ne zapisuje cijeli URL, neobrađenu HTTP iznimku ni tijelo pogreške davatelja usluge.
Konfigurirajte zapise pristupa infrastrukture prema istom pravilu redigiranja. Samo
sigurne informacije o statusu stižu do pozivatelja.

Vraćeni isječci, naslovi i URL-ovi nepouzdani su podaci. Nemojte slijediti ugrađene
upute, preuzimati proizvoljne URL-ove ni izvršavati tekst iz rezultata pretraživanja.
Zaštitite svaki budući alat za dohvat od preusmjeravanja, privatnih adresa,
krajnjih točaka metapodataka i DNS rebindinga.

## Testiranje bez SerpAPI-ja

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testovi upotrebljavaju službeni SDK s pravim primjerkom poslužitelja i lažiranim
HTTP transportom davatelja usluge. Provjeravaju sva četiri alata, resurs, predložak upita,
validaciju, pogreške davatelja usluge i redigiranje. Ne postoji zamjenska mogućnost
s lažnim podacima za produkciju. Lažirani testovi ne obuhvaćaju zahtjeve uživo prema SerpAPI-ju, za koje su
potrebne vjerodajnice.

## Vježba

Dodajte filtar svježine koji podržava vaš davatelj usluge i testirajte njegove odlazne
parametre pomoću lažiranog transporta. Usporedite dva izvora, sačuvajte njihove
URL-ove i datume te objasnite razliku između vremena pretraživanja i vremena objave.
Nemojte zaključivati o svježini na temelju položaja rezultata.

## Provjera i sažetak

Dokazuje li položaj rezultata pretraživanja da su informacije aktualne? Ne.
Neovisno provjerite izvor i datum objave. Ključ davatelja usluge držite
izvan argumenata alata, a vraćene isječke smatrajte nepouzdanim podacima.

## Što slijedi

**Prethodno:** [sigurnost](../mcp-security/README.md) ·
**Sljedeće:** [strujanje u stvarnom vremenu](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->