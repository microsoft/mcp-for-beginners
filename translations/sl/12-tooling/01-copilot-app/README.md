# Uporaba strežnikov MCP v aplikaciji GitHub Copilot

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Prejšnje:** [Pregled modula 12](../README.md)

**Raven:** Srednja. **Čas:** 45–90 minut, brez namestitve,
prenosov odvisnosti in zagotavljanja virov v oblaku.

Povežite strežnik dokumentacije in lokalni kalkulator z
[aplikacijo GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikacija je **gostitelj**: njen odjemalec MCP se poveže z vsakim strežnikom in agentu omogoči izbrana
orodja. Orodje **Orodje** je operacija, ki jo ponuja strežnik, na primer
seštevanje dveh števil. Sam poziv ne dokazuje, da je bilo orodje zagnano; preverite
klic orodja in njegov rezultat.

V vajah sta uporabljena dva načina komunikacije, imenovana **transporta**. HTTP se poveže
z omrežno končno točko oziroma URL-jem. Pri transportu **stdio**, aplikacija zažene lokalni strežniški
proces in izmenjuje sporočila prek standardnega vhoda in izhoda.

## Cilji učenja

- V aplikaciji poiščite strežnike MCP in jih upravljajte.
- Povežite gostovani strežnik dokumentacije in preverite rezultate njegovih orodij.
- Registrirajte lokalni strežnik stdio z izvršno datoteko in argumenti.
- Razlikujte med nastavitvami transporta, preverjanjem pristnosti in združljivostjo protokola.

## Preden začnete

Potrebujete [aplikacijo GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
prijavljen račun, ki ima dovoljenje za njeno uporabo, in pravice za dodajanje strežnikov MCP.
Za vajo Microsoft Learn potrebujete dostop do interneta. Za vajo s kalkulatorjem
potrebujete lokalno sejo, klon tega repozitorija in CPython 3.13.17.
Viri v oblaku in ključi API niso potrebni.

Za lokalno vajo ustvarite navidezno okolje in namestite odvisnosti
[vzorčnega kalkulatorja](../../03-GettingStarted/samples/python/README.md).
Aplikacija morda ne bo prevzela aktiviranega okolja ali delovnega imenika
vašega terminala, zato si zabeležite absolutni poti do izvršne datoteke Python in do
`mcp_calculator_server.py`.

Koraki sledijo [navodilom za prilagajanje aplikacije](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Posnetki zaslona prikazujejo starejšo postavitev. Trenutni vmesnik aplikacije in njegova povezava s temi strežniki
tukaj nista bila preizkušena, zato se lahko oznake in pozivi razlikujejo.
Če vam pravila organizacije preprečujejo nadaljevanje, se obrnite na skrbnika.

## 1. korak: Poiščite nastavitve MCP

1. V stranski vrstici aplikacije izberite **Prilagodi**, nato pa **MCP**.
2. Prebrskajte razpoložljive strežnike ali izberite možnost za dodajanje strežnika po meri.
3. Če želite upravljati že nameščen strežnik, odprite **Nameščeno**.

Glede na uradna navodila so aplikaciji na voljo tudi strežniki MCP, konfigurirani v repozitoriju in z vmesnikom CLI.
Pred spremembo preverite obseg konfiguracije:
osebna namestitev in strežnik, določen v repozitoriju, nista
ista nastavitev. Nastavitev VS Code ne kopirajte v aplikacijo in ne predpostavljajte, da vsak odjemalec
uporablja isto konfiguracijsko shemo.

Pred namestitvijo preverite izdajatelja strežnika, njegov izvor, zahtevani dostop in ukaz za zagon.
Lokalni strežnik izvaja kodo v napravi, iz katere je zagnan.
Omogočite le orodja, potrebna za vajo, in pred dovoljenjem za izvajanje preverite njihova dovoljenja.
Ne predpostavljajte, da dodajanje strežnika omogoči neomejen dostop
ali da je treba pri vsaki različici aplikacije znova zagnati aplikacijo; preverite njeno stanje in navodila za
ponovno nalaganje.

## 2. korak: Povežite Microsoft Learn

Strežnik [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
išče po uradni dokumentaciji ter pridobiva članke in vzorce kode. Njegova
objavljena končna točka uporablja Streamable HTTP in ne zahteva preverjanja pristnosti.
Streamable HTTP lahko vrne odgovor kot tok dogodkov. Strežniško poslani dogodki
(SSE) so oblika, ki se uporablja za tak tok; starejši transport SSE je
ločena možnost.

1. V razdelku **Prilagodi** > **MCP**, poiščite Microsoft Learn. Če je na seznamu, ga izberite
   in preglejte navodila za namestitev. Če ga ni na seznamu, dodajte strežnik po meri
   s temi vrednostmi:

   | Nastavitev | Vrednost |
   | --- | --- |
   | Ime | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), ne zastareli transport SSE |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Preverjanje pristnosti | Brez; ne dodajajte poverilnic |

2. Potrdite končno točko in dokončajte namestitev. V razdelku **Nameščeno**, preverite
   stanje povezave in morebitne prijavljene napake.
3. V klepetu, v katerem je strežnik na voljo, pošljite:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Preverite priklic orodja, njegove argumente in vrnjene povezave do
   dokumentacije. Odgovor modela brez rezultata orodja ni dokaz, da je ta
   povezava delovala. Če orodje ni na voljo, preverite stanje strežnika,
   omejitve pravilnikov in napake; odgovora ne obravnavajte kot dokaz uspeha.

Končna točka je vrnila rezultate z uporabo zastarele `2025-03-26` revizije.
Podpora za `2026-07-28` ni bila potrjena; uspešno iskanje
ne dokazuje, katero revizijo je uporabila vaša aplikacija.

Odprtje končne točke v brskalniku ni preizkus MCP. Dokumentacija Learn
navaja, da lahko dostop prek brskalnika vrne HTTP 405. Tudi neuspešna povezava ni
razlog za izklop preverjanja TLS ali dodajanje poverilnic tej javni končni točki.

## 3. korak: Povežite svoj strežnik stdio

Uporabite [kalkulator v Pythonu](../../03-GettingStarted/samples/python/README.md).
Omogoča `add`, `subtract`, `multiply`in `divide`ter ne potrebuje ključa API
ali zbirke podatkov.

1. V terminalu se premaknite v `03-GettingStarted/samples/python` v svojem klonu,
   aktivirajte navidezno okolje, opisano v datoteki README vzorca, in zaženite:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Isti ukazi delujejo v sistemih macOS in Linux, ko aktivirate okolje.
   Pričakujte `1 passed`. Preizkus zažene kalkulator s Pythnovim `-u` stikalom
   za nepredpomnjeni izhod. Preveri kalkulator prek stdio, ne pa njegove povezave
   z aplikacijo. Pred nadaljevanjem odpravite morebitne težave z odvisnostmi ali preizkusi.
2. V razdelku **Prilagodi** > **MCP**, dodajte strežnik po meri z naslednjimi nastavitvami.
   Natančna imena polj so odvisna od različice aplikacije; na starejšem posnetku zaslona je
   transport stdio označen kot **Lokalno**.

   | Nastavitev | Vrednost |
   | --- | --- |
   | Ime | `Calculator` |
   | Transport | stdio (Lokalno), ne HTTP ali zastareli SSE |
   | Ukaz | Absolutna pot do izvršne datoteke Python v vašem navideznem okolju |
   | Argumenti | `-u`, nato absolutna pot do `mcp_calculator_server.py`, kot dva argumenta |
   | Spremenljivke okolja | Ta vzorec jih ne potrebuje |

   V sistemu Windows je lahko ukaz na primer
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   argument skripta pa
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Oboje zamenjajte z dejanskima potema. Če pot vsebuje presledke, izvršno datoteko ločite od njenih
   argumentov. Vnesite `-u` pred potjo do skripta
   in pot do skripta ohranite kot en argument, pri čemer upoštevajte pravila obrazca za vnos
   argumentov. S tem konfigurirate strežniški proces aplikacije ločeno od preizkusa.

   ![Posnetek zaslona starejšega obrazca za strežnik po meri, ki prikazuje transport Local, ukaz, argumente in spremenljivke okolja.](../../../../translated_images/sl/config-stdio.7f605ca4d41a23a1.webp)

   Nadomestne vrednosti za datotečni strežnik na posnetku zaslona niso primerne za to
   vajo s kalkulatorjem. Gostitelj zažene proces stdio; ne zaženite ločenega
   poslušalnika HTTP in ne vnesite URL-ja. Zunaj sistema Windows izberite izvršno datoteko Python v navideznem okolju
   za svoj operacijski sistem.

3. Shranite konfiguracijo ter preverite stanje strežnika in razkrita orodja.
4. V klepetu, v katerem je strežnik na voljo, pošljite:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Potrdite, da se je `add` priklic dejansko izvedel s temi argumenti in
   vrnil `8`. Po želji ponovite z `divide`, pri čemer uporabite `a=10` in `b=0`, da
   preverite napako orodja, namesto da bi jo razumeli kot veljaven rezultat.

Pri stdio se za sporočila MCP uporablja stdout. Diagnostika strežnika sodi v stderr
namesto tega. Proces, ki v terminalu čaka na vhod MCP, sam po sebi ne dokazuje ne neuspeha ne
uspeha; z odjemalcem MCP preverite odkrivanje, seznam in priklic.

Povezava med aplikacijo in kalkulatorjem ter prikaz njenih napak tukaj nista bila
preizkušena. Samostojni preizkus ne dokazuje, katero revizijo bo uporabljala vaša
nameščena aplikacija.

## 4. korak: Konfigurirajte preverjanje pristnosti in spremenljivke okolja

Pri strežniku HTTP, ki zahteva preverjanje pristnosti, upoštevajte navodila njegovega ponudnika.
Če ponudnik zahteva OAuth, protokol za dodeljevanje omejenega dostopa do storitve, raje uporabite podprti postopek prijave OAuth v gostitelju.
OAuth
ID odjemalca OAuth identificira odjemalca; ni žeton
za dostop in že sam vnos ne dokonča avtorizacije.

Če ponudnik izrecno zahteva glavo s ključem API, jo vnesite samo v
predvideno konfiguracijo strežnika in preverite, kako jo gostitelj shrani. Žetonov ne prilepite
v pozive, posnetke zaslona, izvorno kodo ali konfiguracijo v skupni rabi. Za
oddaljene končne točke uporabite HTTPS; razvojni poslušalnik HTTP naj bo vezan na
povratno zanko v napravi, v kateri se izvaja odjemalec.

![Posnetek zaslona starejšega obrazca za strežnik HTTP, ki prikazuje URL, glave in izbirno polje za ID odjemalca OAuth.](../../../../translated_images/sl/config-http.b30537274d2c549a.webp)

Ta starejši obrazec prikazuje polja, specifična za transport, ne pa potrjene podpore
za potek OAuth pri vsakem ponudniku. Shranjevanje poverilnic, registracija OAuth,
osveževanje žetonov in preverjene povezave niso bili preizkušeni.

Pri stdio zahtevane spremenljivke okolja posredujte podrejenemu procesu
namesto da bi skrivnosti vključili v argumente ukaza. Ne predpostavljajte, da se poljubne spremenljivke
iz interaktivne lupine podedujejo. Kalkulator ne potrebuje skrivnosti.
Preverite dovoljenja strežnika tudi, kadar preverjanje pristnosti ni potrebno.

## Združljivost protokola preverite ločeno

Izhodišče je [specifikacija MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
; to pa ni splošna trditev o vsakem gostitelju in zunanji storitvi.

- [Različice](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  vsaka sodobna zahteva vsebuje metapodatke protokola; ni `initialize`
  rokovanja. Strežniki implementirajo `server/discover`, ki ga odjemalci lahko uporabijo za
  ugotavljanje podprtih različic in zmožnosti.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  uporablja zahteve POST, glave z različico in metodo ter ustrezne metapodatke zahteve.
  `tools/call` zahteva tudi `Mcp-Name`. Seje protokola in stari tok SSE GET so
  odstranjeni. Odgovor na zahtevo je še vedno lahko tok SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  lokalni podrejeni proces komunicira prek stdin in stdout. Izbira stdio
  sama po sebi ne izbere sodobnega protokola.

Zastarela možnost transporta **SSE** ni enaka odgovoru SSE na zahtevo
Streamable HTTP. Uporabite jo le, kadar se namerno povezujete z zastarelo
storitvijo prek združljivega odjemalca. Vsako zastarelo povezavo zabeležite kot zastarelo,
ne pa kot dokaz sodobne združljivosti.

Samostojni preizkus kalkulatorja preverja sodobno odkrivanje in klice; ne
dokazuje, katero revizijo je izbrala aplikacija. Za svojo povezavo zabeležite različico gradnje gostitelja,
različico strežnika, transport, opaženo revizijo protokola, argumente orodja
ter rezultat ali napako. Različice SDK-jev in zelena oznaka povezave niso dokaz
dogajanja na žici.

## Odpravljanje težav

| Simptom | Kaj preveriti |
| --- | --- |
| Microsoft Learn ni na seznamu | Dodajte ga kot strežnik HTTP po meri z zgornjim URL-jem; preverite pravilnike organizacije in dostop do omrežja. |
| Kalkulator se ne zažene | Preverite absolutni poti do Pythona in skripta, izbrani transport stdio ter ali so odvisnosti nameščene v tem okolju Python. Znova zaženite ukaz pytest. |
| Preizkus kalkulatorja poteče pri `server/discover` | Preverite različici Pythona in SDK-ja ter ponovite preizkus. Preizkus zažene strežnik z `-u`; če še vedno ne uspe, zabeležite napako, namesto da bi predpostavljali, da povezava deluje. |
| Povezava aplikacije s kalkulatorjem poteče | Preverite, ali je `-u` pred potjo do skripta v argumentih strežnika aplikacije. Če povezava še vedno ne deluje, preverite stanje strežnika in napako. |
| Orodje v klepetu ni na voljo | Preverite stanje strežnika in omogočena orodja v razdelku **Nameščeno**, ter preglejte morebitni poziv za dovoljenje ali napako. Potrdite, da klepet uporablja okolje, v katerem je strežnik na voljo. |
| Odgovor ne vsebuje klica orodja | Izrecno zahtevajte poimenovano orodje in preverite njegov priklic. Odgovora brez uporabe orodja ne obravnavajte kot uspešno povezavo. |
| Deljenje z nič vrne napako | To je pričakovano: vzorec zavrne delitelj, ki je enak nič. Za uspešen rezultat poskusite z deliteljem, ki ni nič. |

Ne izklapljajte preverjanja TLS in ne delite poverilnic, da bi obšli napako.

## Povzetek

Naučili ste se konfigurirati gostovani strežnik HTTP in lokalni strežnik stdio
ter razlikovati med dejanskim priklicem orodja in nepreverjenim odgovorom. Preverjanje pristnosti,
dovoljenja orodij in združljivost protokola obravnavajte kot ločena preverjanja
pri povezovanju lastnih storitev.

Za konec pojasnite, zakaj uspešen rezultat `add` ne dokazuje, da je aplikacija uporabila
protokol `2026-07-28`: enak rezultat bi lahko dala tudi združljiva zastarela povezava.
Ko končate, onemogočite ali odstranite strežnik kalkulatorja v razdelku **Prilagodi** >
**Nameščeno** če ga ne potrebujete več.

Vrnite se na [pregled modula](../README.md#finish-the-journey) in izberite
naslednji projekt ali delite svoje znanje.

## Dodatni viri

- [Prilagodite aplikacijo GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referenca za konfiguracijo repozitorija aplikacije](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Uporablja `.github/github-app.yml` za nastavitve repozitorija aplikacije; ne predpostavljajte, da je to
  konfiguracijska shema strežnika MCP.
- [Strežnik Microsoft Learn MCP](https://learn.microsoft.com/en-us/training/support/mcp)
- [Komunikacijski kanali skupnosti MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->