# Nadzor i opažljivost

Ova lekcija usmjerena je na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Započnite s telemetrijom koju već emitiraju
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Odvojite 45–90 minuta, ne računajući postavljanje i pripremu. Dovršite
[testiranje](../08-Testing/README.md); neobavezna vježba u oblaku također zahtijeva
odobreni Azure Monitor resurs i zasebno konfiguriran izvoznik.

## Ciljevi učenja

- Planirajte integraciju s Application Insights.
- Osmislite strukturirane zapisnike koji vode računa o privatnosti.
- Prikupljajte smislene metrike performansi.
- Konfigurirajte upozorenja na koja se može djelovati.
- Izradite operativne nadzorne ploče.
- Uspostavite operativne priručnike za rješavanje incidenata.

## Promatrajte implementirani lokalni put

Omot koji obavija operaciju alata mjeri proteklo vrijeme pomoću monotonskog sata i
zapisuje stabilan naziv alata i trajanje u stderr. Očekivane pogreške zapisuju vrstu
; adapteri davatelja baze/podataka redigiraju privatne pojedinosti odgovora iz
pogreške namijenjene alatu. Proces nikada ne ispisuje dijagnostiku u MCP stdout
kanal.

`tool_finished` znači da je operacija završila, **a ne** da je uspjela. Povežite
s `tool_failed` i rezultatom alata; nemojte upotrebljavati broj dovršenih događaja
kao metriku uspjeha. Produkcijski izvoznik trebao bi bilježiti izričitu, ograničenu
oznaku ishoda i korelaciju zahtjeva u jednom događaju/rasponu.

Alat za izvješća također zapisuje sanitizirani broj redaka (`sales_summary row_count=N`)
u stderr putem istog zapisivača za operatore. Ne šalje obavijesti o zapisnicima protokola
jer je mogućnost zapisivanja MCP-a zastarjela u 2026-07-28.
Zahtjev koji navodi `io.modelcontextprotocol/logLevel` ključ metapodataka
i dalje ne prima nikakve takve obavijesti, a ništa ne mijenja zapisivanje za operatore niti uspostavlja
trajno stanje zapisivanja.

Pokrenite test žičnog protokola da biste uočili to ponašanje. Bilježi stderr poslužitelja
i provjerava da stdout sadrži samo JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Ovo su operativni signali, a ne trajno spremište događaja razine revizije ni
neovisan dokaz autorizacije. Nikad ne uključujte SQL vrijednosti, sirove upite,
vektore, tokene, DSN-ove, podatke korisnika ni osjetljive rezultate alata u telemetriju.

## Dodajte Application Insights kao izričitu vježbu

Jedan **izvoznik** šalje telemetriju iz aplikacije usluzi za opažljivost.
Application Insights usluga je Azurea koja se upotrebljava za ovu neobaveznu vježbu.
Jedan **histogram** grupira mjerenja u raspone, što pomaže prikazati njihovu distribuciju.

