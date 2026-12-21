# Provjera Python primjera modula 03

Ova je lekcija namijenjena za [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristite CPython **3.13.17** i MCP Python SDK **2.3.0**.

## Što ćete naučiti

Koristite ovu neobaveznu referencu za srednju razinu uz
[Testiranje i otklanjanje pogrešaka](../../08-testing/README.md).
Uključena je u procjenu od 45–90 minuta za tu lekciju, ne računajući postavljanje.
Pokrenut ćete provjere Python primjera i razlikovati stvarni MCP promet od
simuliranih odgovora pružatelja.

## Preduvjeti

Dovršite [Prvi Python poslužitelj](../../01-first-server/solution/python/README.md)
i pročitajte [Modul 02](../../../02-Security/README.md) prije primjera autorizacije
Za podsjetnik o klijentima, alatima i transportima pogledajte
[Osnovni koncepti](../../../01-CoreConcepts/README.md). Započnite u korijenu repozitorija
s aktivnim virtualnim okruženjem lekcije first-server. Pokrenite
`python --version` da biste potvrdili interpreter.

## Kako funkcioniraju provjere

Testna *priprema* postavlja test i nakon njega obavlja čišćenje. Ove pripreme pokreću
poslužitelje na lokalnom računalu i generiraju privremene ključeve za potpisivanje. Pružatelj
modela simuliran je; zahtjevi MCP poslužiteljima su stvarni. Ne trebate
račun za uslugu u oblaku ni pristupni token.

## Pokrenite skup testova

### 1. korak: instalirajte testne pakete

U aktivnom okruženju pokrenite:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2. korak: pokrenite oba skupa testova

Proslijedite oba direktorija pytestu da biste provjerili primjere i kalkulator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Uspješno pokretanje završava pytestovim `passed` brojem testova bez neuspjelih testova. Ako
pytest ne može uvesti paket, upotrijebite `python -m pip --version` da biste provjerili
okruženje prije ponavljanja 1. koraka. Ako test ne uspije, ponovno pokrenite 2. korak s
`-x` da biste stali pri prvom neuspjehu i vidjeli njegov naziv.

## Pokrivenost prema korijenu primjera

Sve su putanje u nastavku relativne u odnosu na `03-GettingStarted`. Za terminologiju tokena
((JWT i javne ključeve koji se upotrebljavaju za provjeru tokena)) pogledajte
[Jednostavna autentikacija](../../11-simple-auth/README.md).
MRTR znači [zahtjev s višestrukim kružnim putovanjima][mrtr]:
poslužitelj može zatražiti dodatne podatke od svojeg klijenta.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Korijen primjera | Pokrivenost |
| --- | --- |
| `01-first-server/solution/python` | Otkrivanje, oba alata i predložak |
| `02-client/solution/python` | Klijent pokrenut izvan vlastitog direktorija; neobavezno dohvaćanje koda putem stdio |
| `03-llm-client/solution/python` | Rezultat alata vraćen simuliranom modelu |
| `05-stdio-server/solution/python` | Četiri alata i nevaljani argumenti |
| `06-http-streaming/solution/python` | Napredak, usmjeravanje i HTTP zaglavlja |
| `10-advanced/code/python` | Definicije alata, provjera valjanosti i klijent |
| `11-simple-auth/code/basic/python` | Provjera tokena i `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Potpisivanje tokena; bez MCP poslužitelja |
| `11-simple-auth/solution/python` | Provjera tokena i `Admin.Write` |
| `16-foundry-toolbox/python` | Zaglavlje Bearer, popis alata i metapodaci odobrenja prema lokalnom zamjenskom poslužitelju; bez Azurea |
| `samples/python` | Alati kalkulatora, dijeljenje s nulom i klijent |

Neki primjeri dijele pomoćne funkcije: oba primjera autentikacije upotrebljavaju iste
provjere tokena.
Pokrenite obje putanje u 2. koraku kako biste provjerili i zajednički kod i
kalkulator. Skup testova također kompajlira Python isječke iz odabranih lekcija
te izvan mreže pokreće primjer testiranja i kalkulator alata Toolkit.

## Provjere protokola i sigurnosti

Otkrivanje pita poslužitelj što podržava. Klijenti fiksiraju `mode="2026-07-28"`,
šalju stvarni `server/discover` s
`client.session.send_discover("2026-07-28")`, provjeravaju valjanost `DiscoverResult`i
usvajaju ga. U ovom SDK-u, `session.discover()` sama vraća sintetički
predmemorirani rezultat koji je instalirao način rada s fiksiranjem. Automatski povratak na staru inačicu i
sintetički rezultat nisu dokaz moderne podrške.
Drugi testovi izravno pregledavaju poruke. Provjeravaju vrstu rezultata,
mogu li se rezultati ponovno upotrijebiti, ostaju li ponovljeni popisi alata u
istom redoslijedu i vraća li se za nepodržanu inačicu `-32022`.
Testovi provjeravaju alate, resurse i predloške resursa. Ovi
poslužitelji ne nude promptove.

HTTP provjere zahtijevaju POST zahtjeve s metapodacima verzije/metode/naziva i bez
zastarjele inicijalizacije, zaglavlja sesije ili samostalnog GET toka.
Testovi autorizacije razlikuju nedostajuće ili nevaljane vjerodajnice (401)
od vjerodajnica bez dopuštenja za tu operaciju (403). Provjeravaju i
potpise, istek te izdavatelja i predviđenog primatelja tokena.
Testovi MRTR-a koriste [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), poslužitelj za
elicitation koji služi samo za testiranje, umjesto uklonjenih primjera Sampling. Provjeravaju
stvarne pozive putem stdio i HTTP-a, odobravanje/odbijanje/otkazivanje, neovlaštene izmjene, istek,
promijenjene argumente, odbijanje nastavka između različitih alata i pozivatelja te
ponavljanje istog zahtjeva. Test autentificiranog subjekta i dalje upotrebljava stvarni JWT
provjerivač iz rješenja za autentikaciju.

## Ograničenja

Skup testova ne provjerava stvarnog pružatelja modela, prijavu ni implementaciju.
Testna priprema pohranjuje zapise u memoriju; ponovnim pokretanjem ti se podaci gube.
Zapečaćeno stanje ne sprječava identično ponavljanje da izradi još jedan
zapis. Promjene u produkciji zahtijevaju trajnu idempotentnost vezanu uz pozivatelja i
autorizaciju za svaku operaciju. Testna priprema nije primjer za implementaciju.

Dodatno štivo: [službeno testiranje SDK-a](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
i [autorizacija](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Provjerite svoje razumijevanje

Ako test klijenta modela prođe, koju je putanju provjerio? Simulirani model
može zatražiti alat i primiti njegov rezultat putem stvarnog MCP klijenta i
poslužitelja. Testom nije provjeren vaš aktivni račun kod pružatelja.

## Sažetak i sljedeći korak

Lokalnim provjerama možete testirati alate, transporte i autorizaciju
bez slanja podataka pružatelju. Vratite se na lekciju
[Testiranje i otklanjanje pogrešaka](../../08-testing/README.md) da biste osmislili vlastitu provjeru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->