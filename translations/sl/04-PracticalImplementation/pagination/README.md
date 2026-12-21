# Paginacija in veliki nabori rezultatov

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Predvideni čas:** 45–90 minut, brez časa za nastavitev
in prenose. Uporabite CPython `3.13.17` in uradni `mcp` SDK `2.3.0`.

Pred začetkom dokončajte [praktično implementacijo](../README.md) ali pa morate biti
vešči zagona odjemalca in strežnika Python prek standardnega vhoda/in izhoda
(`stdio`). Kazalec je zaznamek, ki ga zagotovi strežnik in označuje naslednjo stran;
neprosojni kazalec je vrednost, ki jo odjemalec obravnava kot neinterpretirano.

Naučite se vračati omejene strani, prenašati neprosojen kazalec, ohranjati stabilno razvrščanje
in zavrniti neveljavne kazalce. Izvedljiva
[strežnik](../../../../04-PracticalImplementation/pagination/server.py) in [odjemalec](../../../../04-PracticalImplementation/pagination/client.py) uporabljata uradni SDK.

## Zakaj uporabljati paginacijo?

Vračanje celotne zbirke podatkov ali imenika lahko izčrpa pomnilnik, zakasni prvi
uporaben odgovor ter preseže omejitve konteksta ali zahtev odjemalca. Pridobite in
obdelajte omejeno stran naenkrat.

MCP podpira paginacijo s kazalci za `tools/list`, `resources/list`,
`prompts/list`, in `resources/templates/list`. Stran vsebuje vnose in,
kadar obstaja še ena stran, `nextCursor`. Odjemalec pošlje točno to vrednost kot
`cursor` v naslednji zahtevi. Odsotnost ali vrednost null `nextCursor` zaključi pregledovanje.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Zaženite celoten primer

V tem imeniku uporabite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Odjemalec zažene lasten podproces in izpiše imena vseh dvanajstih elementov v JSON-u.
Zbirka testov pokriva ta katalog, testni primer s praznim kazalcem, laboratorijsko vajo predpomnjenja
in praktični vzorec v Pythonu.
Poiščite `"items": ["Item 001", ... "Item 012"]` in
`"supported_versions"` ki vsebuje `2026-07-28`. Natančen JSON se izpiše v
eni vrstici. Če želite končati prej, pritisnite Ctrl+C.

Če PowerShell blokira aktivacijo, namesto tega neposredno uporabite tolmač:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
nato `.\.venv\Scripts\python.exe client.py` in
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` po
namestitvi. Če uvoz ne uspe, preverite, ali se je ukaz za namestitev uspešno izvedel
v aktivnem okolju.

**Odpravljanje težav v sistemu Windows:** Odkrivanje lahko poteče tudi ob uporabi
`PYTHONUNBUFFERED=1`. Če odjemalec ali testi potečejo med čakanjem na
`server/discover`, preverite različici Pythona in `mcp` , zabeležite napako
in ne predpostavljajte, da je bil katalog pregledan.

Katalog je javen, nespremenljiv in namenoma majhen: vsebuje dvanajst virov,
ki so na voljo v straneh po štiri. Ne prikazuje zmogljivosti zbirke podatkov ali
avtorizacije. Obe končni točki sta lokalna procesa stdio, ne oddaljeni storitvi.

## Razumevanje implementacije

### Povratni klici strežnika

[server.py](../../../../04-PracticalImplementation/pagination/server.py) uporablja nizkonivojski SDK-jev `on_list_resources` povratni klic
ker mora izrecno nadzorovati paginacijo. Povratni klic je funkcija, ki jo
SDK pokliče ob prejemu zahteve. Ta povratni klic prejme parametre za paginacijo
in vrne `ListResourcesResult`. SDK doda strežnikove
podrobnosti in namige za predpomnjenje: zasebno pomeni, da rezultat ni namenjen skupnemu predpomnilniku,
ničelna življenjska doba pa pomeni, da ga ne smemo znova uporabiti kot svež rezultat.

Strežnik prepozna samo natančne zaznamke, ki jih lahko izda za različico
kataloga `v1`. Poljubnega vnosa nikoli ne pretvori v nepreverjen odmik seznama.
Prazen, nepravilno oblikovan, izven obsega ali zastarel kazalec vrne `-32602`
(`Invalid Params`), namesto da bi tiho znova začel s prvo stranjo. Ta
strežnik nikoli ne izda `""`, zato je tukaj prazen kazalec preprosto tak, ki ga strežnik ni
izdal. Drug strežnik lahko izda `""` kot veljaven kazalec; glejte
[Razlikovanje med praznim kazalcem in njegovo odsotnostjo](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` razreši samo URI-je, ki so prisotni v istem katalogu; neznani
element prav tako vrne `-32602`.