Za odobreno Azure okruženje slijedite aktualne
[smjernice za Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Odaberite i fiksirajte kompatibilnu distribuciju Azure Monitora u zasebnoj pregledanoj
promjeni ovisnosti, a zatim je konfigurirajte jednom pri pokretanju procesa. Ova lokalna aplikacija
ne instalira izvoznik u oblaku niti se pretvara da je poslala telemetriju.

1. Prepoznajte odobreni resurs Application Insights i pravila/pristupa i zadržavanja
   podataka. Konfiguraciju izvoznika proslijedite putem zaštićenih postavki procesa.
1. Instrumentirajte ulaz/i izlaz alata, dohvat iz skupa veza, izvršavanje SQL-a i pozive davatelja usluge
   s nadređenim/i podređenim rasponima. Nemojte bilježiti SQL naredbe ni tijela zahtjeva
   koja sadrže osjetljive vrijednosti.
1. Mapirajte lokalne događaje ishoda/i trajanja na brojače i histograme s ograničenim
   alata/i statusa. Izostavite identifikatore/trgovina i korisnika/te proizvoda iz oznaka metrika.
1. Provjerite propagaciju konteksta kod istodobnih zahtjeva i otkazivanja; nikakav korisnički
   ni kontekst klijenta ne smije ostati vezan uz ponovno upotrijebljenu vezu ili/zadatak.
1. Generirajte sintetički uspjeh, odbijenu trgovinu, istek vremena i neuspjeh davatelja usluge.
   Potvrdite primitak, redigiranje, uzorkovanje te/pražnjenje i ponašanje pri gašenju.

Ova vježba zahtijeva instalaciju i konfiguraciju izvoznika te potvrdu
da Application Insights prima događaje. Slijedite aktualne API-je
SDK-a/instaliranog izvoznika, umjesto da kopirate spekulativnu instrumentaciju.

## Odaberite metrike koje odgovaraju na operativna pitanja

| Pitanje | Signal | Provjera prije aktiviranja upozorenja |
| --- | --- | --- |
| Dobivaju li korisnici izvješća? | Pozivi po alatu/ishod i omjer pogrešaka | Minimalan broj zahtjeva i nedostajuća telemetrija |
| Je li baza podataka zasićena? | Čekanje na vezu iz skupa i trajanje naredbe | Broj replika, maksimum skupa i ograničenje DB veza |
| Usporava li se pretraživanje? | Latencija davatelja usluge/odgovori 429 i trajanje upita | Kvota, veličina korpusa vektora i plan indeksa |
| Ispituje li se neka granica? | Događaji odbijanja trgovine/tokena/podrijetla | Korelacija i lažno pozitivni rezultati bez otkrivanja tajni |
| Je li izdanje uzrokovalo regresiju? | Latencija/usporedba pogrešaka po reviziji | Slična mješavina zahtjeva, vremenski prozor i veličina uzorka |

Nadzorna ploča trebala bi prikazivati volumen zahtjeva, pogreške, percentile latencije, čekanje
na bazu podataka, ograničavanje davatelja usluge i reviziju implementacije. Razlikujte nultu aktivnost
od nedostajuće telemetrije. Koristite izmjerene osnovne vrijednosti i ciljeve razine usluge,
a ne izmišljene postotne/pragove latencije preuzete iz primjera.

## Izradite operativni priručnik

Za svako upozorenje zabilježite zahvaćenu uslugu, ozbiljnost, odgovornu osobu, upit za trijažu,
sigurnu mjeru ublažavanja, put eskalacije i provjeru oporavka.

Kod povišenih pogrešaka alata usporedite ishode alata s pogreškama skupa veza i/davatelja usluge.
Kod sporih odgovora razdvojite dohvat iz skupa veza, vrijeme baze podataka, vrijeme ugrađivanja
i vrijeme pristupnika/glavnog računala. U slučaju problema s izolacijom ograničite pristup putem
odobrenog procesa i sačuvajte sanitizirane dokaze; nikad nemojte onemogućiti RLS radi vraćanja
dostupnosti.

Neuspjeh izvoznika ne smije se neprimjetno prikazivati kao zdrava neaktivnost. Nadzirite
izvoz/i neuspjehe pražnjenja neovisno te definirajte ograničeno pravilo/odbacivanja iz međuspremnika.
Vjerodajnice za reviziju i nadzor moraju imati najmanje potrebne ovlasti i ograničeno zadržavanje podataka.

## Vježba

Zabilježite lokalno uspješno izvješće, odbijenu trgovinu i neuspjeh ovisnosti
bez bilježenja privatnih argumenata. Izradite nacrt nadzorne ploče i pravila upozorenja na temelju
tih polja događaja. Za vježbu u oblaku promatrajte iste sintetičke slučajeve
u predviđenom resursu.

Provjerite razumijevanje: `tool_finished` uključuje i uspješne i neuspješne
operacije. Sama po sebi ne može služiti kao brojač uspjeha.

## Što ste naučili

Telemetrija je korisna kada čuva granice zahtjeva, privatnost i značenje
ishoda. [Prethodno: implementacija](../10-Deployment/README.md) |
[Sljedeće: najbolje prakse](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->