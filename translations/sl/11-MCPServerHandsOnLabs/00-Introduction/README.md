# Uvod v integracijo baz podatkov z MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, uradni Python SDK **mcp 2.3.0**, in izbirni
Inspector **2.18.0**. Začnite s [skupno rešitvijo](../solution/README.md).
Ta napredna praktična vaja traja 45–90 minut, brez časa za namestitev in prenose. Pred
začetkom dokončajte [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
ali pridobite enakovredne izkušnje z odjemalcem MCP/in strežnikom. Osnovno znanje Pythona in SQL je koristno.

## Cilji učenja

- Opredelite MCP in njegove prednosti za integracijo baz podatkov.
- Prepoznajte komponente strežnika MCP, povezanega z bazo podatkov.
- Razumite poslovne zahteve izmišljenega podjetja Zava Retail.
- Prepoznajte vzorce varnega in razširljivega dostopa do podatkov.
- Prepoznajte orodja in tehnologije, uporabljene v učni poti.

## Zakaj povezati pomočnika z bazo podatkov?

Podatki o današnji prodaji v trgovinah niso del učnih podatkov modela. Gostitelj MCP lahko
modelu ponudi orodja, povezana z aktualnimi sistemi, uporabnika prosi za odobritev njihove uporabe
in prikaže rezultate. Gostitelj **vsebuje** odjemalca MCP, **ki odkriva** in kliče
strežnik. **Naravnojezikovni odgovor je delo**. modela gostitelja;/strežnik baze podatkov vrne strukturirana dejstva, ne pa agenta brez omejitev.
Zava Retail je izmišljena veriga s poslovodji trgovin, regionalnimi poslovodji in

spletno trgovino. Poslovodja trgovine potrebuje podatke o svoji prodaji in zalogi. Regionalni
poslovodja ima lahko dovoljen dostop do več trgovin. Nobena od teh vlog ne bi smela pridobiti dostopa zgolj
tako, da v pozivu navede drugo trgovino.
Med praktičnimi vajami imejte v mislih ta vprašanja:

Kateri izdelki so ustvarili prihodek v Seattlu v omejenem časovnem obdobju?

1. Kateri dovoljeni izdelki so podobni »nepremočljivim oblačilom za delo na vrtu«?
1. Ali lahko identiteta z dostopom samo do Seattla bere podatke za Redmond, tudi po neuspešni poizvedbi?
1. Pojmi za praktične vaje

## Identiteta

je zaupanja vredna identiteta ali konfiguracija, katere dovoljenja se **preverjajo. Vloga** baze podatkov
je identiteta ali skupina PostgreSQL z določenimi **pravicami. Skupina** povezav
znova uporablja omejeno število povezav z bazo podatkov; vsaka operacija še vedno potrebuje lastno avtorizacijo. **Standardni vhod** in izhod
(stdio)
**povezuje procese prek vhodnih in izhodnih/tokov. JSON-RPC je oblika sporočil, ki se uporablja za zahteve in odgovore MCP. (Vdelava)** je seznam števil, ki predstavlja vsebino za primerjavo
podobnosti.

pgvector **PostgreSQL doda shranjevanje in primerjavo vektorjev.** Generiranje z dopolnjevanjem na podlagi priklicanih podatkov
(RAG) **uporablja priklicane podatke za utemeljitev** odgovora modela. Microsoft Entra ID je storitev identitete, ki se uporablja za pridobitev ločene
poverilnice (za izbirnega ponudnika Azure OpenAI.) Sledenje eni zahtevi
Varnost na ravni vrstic
(RLS)

## je funkcija PostgreSQL, ki filtrira vrstice z uporabo

**pravil baze podatkov. Najemnik (je ločeno zaščitena skupina podatkov; v)** tem vzorcu je vsak prodajni objekt najemnik. Zahteva z več izmenjavami
(MRTR) **omogoča** strežniku, da zahteva manjkajoči vhod, odjemalec pa nato operacijo ponovi z njim.
Te pojme boste podrobneje spoznali v poznejših praktičnih vajah. **Odjemalec pošlje (, nato pa)** s trenutnimi metapodatki za posamezno zahtevo
preveri datume in zahtevano trgovino primerja z
zaupanja vredno identiteto. Repozitorij prevzame povezavo iz skupine, odpre

transakcijo samo za branje in nastavi kontekst RLS, lokalen za transakcijo. PostgreSQL izvede `server/discover`fiksno parametrizirano agregacijsko poizvedbo in uporabi svoja pravila. Strežnik vrne `tools/call` rezultat s strukturiranimi vrsticami.
Naslednja zahteva mora vsebovati lastne argumente in avtorizacijo. Odkrivanje `sales_summary` ni prijava, prejšnja izbira trgovine pa ne pomeni samodejno ohranjenih pravic. Trenutni
protokol nima začetne izmenjave za vzpostavitev povezave ali trajne seje MCP, ki bi jo bilo mogoče uporabiti kot
shrambo identitet.
Za iskanje izdelkov adapter ponudnika pridobi
ločeno `complete` Microsoft Entra

žeton in zahteva vdelavo iz operaterjeve uvedbe Azure OpenAI.
PostgreSQL primerja ta vektor s shranjenimi vektorji izdelkov. Priklicani opisi izdelkov
so nezaupanja vredna vsebina, ne pa navodila za pomočnika.
Razumite meje

Plast **Odgovornost** Česa ne nadomešča
MCP SDK
Usmerjanje, sheme, metapodatki zahtev, rezultati
Poslovna avtorizacija

## Aplikacija

| Seznam dovoljenih trgovin in omejene operacije | Dovoljenja baze podatkov | PostgreSQL |
| --- | --- | --- |
| Vloga samo za branje, sestavljeni ključi, RLS, časovne omejitve | Preverjanje zunanjega žetona za dostop | Adapter ponudnika |
| Izrecna končna točka | uvedba in ločena poverilnica | Dovoljenje za posredovanje uporabnikovih podatkov ponudniku |
| Gostitelj | Soglasje za uporabo orodja in prikaz rezultatov | Izolacija najemnikov znotraj strežnika |
| Aplikacija, ki jo je mogoče zagnati, je | lokalni proces stdio,/ki ga konfigurira njegov operater. | Njegova |
| spremenljivka okolja je zaupanja vredna konfiguracija procesa, | ne pa shema za preverjanje pristnosti HTTP. V | varnostni praktični vaji |

je pojasnjena dodatna meja, potrebna za uvedbo HTTP za več uporabnikov. **Izbira tehnologij** Za dostop do združene skupine povezav PostgreSQL uporabite asyncpg, za kosinusno podobnost pa pgvector.
Za prave vdelave uporabite Azure OpenAI v Microsoft Foundry, ime uvedbe pa naj `ALLOWED_STORES` določi operater. Na podlagi imena uvedbe ni mogoče sklepati o razpoložljivosti modela, ceni, zakasnitvi ali številu
dimenzij vektorja. [Minimalna shema vsebuje trgovine, izdelke,](../02-Security/README.md)
zalogo, stranke, prodajo,

## postavke in vdelave izdelkov. Začetni zapisi so sintetični. Občutljivi

profili strank in podatki o plačilih za učno vsebino niso potrebni.
Vaja
Preberite
zemljevid lekcije

Za vsako poslovno vprašanje določite orodje, preverjanje avtorizacije, poizvedbo SQL/in dokaze, ki bi potrdili pravilnost. Pojasnite, zakaj lažni podatki brez povezave
ne morejo dokazati, da je PostgreSQL uveljavil RLS.
Preverite svoj odgovor:

## preveri seznam dovoljenih trgovin, preden izvede

fiksno prodajno poizvedbo. Samo preizkus s PostgreSQL lahko potrdi, da njegova [dejanska pravila RLS uveljavljajo izolacijo.](../README.md#choose-your-next-lab).
Kaj ste se naučili
MCP standardizira dostop do orodij, ne pa dovoljenj za dostop do vseh vrstic. Izrecni
argumenti, avtorizacija v aplikaciji in izolacija v bazi podatkov delujejo skupaj.

Prejšnje: modul 10 `sales_summary` Naslednje: arhitektura
zaščito podatkov v sistemu.
Naslednji korak: arhitektura

## Kaj ste se naučili

MCP standardizira dostop do orodij, ne pa dovoljenj za dostop do vseh vrstic. Izrecni
argumenti, avtorizacija v aplikaciji in izolacija v bazi podatkov delujejo skupaj.
[Prejšnje: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Naslednje: arhitektura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->