Nizovna predstavitev teh zaznamkov ni API za odjemalce. Odjemalci jih
ne smejo razčlenjevati, povečevati ali ustvarjati lastnih zaznamkov.

### Pregledovanje z odjemalcem

[client.py](../../../../04-PracticalImplementation/pagination/client.py) izbere trenutni protokol in pošlje
`server/discover` za poizvedbo o tem, kaj strežnik podpira. SDK hrani tudi
vnaprej izpolnjen rezultat odkrivanja, ko izberete različico. Sam ta lokalni rezultat
ne dokazuje, da je strežnik prejel zahtevo, zato odjemalec preveri in
uporabi dejanski odgovor.

Pregledovanje nato poteka tako:

1. Zahteva prvo stran brez kazalca.
2. Obdela vrnjene vnose in prebere njihove vire.
3. Nespremenjeno posreduje `next_cursor` .
4. Ustavi se samo, ko ni naslednjega kazalca. Preverjanje je `cursor is None`, zato
   kazalec s praznim nizom nadaljuje pregledovanje.
5. Zavrne ponovljeni kazalec, namesto da bi se neskončno vrtel.

Pomožna funkcija `iter_pages(client)` v [client.py](../../../../04-PracticalImplementation/pagination/client.py) izvaja korake 1,
3, 4 in 5 ter vsakič vrne eno stran.

Ta majhen prikaz zaradi preglednega izpisa zbere imena dvanajstih elementov.
Pri velikih naborih obdelajte ali posredujte vsako stran znotraj zanke, namesto da
zadržujete vse vnose. Omejite tudi skupno število strani, pretečeni čas in nadaljnje
branje virov v skladu z omejitvami svoje aplikacije.

## Razlikovanje med praznim kazalcem in njegovo odsotnostjo

Zahteva brez `cursor` zahteva prvo stran. Zahteva z
`cursor: ""` zahteva stran, ki jo je strežnik označil s praznim nizom.
To sta različni zahtevi, zato ju obravnavajte različno.

