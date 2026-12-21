# Testiranje in odpravljanje napak

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Imenik [test](../../../../11-MCPServerHandsOnLabs/solution/tests) je izvršljiva izvorna koda, ne psevdokoda.
Za izvedbo namenite 45–90 minut, brez časa za namestitev. Dokončajte
[razvoj orodij](../06-Tools/README.md) in
[namestitev brez povezave](../solution/README.md#run-without-external-services).
Preverjanja delujoče zbirke podatkov in ponudnika zahtevajo izbirne storitve iz vaj 04
in 07; pot brez povezave lahko kljub temu dokončate brez njih.

## Cilji učenja

- Implementirajte zbirki enotskih in integracijskih testov.
- Izberite ustrezne meje testiranja orodij/podatkovnih zbirk
- Odpravljajte napake protokola, aplikacije, zbirke podatkov in ponudnika.
- Preverite zmogljivost pri realistični obremenitvi.
- Spremljajte rezultate z uporabnimi telemetričnimi podatki.
- Avtomatizirajte deterministična preverjanja v CI.

## Zaženite zbirko testov brez povezave

V `solution`, po namestitvi `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testna datoteka | Dokazi | Ne dokazuje |
| --- | --- | --- |
| `test_protocol.py` | Resnični uradni odjemalec/usmerjanja strežnika, vseh orodij, determinističnega vrstnega reda seznama, MRTR, preverjanja veljavnosti, zavrnjenih shramb, napak odvisnosti | Izvajanje pravil podatkovne zbirke |
| `test_stdio.py` | Resnični prenos prek podrejenega procesa JSON-RPC, odkrivanje, `resultType`, napake različice, napake manjkajočega vira, MRTR, beleženja v stderr brez obvestil o beleženju protokola | Avtorizacije HTTP ali združljivosti gostiteljev |
| `test_database.py` | Lokalnih nastavitev transakcije, vezave parametrov, razveljavitve/pogodbe izdaje | Uveljavljanja RLS s strani PostgreSQL |
| `test_embeddings.py` | Resničnega odjemalca HTTP z vbrizganim transportom, uvajanja/telesa/pogodbe glede občinstva, napak ponudnika | Zahtevo v živo v Foundryju |
| `test_documents.py` | Trenutnih ciljnih trditev, Pythona/Sintakse SQL, oblik JSON, izsekov izvorne kode, lokalnih povezav | Oblak/vedenja konfiguracije med izvajanjem |
| `test_live_database.py` | Resničnega RLS z omejeno vlogo in ponovne uporabe sklada povezav, kadar sta konfigurirana | Visoke razpoložljivosti v oblaku ali produkcijskega obsega |

Testni nadomestki implementirajo zunanje vmesnike repozitorija/ponudnika. Aplikacija
ne vsebuje načina ponaredkov ali zastavice za obhod. Žični preizkusnik zažene testni
korenski sestav z isto registracijo orodij in pravim SDK-jem.

## Preglejte vedenje pri več izmenjavah

Ročni test MRTR pregleda vmesni rezultat `InputRequiredResult`, potrdi
metodo/obliko sheme in ponovi z `ElicitResult`. Preizkusi tudi odgovor
nepooblaščene shrambe in izid zavrnitve/preklica. Test JSON-RPC
opazuje isti potek prek prave cevi stdio.

Testni odjemalec uporablja trenutni način in izrecno pošlje `server/discover`,
preveri in sprejme odgovor ter preveri izbrano različico protokola.
Regresijski test zažene vstopno točko vzorčnega odjemalca prek dejanskega usmerjanja SDK-ja
in zahteva zahtevo za odkrivanje kljub sintetičnemu predpomnilniku odkrivanja v fiksnem načinu.
Ne inicializira podedovane seje in ne sklepa o podpori protokolu zgolj na podlagi
različice paketa.
`input_required` je vmesni rezultat, ne uspešno dokončano poročilo.

## Ločeno preverite dejanski PostgreSQL

Zagotovite in napolnite namensko zbirko podatkov, kot je opisano v
[vaji 04](../04-Database/README.md). Nastavite `TEST_DATABASE_URL` na omejeno
prijavo za izvajalni čas, nato zaženite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test nikoli ne ustvari ali izbriše zbirke podatkov. Superuporabniških ali
`BYPASSRLS` poverilnic ne šteje za veljavne dokaze. Uporablja sklad z eno povezavo za
preizkus ponovne uporabe konteksta, preveri znane seattlske/in redmondske vsote, preveri zavrnitev brez konteksta
ter povzroči razveljavitev in poskusi prepovedan zapis.

Brez tega DSN pytest preskoči preverjanje v živo. Preostala zbirka testov ne
dokazuje, da je PostgreSQL uveljavil RLS. Uporabite namensko, vnaprej napolnjeno zbirko podatkov, ne
produkcijskih poverilnic.

## Odpravljajte napake po mejah

Začnite z `test_protocol.py` za poslovno vedenje, nato uporabite `test_stdio.py` za
serializacijo/in uokvirjanje. Pri napakah v živo pred zagonom gostitelja MCP preverite povezljivost z zbirko podatkov z uporabo
omejene prijave. Konfiguracijo ponudnika preverite ločeno z odobrenimi orodji
in sanitiziranimi dnevniki.

Uporabite prekinitvene točke v `operation`, transakciji repozitorija in adapterju
ponudnika. Beležite ime orodja, izid in trajanje, ne pa vhodnih vrednosti ali žetonov za dostop.
Upravljavcu omogočite vpogled v stderr; nikoli ne dodajajte diagnostičnih `print` klicev v
stdout strežnika stdio.

Strežnik beleži prek Pythonovega `logging` modula v stderr. Beleženje protokola MCP
je v specifikaciji 2026-07-28 zastarelo, zato vzorec ne kliče pomočnika SDK za
obvestila o beleženju. Žični test preveri, da zahteva, ki posreduje
ključ `io.modelcontextprotocol/logLevel` metapodatkov, še vedno ne prejme
`notifications/message`, da se vrstica dnevnika za upravljavca pojavi na stderr in
da stdout ostane čist JSON-RPC. Ne kliče odstranjenega trajnega
načina ravni beleženja. Zbirko testov zaženite z opozorili kot napakami, da dokažete, da aplikacija ne uporablja
zastarelega pomočnika SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Oblikujte smiselne obremenitvene teste

Zakasnitev je čas, ki ga potrebuje zahteva. Zakasnitev p95 je vrednost, pri kateri ali pod katero je
95 % izmerjenih zakasnitev zahtev. Opravilo neprekinjene integracije (CI)
samodejno zažene preverjanja ob spremembah.

Uporabite sintetične podatke in ločene identitete za obremenitev. Sočasnost povečujte po stopnjah,
pri čemer ohranite nespremenjen korpus poizvedb/za relevantnost. Merite p50/p95/in p99 zakasnitev, stopnjo časovnih omejitev
, čakanje na sklad povezav, CPE zbirke podatkov/V/I, omejevanje ponudnika in pravilnost med shrambami
. Vključite preklice, odgovore ponudnika 429/in 5xx, hladne predpomnilnike ter eno počasno
poizvedbo, medtem ko je aktivna druga shramba.

Navedite velikost nabora podatkov, omejitve sklada povezav, konfiguracijo indeksov, strojno opremo/in raven storitve,
mešanico zahtev ter izmerjeno trajanje. Hiter zank testnega orodja s ponaredki je usmerjevalni
mikrobenchmark, ne rezultat prepustnosti za produkcijo ali izolacije najemnikov.

## Pogodba CI

CI naj uporablja CPython 3.13.17, namesti `solution/requirements-test.txt`, in zažene
`python -m pytest -q` iz `solution`. Opravilo naj ne uspe, če je izhodna koda različna od nič.
Za privzeta preverjanja poverilnice za žive storitve niso potrebne. Poverilnice za integracijo
omejite na zaščiteno opravilo, ki se izvaja samo po izbiri; ne razkrivajte jih nezaupanja vredni kodi.

Gradnje vsebnikov, uvajanje v oblak in interakcija z uporabniškim vmesnikom so ločena preverjanja
in ne predpostavke, povezane z uspešnim enotskim testom.

## Preizkusite

V testno zahtevo vnesite napačno shrambo, v ponarejeni transport pa nepravilen odgovor ponudnika.
Potrdite, da vsak spodleti na pričakovani meji.
Nato spremembe odstranite in test zaženite znova. Zapišite, kateri dokazi bi bili potrebni
za preverjanje vsake zunanje odvisnosti v resničnem okolju.

Preverite razumevanje: uspešno opravljen `test_database.py` test dokazuje ponarejeno
pogodbo transakcije, ne pa dejanskega uveljavljanja RLS. Za preverjanje samega pravila je potreben
konfiguriran test zbirke podatkov v živo.

## Kaj ste se naučili

Testi potrjujejo lastnosti samo na mejah, ki jih dejansko izvajajo.
[Prejšnje: semantično iskanje](../07-Semantic-Search/README.md) |
[Naslednje: integracija z VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->