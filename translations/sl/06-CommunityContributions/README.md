# Skupnost in prispevki

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Stopnja:** Srednja. **Ocenjeni čas:** 20–40 minut, brez časa za pripravo.
Neobvezna [praktična vaja s CSV-jem](samples/python/README.md) traja približno
45–90 minut, brez časa za pripravo.

**Preden začnete:** Dokončajte [Napredne teme modula 05](../05-AdvancedTopics/README.md),
ali po potrebi preglejte njegove lekcije. Vedeti morate, kako odjemalec MCP pokliče orodje
strežnika in znati brati funkcije Python in JSON. Za
neobvezno vajo potrebujete tudi terminal in Python; vzorčna datoteka README
vsebuje navodila za nastavitev.

[![Kako prispevati k MCP: orodja, dokumentacija, koda in še več](../../../translated_images/sl/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Izberite sliko za ogled lekcije. Spodnji vir z različico uporabite, kadar
videoposnetek prikazuje starejšo sintakso SDK-ja ali postopke prispevanja.

## Pregled

Prispevajte k protokolu Model Context Protocol (MCP) z dokumentacijo, prijavami težav
, popravki kompleta za razvoj programske opreme (SDK) ter neodvisno vzdrževanimi
strežniki. Ta lekcija združuje smernice skupnosti z orodjem, ki ga je mogoče zagnati, za
vrednosti, ločene z vejicami (CSV), besedilni format za tabelarične podatke.

SDK je knjižnica, ki vam pomaga implementirati protokol. Primer uporablja
Python SDK `mcp==2.3.0` in CPython `3.13.17`. Njegova različica paketa in
revizija protokola sta različna identifikatorja.

## Učni cilji

Ob koncu te lekcije boste znali:

- Poiščite ustrezno skupnost MCP in kanal za prispevke.
- Razlikujte med spremembami specifikacije ter prispevki za SDK in strežnike.
- Zaženite in raziščite orodje MCP po meri.
- Pripravite osredotočen prispevek z dokazi, ki jih je mogoče ponoviti.
- Pojasnite, kako deliti strežnik, ne da bi si izmišljali API za pakete na ravni protokola.

## Ekosistem skupnosti MCP

Vzdrževalci protokola, vzdrževalci SDK-jev, avtorji strežnikov, ponudniki integracij,
in uporabniki prispevajo v različnih repozitorijih. Začnite z vodnikom za prispevke v projektu
namesto da bi predpostavljali, da povsod velja en sam postopek.
Ena **prijava težave** opisuje težavo ali predlog; **zahtevek za združitev (PR)** predlaga
določeno spremembo, ki jo lahko drugi pregledajo. Strežnik izpostavlja operacije, imenovane
**orodja**, odjemalec pa zahteva te operacije v imenu svojega gostitelja.

### Uradni kanali in viri

- [Organizacija MCP na GitHubu](https://github.com/modelcontextprotocol)
- [Dokumentacija MCP](https://modelcontextprotocol.io/)
- [Specifikacija MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Komunikacijski kanali MCP](https://modelcontextprotocol.io/community/communication)
- [Delovne in interesne skupine](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referenčni strežniki](https://github.com/modelcontextprotocol/servers)
- [Pregled uradnih SDK-jev](https://modelcontextprotocol.io/docs/sdk)
- [Register MCP](https://modelcontextprotocol.io/registry/about)

### Viri za skupnost

Imeniki, ki jih vzdržuje skupnost, kot sta
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) in
[PulseMCP](https://www.pulsemcp.com/) vam pomagajo odkrivati projekte. Niso
dokaz, da je strežnik varen, vzdrževan ali združljiv z vašim gostiteljem.
Preglejte njegovo izvorno kodo, zgodovino izdaj, zahtevana dovoljenja in dokaze o testiranju.
Na uradni komunikacijski strani poiščite aktualne kanale za razpravo
namesto da se zanašate na nepreverjeno povabilo ali oznako.

## Prispevanje k MCP

### Izberite ustrezen prispevek

Podatkovna **shema** opisuje strukturo podatkov. **regresijski test** zazna
predhodno opaženo težavo, če se ponovi.

| Prispevek | Dokazi, ki jih je treba vključiti |
| --- | --- |
| Specifikacija ali shema | Težava, revizija, skupinska razprava, prototip |
| Popravek napake v SDK-ju | Točna izdaja, reprodukcija, neuspešen regresijski test |
| Dokumentacija | Popravek, podprt z virom, povezave, izvedljivi primeri |
| Novo orodje ali strežnik | Različice, sheme, omejitve, testi, namestitev |
| Podpora skupnosti | Podrobnosti o reprodukciji brez zasebnih podatkov |

Za spremembe protokola uporabite vodnik za prispevke k specifikaciji, pri prizadetem
SDK-ju pa za napake v SDK-ju uporabite sledilnik težav in vodnik v repozitoriju dokumentacije
za popravke dokumentacije. Novi strežniki so lahko v svojih lastnih repozitorijih.

Dokumentacija, razvrščanje prijav, testiranje, mentorstvo in izboljšave dostopnosti
so prav tako dragoceni prispevki. Upoštevajte kodeks ravnanja vsakega repozitorija,
licenco, zahteve glede prispevanja in pravila za razkritje uporabe umetne inteligence.

### Postopek prispevanja k specifikaciji

Uradni [vodnik za prispevke](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
zahteva konkretne dokaze o izvedbi in predloge usmerja skozi
[Predlog za izboljšavo specifikacije (SEP) postopek](https://modelcontextprotocol.io/community/sep-guidelines).
Preden začnete pisati predlog, se o njem pogovorite z ustrezno delovno skupino in
preden zahtevek SEP pull request označite kot pripravljen za pregled, pridobite sponzorstvo.

Na datum preverjanja lahko samo člani `modelcontextprotocol` GitHub
organizacije odpirajo zahteve za združitev v repozitorij specifikacije.
Nečlani naj uporabijo njene predloge za prijavo težav ali delovne skupine, da se sprememba
obravnava. Ta omejitev ni splošno pravilo za SDK-je ali neodvisne
strežniške repozitorije; preberite njihove lastne smernice.

### Nastavite ciljni repozitorij

Pri delu s specifikacijami upoštevajte aktualna
[navodila za nastavitev](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Uporabite njegovo `.nvmrc` (različico Node) in datoteko zaklepanja (različice odvisnosti), ne pa
zahtev za izvajalno okolje nepovezanega SDK-ja. Imena skriptov spodaj so bila preverjena glede na
[`package.json` v `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Opravilo | Skript v nadrejenem repozitoriju |
| --- | --- |
| Preveri izvorno kodo sheme TypeScript | `npm run check:schema:ts` |
| Znova ustvari artefakte sheme | `npm run generate:schema` |
| Preveri dokumentacijo | `npm run check:docs` |
| Oblikuj izvorno kodo in dokumentacijo | `npm run format` |
| Predogled dokumentacije | `npm run serve:docs` |

Lokalna vaja CSV ne izvaja teh ukazov iz izvornega projekta. Nekateri zahtevajo
lupino, združljivo s POSIX, kot je Bash; za svoje
okolje glejte vodnik izvornega projekta. Ustvarjenih artefaktov sheme ne urejajte ročno.

## Vaja za prispevke: lokalni strežnik CSV

Orodje MCP je operacija, ki jo strežnik izpostavi, ne pa podrazred iz
»standardne knjižnice«, določene s protokolom. Ta primer, pripravljen za učni načrt, uporablja
uradnega Python SDK-ja `MCPServer` in `@mcp.tool()` API-je.

Odprite [izvedljiv vzorec in navodila za namestitev](samples/python/README.md).
Vaja ni obvezna: lahko preberete smernice za prispevanje in nadaljujete
do Modula 07, ne da bi karkoli namestili. Komunicira prek standardnega
vhoda in izhoda (stdio), lokalnega kanala za komunikacijo med procesi.
Celotna izvorna koda je na voljo:

- [Strežnik](../../../06-CommunityContributions/samples/python/csv_server.py): povzemi CSV, filtriraj vrstice z
  dobesednim podnizom ali pretvori vrstice v zapise, združljive z JSON-om.
- [Odjemalec](../../../06-CommunityContributions/samples/python/client.py): zaženi strežnik prek stdio, pošlji
  zahtevo za odkrivanje, pridobi seznam njegovih orodij in preizkusi vsako operacijo.
- [Preizkusi](../../../06-CommunityContributions/samples/python/test_csv_server.py): preveri delovanje CSV-ja, omejene
  vhode, vidne napake in dejanske protokolarne zahteve.

Vaja sprejema samo besedilo CSV. Ne pridobiva URL-jev, ne bere lokalnih datotek,
ne nalaga modelov in ne zahteva pandas. Vnos je omejen na 16.384 bajtov UTF-8
(kodiranje znakov), 100 podatkovnih vrstic in 32 stolpcev. Zavrne
podvojene ali prazne naslove stolpcev ter vrstice z različnim številom polj. Vrednosti CSV ostanejo
nizi: pretvorba ne sklepa o
številskih tipih, ne izvaja formul in ne spreminja datotek.

### Prispevajte popravek napake

Predpostavimo, da filter CSV napačno obravnava uporabnikovo iskalno vrednost kot regularni
izraz. Dobesedni `.` bi se nato ujemal s skoraj vsako vrstico namesto z
piko. Vzorčni
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) ponazarja predvideno
vedenje z dejanskim klicem orodja. To je vaja iz učnega načrta, ne trditev
da uradni SDK vsebuje to napako.

Za prispevek k obstoječemu projektu:

1. Ponovite prijavljeno vedenje v točno določeni izdaji.
2. Dodajte osredotočen regresijski test, ki pred popravkom ne uspe.
3. Izvedite najmanjši možni popravek in zaženite predpisana preverjanja projekta.
4. V svojem PR opišite vzrok, pričakovano vedenje in opažene rezultate.

### Razširite orodje

Izberite eno izboljšavo, na primer izbiro podmnožice stolpcev. Določite
vhodno/izhodno pogodbo, ohranite obstoječe omejitve, zavrnite neznane stolpce,
in dodajte dejanski preizkus odjemalca, preden spremenite implementacijo. Ne vračajte
sporočila o uspehu za operacijo, ki še ni bila implementirana.

Strežnik že podpira povzemanje, filtriranje in pretvorbo. Operacija transform
namenoma ni oglaševana; njena uvedba je naloga razširitve,
ne pa nedokončana pot, skrita za uspešnim odgovorom.

### Razumevanje trenutnega delovanja protokola

MCP `2026-07-28` pri vsaki zahtevi prenaša različico, identiteto in zmogljivosti;
ne uporablja začetnega rokovanja ali ID-ja seje MCP. Glejte
[različice in združljivost](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Vzorčni odjemalec pošlje zahtevo `server/discover` da bi vprašal strežnik, katere različice protokola
in zmožnosti podpira. Preveri odgovor in izbere
ciljno revizijo. Zaklenjeni odjemalec Python lahko sicer uporabi lokalno ustvarjen
rezultat odkrivanja, zato izrecna zahteva preveri dejanski strežnik. Nato
izpiše orodje in izvede dejanske klice stdio.

SDK ustvari in preveri vhodno shemo orodja (opis
sprejetih argumentov) na podlagi njegovega anotiranega podpisa funkcije. Aplikacijska
validacija še vedno uveljavlja omejitve glede števila bajtov UTF-8 in vrstic.
Neveljaven CSV vrne rezultat orodja z napako, ne pa izmišljenih podatkov ali uspešnega
praznega odgovora. Testi preverjajo tudi zavrnitev nepodprte revizije protokola.

## Ustvarjanje in deljenje strežnikov MCP

### Uporabite uradni SDK

Ta [pregled SDK-ja](https://modelcontextprotocol.io/docs/sdk) vsebuje povezave do jezikovnih
implementacij in njihovih ravni podpore. Za drug jezik začnite z
njegovimi trenutnimi primeri in manifesti paketov, namesto da prevajate imena razredov Python
v API-je, ki si jih izmislite.

Izvedljivi primer tega modula je v Pythonu. Za drug programski jezik upoštevajte njegov
vodnik za prispevanje k SDK-ju in pred objavo preverite izbrano izdajo.

### Delite kodo in navodila za namestitev

Delite strežniški repozitorij z licenco, zaklenjenimi odvisnostmi, izvršljivo
izvorno kodo, teste in datoteko README. Dokumentirajte njegov transport, podprte različice protokola
in revizije, vhodne/izhodne sheme, primere napak, dovoljenja in omejitve virov.
Razlikujte med lokalnim procesom stdio in oddaljeno storitvijo.

Če distribuirate paket Python, upoštevajte
[Vodnik za pakiranje Pythona](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Uporabite njegov trenutni `pyproject.toml` potek dela in preizkusite namestitev zgrajenega
artefakta v čistem okolju. Ne predpostavljajte, da uvoz izmišljenega
`mcp_tools` ali `mcp_server` paketa implementira MCP SDK. Uradna odvisnost SDK-ja
ki se uporablja tukaj, je `mcp`.

Ta vaja ne objavi paketa, ne predloži vnosa v register in ne uvede
oddaljene storitve. Za objavo potrebujete lastno identiteto paketa, poverilnice,
in pregled izdaje. Poverilnic nikoli ne vključujte v izvorno kodo ali dnevnike.

### Uporabite obstoječi register MCP

Ta [uradni register MCP](https://modelcontextprotocol.io/registry/about)
že omogoča odkrivanje metapodatkov strežnikov. Kaže na pakete ali oddaljene
strežnike; ni gostitelj paketov ali register posameznih klicev orodij.
Trenutno je dokumentiran kot predogled, zato pred pošiljanjem metapodatkov preverite trenutno shemo in
[vodnik za objavo](https://modelcontextprotocol.io/registry/quickstart)
preden pošljete metapodatke.

Pri skupnostnem projektu razmislite o izboljšanju dokumentacije ali izdelavi
imenika samo za branje z uporabo dokumentiranega API-ja. Predstavitve CRUD v pomnilniku ne zamenjujte
za produkcijski register. Objavljanje in brisanje zahtevata preverjanje identitete
avtorizacijo, trajno shranjevanje, ukrepe proti zlorabam in
operativnega skrbnika. Vnos v register ne nadomesti pregleda strežnika.

### Laboratorijska vaja: odkrivanje ni isto kot zaupanje

[Odkritje ni isto kot zaupanje](discover-vs-trust/README.md) (45–60 min,
in 15-minutni neobvezni izbirni del) primerja vnos v registru, kartico
strežnika, `server/discover`, in `tools/list`. `server.json`
glede na vnaprej določeno shemo in metapodatke njenega paketa, pripnite definicije orodij, da
spremenjen opis zahteva novo odobritev, odkrivanje pa ločite od
dovoljenj. Primerjava [razširitev](discover-vs-trust/extensions-comparison.md)
označuje Skills, Server Cards in Events z njihovo objavljeno stopnjo življenjskega cikla.
V resnični register ni objavljeno nič.

## Najboljše prakse za sodelovanje in skupno rabo

Zahtevke za združitev ohranite osredotočene in se konstruktivno odzivajte na pregled. Koristen
pregled preveri:

- **Jasnost:** ali lahko drug sodelavec namesti in razume primer?
- **Pravilnost:** ali testi pokrivajo dejansko vedenje protokola in poti ob napakah?
- **Združljivost:** ali so različice SDK-ja, izvajalnega okolja in protokola jasno navedene?
- **Dovoljenja:** ali so dostop do podatkov, zunanji klici in stranski učinki jasno opisani?
- **Popolnost:** ali so odvisnosti, omejitve in ukazi dokumentirani?

Varnostne pomisleke zaupno prijavite prek varnostne
politike ciljnega projekta. Ne objavljajte nerazkritih podrobnosti, žetonov, zasebnih podatkov CSV ali občutljivih
dnevnikov za reprodukcijo v javni prijavi ali PR-ju.

## Ključne ugotovitve

- Izberite ustrezno skladišče in upoštevajte njegov trenutni postopek prispevanja.
- Uporabljajte uradne API-je SDK-ja in primere iz učnega načrta predstavite pošteno.
- Preizkusite uspešne operacije in napake prek dejanskega transporta.
- Delite ponovljive dokaze, ne trditev, da neizvedeni primeri delujejo.
- Ločujte distribucijo paketov, odkrivanje strežnikov in klicanje orodij.

## Preverite svoje razumevanje

1. Strežnik vrne napačne vrstice za dobesedni filter. Kam bi prijavili
   težavo in kateri dokazi bi vzdrževalcu pomagali, da jo ponovi?
2. Zakaj seznam v registru ni dokaz, da je strežnik varen za uporabo?
3. Zakaj vzorec izrecno zahteva `server/discover`?

<details>
<summary>Predlagani odgovori</summary>

1. Uporabite sledilnik težav tega strežnika in navedite njegovo različico, majhen neobčutljiv
   vhod, pričakovani rezultat, dejanski rezultat in korake za ponovitev.
2. Seznam opisuje strežnik; ne preverja neodvisno njegove kode,
   dovoljenj, vzdrževanja ali združljivosti.
3. Zahteva preveri različice in zmogljivosti, ki jih oglašuje dejanski strežnik,
   namesto da bi se zanašala na lokalno ustvarjen rezultat odkrivanja v odjemalcu.

</details>

Za vajo zaženite [neobvezno vajo s CSV-jem](samples/python/README.md), nato
preizkusite izboljšavo v [Razširite orodje](#extend-the-tool). Če delite
spremembo, upoštevajte pravilnik ciljnega projekta o prispevanju.

## Dodatni viri

- [Python SDK `v2.3.0` izvorna koda](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Vodnik za prispevanje k Python SDK-ju](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Projekti skupnosti MCP](https://github.com/topics/model-context-protocol)

## Kaj sledi

Prejšnje: [Napredne teme](../05-AdvancedTopics/README.md) |
Neobvezna vaja: [Primer lokalne datoteke CSV](samples/python/README.md) |
Naslednje: [Spoznanja iz zgodnje uvedbe](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->