Specifikacija [paginacije](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
določa:

- Odjemalci **MORAJO** kazalce obravnavati kot neprosojne žetone.
- Prazen niz je veljaven kazalec, zato **SE NE SME** obravnavati kot
  konec rezultatov.
- Odjemalci **NAJ** manjkajoči `nextCursor` obravnavajo kot konec rezultatov.
- Neveljavni kazalci **NAJ** povzročijo napako s kodo `-32602`.
- Odjemalci **NE SMEJO** predpostavljati stalne velikosti strani.

Specifikacija [predpomnjenja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
določa še, da strežniki **MORAJO** uporabljati enako `cacheScope` za vse odzivne strani
dane zahteve za seznam.

Vaja: v Pythonu primerjajte kazalec z `None`. `if not cursor` in
`if cursor:` oboje obravnavajte `""` kot »ni več strani«, zato se pregledovanje prezgodaj ustavi
in tiho izpusti preostanek seznama. V TypeScriptu primerjajte z
`undefined` namesto preverjanja resničnostne vrednosti.

Testi [paginacije](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) uporabljajo majhen
testni strežnik, katerega prvi `nextCursor` je `""`. Vsak primer preverijo
posebej:

| Test | Zahteva | Kaj dokazuje |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Brez kazalca | Strežnik vrne prvo stran, njen `nextCursor` pa je `""`, kar pomeni, da sledijo še drugi rezultati. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Strežnik vrne drugo stran, ne prve. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Pregledovanje ne pošlje kazalca, nato `""`, nato `page-3`, vrne vseh pet elementov, vsaka stran pa ima enak `ttlMs` in `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Predpomnjena prva stran, nato `cursor: ""` | Odjemalec SDK je predpomnil samo stran brez kazalca. Zahteva s `""` je kljub temu dosegla strežnik. |

Če želite sami preveriti teste, spremenite `if cursor is None` v `iter_pages` v
`if not cursor` in jih zaženite. Test pregledovanja ne uspe, ker se pridobi samo prva
stran. Nato razveljavite spremembo.

## Izbira strategije kazalcev

| Podatki | Ustrezen pristop | Pomembna omejitev |
| --- | --- | --- |
| Nespremenljiv katalog | Natančni zaznamki z različico | Zavrni zastarele različice |
| Spreminjajoča se tabela | Stabilni ključ in dodatni razločevalni ključ | Določi vedenje pri vstavljanju/in brisanju |
| Poročilo, ustvarjeno iz posnetka v določenem trenutku | ID posnetka in zadnji ključ | Potek veljavnosti shranjenih posnetkov |
| Zasebna poizvedba | Stanje, zaščiteno in vezano na klicatelja | Znova preveri pooblastila za vsako stran |

Kadar imajo vrstice enako vrednost za razvrščanje, je dodatni razločevalni ključ dodatna enolična vrednost,
na primer ID elementa, ki zagotavlja dosleden vrstni red.

Neprosojnost ne pomeni šifriranosti ali nezmožnosti ugibanja. Kazalec ni avtentikacija
niti dovoljenje za branje elementa. Base64 podatke predstavi kot besedilo in ga je preprosto
dekodirati; ne gre za šifriranje. Base64 sam po sebi ne zagotavlja ne celovitosti ne
zaupnosti. Pri občutljivih podatkih povežite vsako stanje kazalca s preverjenim
klicateljem, poizvedbo, vrstnim redom razvrščanja, različico nabora podatkov in potekom veljavnosti. Zavrnete spremenjeno ali
pretečeno stanje in v kazalce ne vključujte skrivnosti.

Pri zbirkah podatkov razvrščanje, filtriranje in omejitve strani uveljavite pri viru podatkov.
Nalaganje vseh vrstic in njihovo naknadno rezanje ne reši težav s pomnilnikom.
Ne predpostavljajte, da je vrstni red pri pregledovanju imenika stabilen med zahtevami za posamezne strani.

## Preverjanje vedenja

Testi [protokola](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) uporabljajo dejanske odjemalce SDK
in podprocese. Preverjajo:

- Vse tri strani so omejene, urejene, popolne in se ne prekrivajo.
- Zadnja stran nima kazalca za nadaljevanje.
- Ponovljena zahteva za prvo stran vrne enak rezultat.
- Neveljavni in zastareli kazalci povzročijo napako, namesto da bi vrnili stran, ki je videti kot uspešen rezultat.
- Naštete vire je mogoče prebrati; branje neznanih virov ne uspe.
- Prisotni so trenutni tipi rezultatov in polja za predpomnjenje.

Testi [paginacije](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ločeno preverjajo
izpuščene kazalce in kazalce s praznim nizom, kot je opisano v razdelku
[Razlikovanje med praznim kazalcem in njegovo odsotnostjo](#tell-an-empty-cursor-from-an-omitted-one).
V tem imeniku zaženite obe datoteki:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Po nastavitvi [Inspector CLI](../README.md#inspector-cli-setup), zaženite:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Ukaz Inspectorja za izpis seznama lahko samodejno sledi kazalcem in prikaže vseh
dvanajst elementov. Za pregled posameznih strani s štirimi elementi uporabite teste SDK.

## Nadaljnje učenje

**Preverite:** Zakaj mora odjemalec nespremenjeno posredovati `nextCursor` ? Strežnik
določa pomen zaznamka; njegova izdelava ali spreminjanje lahko izbere
napačno stran ali povzroči napako zaradi neveljavnega kazalca.

Pregledali ste tri omejene strani in spoznali, da kazalec ne podeljuje
pooblastil. Vrnite se k razdelku [praktična implementacija](../README.md), ali
nadaljujte na [najboljše prakse](../../08-BestPractices/README.md) in
[študije primerov](../../09-CaseStudy/README.md). Za podrobnejši kontekst upravljanja konteksta
si oglejte izbirno lekcijo o [inženirstvu konteksta](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->