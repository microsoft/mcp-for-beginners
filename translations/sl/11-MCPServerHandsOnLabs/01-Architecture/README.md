# Osnovni koncepti arhitekture

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
To je lekcija o arhitekturi za [skupno aplikacijo](../solution/README.md),
ne pa za drugi samostojni strežnik.
Za lekcijo namenite 45–90 minut, brez časa za namestitev in prenose. Najprej preberite
[uvod](../00-Introduction/README.md) ; vaja brez povezave
pa zahteva tudi [nastavitev rešitve](../solution/README.md#run-without-external-services).

## Cilji učenja

- Analizirajte protokolarno, poslovno, podatkovno in infrastrukturno plast.
- Pojasnite odgovornost posamezne komponente.
- Načrtujte relacijsko shemo za več najemnikov.
- Implementirajte upravljanje združevanja povezav in njihovega življenjskega cikla.
- Uporabite vzorce za obravnavo napak in beleženje.
- Ocenite arhitekturne kompromise.

## Sledite grafu odvisnosti

| Datoteka | Odgovornost | Preberite jo zaradi |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, orodij, preverjanj principalov, MRTR | Meje zahtev |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Nastavitve, protokoli repozitorija in vdelovalnika, resnični prilagojevalniki | Življenjski cikel virov in SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Maloprodajne tabele, ključi, RLS in indeksi | Celovitost podatkov |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Uradni odjemalec, izrecno odkrivanje in klici | Potek protokola na strani gostitelja |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Vnos vdelav, namenjen samo upravljavcem | Ločevanje pravic za branje in pisanje |

`create_server(repository, embedder, principal)` združuje uradni SDK z
vbrizganimi zunanjimi odvisnostmi. Produkcijsko okolje ustvari resnične prilagojevalnike v
`dependencies`; testi pa ustvarijo ponaredke v testnem paketu. V produkciji ni
okoljske spremenljivke, ki bi onemogočila varnost ali zamenjala zbirko podatkov z lažnimi podatki.

Produkcijski življenjski cikel ob zagonu enkrat odpre zbirko povezav in odjemalca HTTP ter ju zapre ob
zaustavitvi. Vsaka operacija z zbirko podatkov pridobi lastno povezavo in transakcijo.
Nikoli ne hranite povezave, vzete iz zbirke, izbire trgovine ali žetona nosilca na
globalnem objektu procesa »trenutni uporabnik«.

## Ločite življenjski cikel prenosa od pooblastil

Zahteve MCP 2026-07-28 so samozadostne. Ponovna uporaba povezave HTTP ali cevi stdio
ne potrjuje pristnosti nove operacije. Principal lokalnega procesa določi
njegov zaupanja vreden upravljavec, medtem ko vsak klic orodja poda trgovino in
parametre poizvedbe.

Pri oddaljenem delovanju za več uporabnikov določite principal na podlagi žetona, preverjenega pri
**vsaki zahtevi HTTP**, in nato uporabite ta principal, vezan na zahtevo, znotraj iste storitvene
meje. Ne uporabljajte `ALLOWED_STORES` vrednosti pod nadzorom odjemalca ali posredovane glave
kot identitete brez pogodbe z zaščitenim in avtenticiranim prehodom.

Za te omejene poizvedbe ni potreben ročaj aplikacije, ki bi se ohranil med klici. Če
dodate paginacijo ali opravilo za poročilo, naj bo ročaj izrecen, neprosojen, kratkoživ,
preklicljiv ter vezan na avtenticiranega klicatelja, najemnika, operacijo in
normalizirane argumente. Pri vsakem iskanju znova preverite pooblastila. Ročaj ni poverilnica
nosilca in ne dovoljuje spreminjanja trgovine.

## Načrtujte plast zbirke podatkov

Vsaka tabela v lasti najemnika vključuje `store_id`. Sestavljeni tuji ključi preprečujejo, da bi
vrstična postavka v eni trgovini kazala na izdelek ali prodajo iz druge trgovine.
Poizvedbe vključujejo izrecni pogoj za trgovino **in** uporabljajo RLS kot dodatni obrambni sloj.

`PostgresRepository.connection` odpre `transaction(readonly=True)` in kliče
`set_config('app.store_id', $1, true)`. Končni `true` poskrbi, da je kontekst
omejen na transakcijo. Potrditev, povrnitev in preklic morajo vedno sprostiti
povezavo, ne da bi naslednji klicatelj podedoval izbiro trgovine.

Izvajalna vloga ni lastnik tabele, superuporabnik ali `BYPASSRLS` vloga. Ima samo pravice
SELECT. Zbirka povezav omejuje število sočasnih povezav na pet in
uveljavlja desetsekundno časovno omejitev ukaza/za stavke. To so vzorčne omejitve,
ne pa univerzalna priporočila za določanje velikosti.

## Izberite uporabne napake in telemetrijo

Pričakovane napake pri vnosu, avtorizaciji in odvisnostih se prikažejo kot napake orodja,
ne kot prazna uspešna poročila. Podrobnosti ponudnika zbirke podatkov/ostanejo v diagnostiki za upravljavce in so prikazane samo kot sanitizirane vrste napak. Imena orodij in čas izvajanja so
varne operativne oznake; surovi pozivi, vrednosti SQL, žetoni in vrstice s podatki strank
niso varni.
Orodje za poročila zapiše sanitizirano število vrstic v stderr prek Pythonovega

modula. Ne pošilja obvestil MCP o beleženju: beleženje protokola
`logging` je v različici 2026-07-28 opuščeno, zato
(`logging/setLevel`, `notifications/message`) vzorec ni odvisen od opuščene pomočnice za beleženje v SDK-ju. Zahteva, ki
pošlje ključ metapodatkov
še vedno ne prejme obvestila protokola o beleženju. `io.modelcontextprotocol/logLevel` Dnevniki za upravljavce ostanejo na stderr, tako da stdout ohrani
JSON-RPC MCP.
Vaja

## Zaženite

zbirko testov brez povezave [Sledite uspešnemu poročilu in napaki zbirke podatkov skozi izvorno kodo in](../solution/README.md#run-without-external-services).
teste. Nato narišite lastno mejo plasti za oddaljeni principal, avtenticiran z žetonom,
ne da bi spreminjali vmesnik repozitorija.
Primerjajte zasnovo RLS s skupno shemo z ločenimi zbirkami podatkov za posamezne najemnike. Obravnavajte

število povezav, migracije, obnovitev varnostnih kopij, napake upravljavcev in obseg
posledic. Pojasnite, zakaj lahko vsiljevanje pregledov indeksov ali povečevanje zbirke povezav brez meritev
poslabša zmogljivost.
Preverite svoj odgovor: nastavitev trgovine, omejena na transakcijo, se konča skupaj s transakcijo,

medtem ko se lahko povezava v zbirki ponovno uporabi. Ločena zbirka podatkov za posameznega najemnika zagotavlja
drugačno mejo izolacije, vendar zahteva dodatno delo pri zagotavljanju virov in migracijah.
Kaj ste se naučili

## Delite infrastrukturo, ne pa implicitnih pooblastil uporabnikov.

Prejšnje: uvod
[Naslednje: varnost in večnajemništvo](../00-Introduction/README.md) |
[Naslednje: varnost in večnajemništvo](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->