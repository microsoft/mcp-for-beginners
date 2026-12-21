# Postavljanje okruženja

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i opcionalni Inspector **2.18.0**.
Upute za [postavljanje rješenja](../solution/README.md) mjerodavan su priručnik za pokretanje.
Za laboratorij odvojite 45–90 minuta, ne računajući preuzimanja i postavljanje resursa u oblaku.
Najprije pročitajte [sigurnosne upute](../02-Security/README.md) i pripremite Python, Git i
uređivač. Baza podataka i Azure nisu obavezni za vježbu izvan mreže.

## Ciljevi učenja

- Instalirati i konfigurirati razvojne alate.
- Postaviti Azure resurse potrebne za neobavezne vježbe s pružateljima usluga.
- Postaviti PostgreSQL i neobavezne spremnike.
- Provjeriti povezivost prije upotrebe MCP-a.
- Rješavati probleme s konfiguracijom i ovisnostima.
- Razumjeti strukturu datoteka i tijek razvoja.

## Započnite izvan mreže

Instalirajte podržano izdanje CPythona iz
[Pythonovih preuzimanja](https://www.python.org/downloads/release/python-31317/).
Koristite Git i uređivač. U korijenu repozitorija u PowerShellu pokrenite:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Provjerite da interpreter prijavljuje `3.13.17`. Paket testova izvan mreže koristi isključivo testne
vanjske ovisnosti uz stvarni MCP SDK. Nisu potrebne vjerodajnice za bazu podataka/ni
vjerodajnice za oblak. Ako nemate varijablu
`TEST_DATABASE_URL`; to ne znači da je RLS test prošao.

Na sustavima macOS i/Linux upotrijebite iste naredbe, ali zamijenite `.venv/bin/python` s
putanju do izvršne datoteke sustava Windows i upotrijebite sintaksu direktorija/za svoje okruženje ljuske.
Nemojte isključivati provjeru certifikata da biste riješili problem s preuzimanjem paketa.

## Konfigurirajte stvarnu bazu podataka

Upotrijebite **namjensku, privremenu** bazu podataka PostgreSQL s instaliranim pgvectorom.
Dostupnost verzija PostgreSQL-a i pgvectora ovisi o pružatelju usluge i
načinu instalacije. Upotrijebite
[vježbu s bazom podataka](../04-Database/README.md) za izradu sheme, unos početnih podataka i
stvaranje ograničene prijave. Sigurnost transportnog sloja (TLS) štiti mrežni
promet između aplikacije i usluge baze podataka.

Kopirajte `.env.example` u `.env` kao referencu za vlastitu konfiguraciju. Python
ne učitava automatski ovu datoteku. Vrijednosti navedite putem ljuske ili
mehanizma za tajne vašeg/domaćina. `.env` Git je zanemaruje i isključuje se iz konteksta izgradnje spremnika.
Varijabla okruženja imenovana je vrijednost koju dobiva proces; naziv izvora podataka
(DSN) (je niz za povezivanje koji identificira) bazu podataka i prijavu.
bazu podataka i prijavu.

Postavite `DATABASE_URL` na DSN ograničene prijave za izvođenje, a zatim postavite
`ALLOWED_STORES=seattle` u pouzdanoj konfiguraciji procesa. Nemojte unositi lozinke
u povijest naredbi ni u datoteku koja se prati. U VS Codeu upotrijebite konfiguraciju
u [vježbi 09](../09-VS-Code/README.md).

## Dodajte Microsoft Foundry samo kada je potrebno

Alati za zdravlje prodajne/sheme/ne zahtijevaju implementaciju modela za ugrađivanje. Pretraživanje i
unos podataka zahtijevaju je. Postupite prema odobrenom procesu dodjele resursa svoje organizacije:

1. Odaberite željenu pretplatu na Azure, regiju, grupu resursa i proračun.
1. Dodijelite resurs Azure OpenAI u Microsoft Foundryju i implementirajte
   model za ugrađivanje koji podržava traženu dimenziju uzorka od 1536.
1. Dodijelite identitetu za unos podataka/najmanje potrebne ovlasti, primjerice
   `Cognitive Services OpenAI User`, ograničene na taj resurs.
1. Postavite `AZURE_OPENAI_ENDPOINT` na krajnju točku resursa, a
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` na **naziv svoje implementacije**.
1. Prijavite se lokalno odobrenim identitetom Azure CLI-ja ili upotrijebite upravljani
   identitet u odobrenom okruženju Azure.

Krajnja točka resursa nije URL projekta Foundry. Nemojte nagađati naziv
implementacije modela, dostupnost, ograničenja tokena ni trošak na temelju primjera.
Slijedite [aktualni vodič za ugrađivanja](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Dodjela resursa u oblaku i pozivi koji se naplaćuju neobavezne su vježbe, a ne dio
zadane testne naredbe.

## Neobavezni tijek rada sa spremnicima

Upotrijebite [priloženi Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) kao lokalnu vježbu pakiranja stdio aplikacije. Pročitajte
ograničenja implementacije [prije pokretanja. Instalacija Dockera, omogućivanje virtualizacije ili implementacija](../10-Deployment/README.md)
infrastrukture u oblaku nisu potrebni za rad izvan mreže.
infrastrukture u oblaku nisu potrebni za rad izvan mreže.

## Rješavajte probleme sloj po sloj

| Simptom | Provjera |
| --- | --- |
| Pogreška pri uvozu SDK-a | Provjerite odabrani interpreter i `mcp==2.3.0` u tom okruženju. |
| Nedostaje varijabla okruženja | Navedite pouzdane vrijednosti za `DATABASE_URL` i `ALLOWED_STORES`; nemojte dodavati previše dopuštajuće zadane vrijednosti. |
| Pristup bazi podataka nije uspio | Zasebno provjerite lozinku, TLS, mrežnu rutu, članstvo u ulozi, shemu i instalaciju pgvectora. |
| Prazno izvješće | Provjerite sintetičke početne podatke, datume i ovlaštenu trgovinu. Nemojte isključivati RLS. |
| Pogreška 401 davatelja usluge/403 | Provjerite zasebnu publiku tokena davatelja usluge i ulogu identiteta ograničenu na resurs. |
| Pogreška 404 davatelja usluge | Provjerite krajnju točku resursa i stvarni naziv implementacije. |
| Pogreška dimenzije vektora | Uskladite shemu, unos podataka, vektore upita i konfiguraciju implementacije. Nakon promjene modela ponovno unesite podatke. |
| Domaćin koristi stari protokol | Ažurirajte domaćin ili upotrijebite službeni klijent; nemojte vraćati ovaj uzorak na rukovanje povezivanjem. |

## Vježba

Pokrenite tijek rada izvan mreže u novom virtualnom okruženju. Zabilježite interpreter,
verziju SDK-a, ishod naredbe i izričito preskočene testove. Zatim odlučite hoćete li
dodijeliti vanjske usluge; te rezultate držite odvojeno od dokaza dobivenih izvan mreže.

Provjerite rezultat: pytest bi trebao završiti bez neuspjeha. Bez
`TEST_DATABASE_URL`, test baze podataka uživo preskače se; to preskakanje nije dokaz
da PostgreSQL izolacija funkcionira.

## Što ste naučili

Korisno postavljanje počinje ponovljivom lokalnom provjerom, a ne implementacijom u oblaku.
[Prethodno: sigurnost](../02-Security/README.md) |
[Sljedeće: dizajn baze podataka](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->