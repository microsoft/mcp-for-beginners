# Uvod v protokol Model Context Protocol (MCP)

[![Neobvezni video: uvod v protokol Model Context Protocol](../../../translated_images/sl/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video je neobvezen; ta pisna lekcija vsebuje informacije, ki jih potrebujete.
Video ima samodejne podnapise v angleščini, vendar njihova točnost ni bila
preverjena. Morda opisujejo starejšo različico protokola.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Asistent UI bo morda moral poiskati dokument ali izračunati rezultat, preden
odgovori. Kako se lahko njegova aplikacija poveže s temi funkcijami, ne da bi
za vsako od njih izdelali drugačno integracijo? MCP aplikacijam ponuja skupen
način komuniciranja s programsko opremo, ki ponuja te funkcije.

**Ocenjeni čas:** 20–40 minut za razumevanje konceptov, brez časa za namestitev. Za branje lekcije
ali izvedbo miselne vaje ne potrebujete namestitve, računa, ključa API ali
programerskih izkušenj. Poznavanje asistenta UI je koristno, ni pa obvezno.
Neobvezna praktična vaja na koncu traja dodatnih
45–90 minut, brez časa za prenos paketov.

## Učni cilji

Po tej lekciji boste znali:

- Pojasniti, kaj MCP povezuje in zakaj je skupen protokol koristen.
- Prepoznati gostitelja, odjemalca, strežnik in model v preprosti interakciji.
- Razlikovati med orodji, viri in pozivi.
- Opisati, kakšno vlogo imajo dovoljenja in odobritev uporabnika pri zahtevi za uporabo orodja.

## Kaj je protokol Model Context Protocol?

Protokol **Model Context Protocol (MCP)** je **odprt protokol** za povezovanje aplikacij UI z podatki in operacijami. Aplikacija
se povezuje s podatki in operacijami. Protokol je **protokol** nabor pravil
za izmenjavo sporočil. Veliki **jezikovni model (LLM)** je model, naučen
razumeti in ustvarjati jezik. Orodje **orodje** je operacija, ki jo aplikacija
lahko zahteva, na primer iskanje ali izračun. Strežnik MCP **strežnik** je program,
ki ponuja orodja ali podatke. Odjemalec MCP **odjemalec** je del aplikacije, ki
pošilja zahteve strežniku. Vmesnik za programiranje aplikacij (API) je
način, s katerim programska oprema zahteva funkcionalnost druge komponente. LLM lahko
predlaga dejanje, vendar aplikacija odloči, ali ga bo izvedla in katere
rezultate bo posredovala modelu.

---

## Zakaj je skupen protokol pomemben

Z rastjo aplikacij UI lahko skupen protokol olajša
izdelavo, spreminjanje in ponovno uporabo integracij. MCP pomaga tako, da:

- zagotavlja skupen vmesnik med odjemalci aplikacij in strežniki
- zmanjšuje krhke, enkratne rešitve po meri
- omogoča ponovno uporabo združljivih strežnikov v različnih gostiteljskih aplikacijah

Spremljajte
[uradni repozitorij MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
za informacije o spremembah protokola in upravljanju. Odprt protokol ne zagotavlja,
da vsaka implementacija podpira isto različico ali neobvezne funkcije.

## Kako MCP zmanjša ponavljajoče se delo pri integraciji

Brez skupnega protokola bi aplikacija morda potrebovala ločeno integracijo
za vsako orodje ali vir podatkov. MCP del tega ponavljajočega se dela nadomesti s
skupnimi sporočili. Vsak strežnik še vedno potrebuje lastno integracijo s storitvijo,
ki jo ponuja; pomembna sta tudi združljivost in vzdrževanje.

### Prednosti skupnega protokola

| Prednost | Opis |
| --- | --- |
| Združljivost | Skupen način komuniciranja različnih aplikacij |
| Doslednost | Skupne oblike sporočil |
| Ponovna uporaba | Strežnike je mogoče deliti z gostitelji, ki jih smejo uporabljati |
| Hitrost razvoja | Skupne knjižnice zmanjšajo ponavljajoče se delo pri integraciji |

---

## Arhitektura MCP

MCP sledi **modelu odjemalec–strežnik,**, v katerem:

- **Gostitelji MCP** so aplikacije, na primer urejevalnik kode ali asistent, ki usklajujejo
  dostop do modela, interakcijo z uporabnikom in dovoljenja. Gostitelj lahko uporablja lokalni model
  ali oddaljenega ponudnika modela.
- **Odjemalci MCP** so komponente protokola znotraj gostitelja, ki pošiljajo zahteve
  strežnikom MCP.
- **Strežniki MCP** ponujajo orodja, vire, pozive in druge funkcije protokola.

### Kaj lahko ponuja strežnik

- **Viri** – Podatki, ki jih odjemalec lahko bere, na primer dokument.
- **Pozivi** – Predloge sporočil za večkratno uporabo, ki uporabnikom ali aplikacijam pomagajo
  usmerjati model.
- **Orodja** – Operacije, ki jih lahko zahteva odjemalec, na primer iskanje ali izračun.

Naslednje neobvezne podrobnosti protokola za vajo niso potrebne:

- **Dodatni vnos** – Če strežnik za dokončanje operacije potrebuje
  več informacij, lahko gostitelja prosi, naj jih pridobi. Gostitelj lahko vpraša
  uporabnika, preveri svoja pravila in pošlje novo zahtevo z odobrenim odgovorom.
- **Vzorčenje** – Starejša funkcija, ki je strežniku omogočala, da gostitelja prosi za uporabo
  njegovega modela. Vzorčenje je opuščeno (in se ne priporoča več za nove
  implementacije) v MCP `2026-07-28`. Novi strežniki naj ne uporabljajo vzorčenja.
  Strežnik, ki potrebuje model, lahko uporabi ločeno, odobreno povezavo do
  storitve, ki zagotavlja model. MCP ne poganja modelov.
- **Koreniki** – Starejša funkcija za deljenje lokacij datotečnega sistema s strežnikom.
  Koreniki so opuščeni (in se v MCP ne priporočajo več za nove implementacije) v MCP
  `2026-07-28`. Namesto tega uporabite vnose orodij, identifikatorje virov ali zaupanja vredno konfiguracijo
  strežnika.

### Kako potujejo sporočila

MCP določa tako sporočila kot tudi način njihovega prenosa:

- **Sporočila**: MCP uporablja JSON-RPC 2.0, običajen način pošiljanja
  zahtev in odgovorov med programi.
- **Prenos**: Standardni vhod in izhod (stdio) omogočata gostitelju komunikacijo
  z lokalnim programom. HTTP s pretočnim prenosom poveže gostitelja s strežnikom prek HTTP;
  strežnik se lahko izvaja na istem ali drugem računalniku. Za pošiljanje odgovorov po delih, ko so pripravljeni, lahko uporablja
  dogodke (SSE) starejši prenos HTTP+SSE pa je opuščen
  in se ne priporoča več za nove implementacije (za nove implementacije).

Podrobnosti o sporočilih si za zdaj ni treba zapomniti. V MCP `2026-07-28`, vsaka
zahteva v metapodatkih vsebuje podatke o protokolu in odjemalcu (dodatne
informacije, priložene zahtevi). Strežnik lahko odjemalcu sporoči, katere
funkcije podpira. Če se njuni različici protokola ne ujemata, strežnik
vrne napako. Aplikacija je še vedno odgovorna za spremljanje lastnega
stanja in odločanje o tem, kdo lahko izvede posamezno dejanje.

---

## Kako deluje zahteva MCP

Asistent bi lahko na primer uporabil strežnik kalkulatorja za odgovor na vprašanje:

1. Uporabnik zastavi vprašanje gostitelju. Gostitelj preveri, katere funkcije strežnik
   ponuja, in prek odjemalca MCP pridobi seznam razpoložljivih orodij.
2. Model prejme dovoljeni kontekst in opise orodij ter lahko predlaga
   klic orodja.
3. Gostitelj preveri svoja pravila za dovoljena dejanja, pridobi morebitno zahtevano odobritev
   in prek odjemalca pošlje klic. Strežnik neodvisno preveri,
   ali je zahteva dovoljena.
4. Strežnik izvede operacijo in vrne rezultat gostitelju. Gostitelj ga
   lahko posreduje modelu, nato pa uporabniku prikaže odgovor.

Naslednji diagram prikazuje tudi drug, neobvezen strežnik. Gostitelj
komunicira s svojim modelom ločeno od odjemalcev MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Besedilni opis:** Aplikacija komunicira z modelom UI ločeno. Uporablja
enega odjemalca MCP za komunikacijo z lokalnim strežnikom kalkulatorja in drugega odjemalca MCP
za komunikacijo z oddaljenim strežnikom za iskanje. Uporabnik pošlje vprašanje aplikaciji
in prejme njen odgovor.

## Pozneje izdelajte strežnik

Strežniki MCP aplikacijam UI omogočajo uporabo več orodij in podatkov.

Po lekciji o osnovnih konceptih vas uvodne lekcije vodijo skozi
izdelavo strežnika in odjemalca. Komplet za razvoj programske opreme (SDK) zagotavlja
knjižnice in primere za delo z MCP:

- [SDK za Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK za TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK za Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK za C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lekcija o [prvem strežniku](../03-GettingStarted/01-first-server/README.md) je
praktično izhodišče po lekciji o osnovnih konceptih. Praktične
[implementacije](../04-PracticalImplementation/README.md) so
neobvezna poznejša referenca. Upoštevajte navodila posamezne lekcije za namestitev in združljivost;
sama različica SDK-ja ne zagotavlja združljivosti s protokolom.

## Primeri uporabe MCP

MCP aplikacijam UI omogoča uporabo različnih orodij in podatkov:

| Aplikacija | Opis |
| --- | --- |
| Poslovni podatki | Iskanje informacij v odobrenih poslovnih sistemih |
| Večstopenjska opravila | Združevanje dovoljenih orodij za izvedbo opravila |
| Aplikacije za besedilo, slike in zvok | Delo s podprtimi vrstami vsebine |
| Aktualni podatki | Pridobivanje najnovejših informacij iz vira podatkov |

### Skupen vmesnik, ne API za modele

Primerjava z USB-C je uporabna za razumevanje skupnega vmesnika, vendar ima
svoje omejitve. MCP standardizira komunikacijo med odjemalci aplikacij in strežniki,
ne pa načina, kako jezikovni model ustvari odgovor ali kako deluje vsaka storitev. Strežnik
še vedno potrebuje kodo za povezavo z virom podatkov, gostitelj pa se mora
povezati z jezikovnim modelom, preverjati dovoljenja in podpirati isto različico MCP
kot njegovi strežniki.

Strežnik lahko ponuja več orodij. Vsako orodje ima ime, opis in
shemo vnosa (opis pričakovanih informacij). Združljiv
odjemalec lahko prikaže seznam orodij in zahteva, da strežnik zažene eno od njih. Orodje je ena
operacija, ki jo ponuja strežnik, in ne drugo ime za strežnik.

### Dostop do informacij

Strežnik lahko aplikaciji omogoči tudi dostop do informacij. Strežnik bi lahko na primer
aplikaciji omogočil iskanje dokumentov v knjižnici podjetja. Drug
strežnik bi lahko ponujal orodja za pošiljanje e-pošte ali posodabljanje zapisov. Odjemalec lahko prebere
dokument kot vir ali zahteva, da strežnik zažene orodje za iskanje; viri in
orodja so različni funkciji.

Ko je strežnik nastavljen in odobren za uporabo, lahko gostitelj preveri, katere
funkcije ponuja, ter v standardni obliki prikaže seznam dovoljenih orodij ali virov.
Še vedno so lahko potrebni konfiguracija, podatki za prijavo, odobritev uporabnika ali podprt model.
Vrnjeni opisi in vsebina so nezaupanja vredni podatki, ne pa
dovoljenje za razveljavitev pravil gostitelja.

Naslednji diagram prikazuje aplikacijo, ki uporablja dva strežnika za različne
informacije in operacije.

### Primer: aplikacija z dvema strežnikoma

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Besedilni opis:** Uporabnik zastavi vprašanje aplikaciji. Aplikacija
uporablja povezavo z modelom za model UI in ločene odjemalce MCP za dva
strežnika. Vsak strežnik lahko zagotavlja informacije in orodja. Aplikacija
nadzira, katere rezultate bo posredovala modelu.

Gostitelj združuje dovoljena orodja in podatke iz več strežnikov. MCP ne
povezuje strežnikov med seboj samodejno. Strežnik lahko za povezavo z drugim strežnikom uporablja tudi odjemalca MCP,
vendar je za to potrebna ločena nastavitev,
podatki za prijavo, dovoljenja in varnostni pregledi.

Združevanje strežnikov ne združi njihovih dovoljenj. Vsaki povezavi dodelite samo
potreben dostop. Žetona za dostop do ene storitve nikoli ne posredujte (poverilnice, ki
dokazuje dostop) do druge storitve.

### Neobvezno: dodatni vnos med klicem orodja

Ta neobvezni primer podrobneje obravnava zgoraj opisano funkcijo dodatnega vnosa. Če
strežnik ne more dokončati operacije brez dodatnih informacij, zanje zaprosi gostitelja.
Gostitelj se odloči, ali bo vprašal uporabnika in ali je odgovor dovoljen.
Nato strežniku pošlje novo zahtevo. Strežnik vrne rezultat gostitelju,
ki odloči, katere informacije bo posredoval modelu.

## Praktične prednosti in omejitve

MCP lahko aplikaciji pomaga:

- **Poiskati aktualne informacije**: Modeli lahko uporabijo informacije iz vira, ki ni del
  njihovih učnih podatkov.
- **Uporabiti specializirane operacije**: Modeli lahko zahtevajo od orodij, naj opravijo naloge, ki jih sami ne morejo
  izvesti.
- **Uporabiti dodaten kontekst**: Pridobljene informacije lahko pomagajo pri odgovoru na vprašanje,
  vendar so lahko nepopolne, napačne ali zlonamerne, zato jih je treba preveriti.
- **Nadzirati posredovane podatke**: Gostitelj lahko omeji, kateri podatki pridejo do modela.
  MCP sam po sebi ne zagotavlja zasebnosti ali preprečuje, da bi občutljivi podatki prišli v
  pozive, dnevnike ali rezultate orodij

## Neobvezna praktična vaja: zaženite lokalni strežnik kalkulatorja

Spodnja miselna vaja ne zahteva programske opreme. Če si želite ogledati, kako odjemalec MCP
komunicira z dejanskim strežnikom, zaženite test kalkulatorja v Pythonu iz repozitorija.
Test zažene strežnik kot lokalni proces, preveri njegovo podporo protokolu
in prek standardnega vhoda in izhoda pokliče njegova orodja kalkulatorja
(stdio). Ne kliče storitve v oblaku in ne zahteva ključa API. Izvorna koda strežnika
in njegovi testi so v
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Zahteve:** Lokalna kopija tega repozitorija, CPython 3.13.17 in
internetna povezava za prenos paketov. Prenesite in razširite repozitorij
ali uporabite obstoječo kopijo. V teh ukazih je korenska mapa repozitorija
mapa, ki vsebuje `03-GettingStarted`; začnite v njej. Vzorčni primer določa različico Python
SDK MCP 2.3.0. Ti ukazi ustvarijo navidezno okolje v vzorčni mapi, zato
se paketi ne namestijo v sistemski Python. Okolja
vam ni treba aktivirati ali strežnika zagnati ročno.

1. Odprite vzorčno mapo in preverite, ali je Python nameščen. Ukaz za različico
   bi moral izpisati `Python 3.13.17`.
2. Ustvarite ločeno okolje, namestite vzorčni primer in odvisnosti za testiranje
   ter zaženite test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS in Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Pričakovani rezultat:** Pytest izpiše `1 passed`. Test potrdi, da
odjemalec odkrije podporo strežnika za MCP `2026-07-28`, nato pa pokliče
kalkulatorska orodja za preverjanje, ali seštevanje, odštevanje, množenje in
deljenje vrnejo pričakovane rezultate, deljenje z nič pa napako.

**Odpravljanje težav:** Če Python sporoči drugo različico, namestite CPython
3.13.17 in uporabite ta interpreter za ustvarjanje okolja. Če vidite
`ModuleNotFoundError` za `mcp` ali `pytest`, znova zaženite `pip install` ukaz
zgoraj, nato pa zaženite test z izvršno datoteko Python iz istega navideznega okolja. Če vzorčne mape ne najdete, se vrnite v korensko mapo
repozitorija
in poskusite znova. Neuspešen test vključuje trditev ali napako strežnika, ki ji je treba
posvetiti pozornost; ne obravnavajte ga kot uspešen rezultat.

## Vaja: sledenje zahtevi

Za to vajo ne potrebujete programske opreme ali računa. Predstavljajte si, da prosite pomočnika,
naj izračuna `12 + 8`. Njegov gostitelj ima dostop do strežnika MCP s kalkulatorjem.

1. V tem scenariju določite gostitelja, odjemalca, strežnik in model.
2. Sledite zahtevi od uporabnikovega vprašanja do odgovora. Kdo odloči,
   ali se predlagani izračun izvede?
3. Če strežnik ponuja tudi orodje za brisanje datoteke, ali bi moral že sam predlog modela
   odobriti to dejanje?

### Preverite svoje razumevanje

1. Aplikacija pomočnika je **gostitelj**. Njegov odjemalec MCP **pošilja** zahteve
   kalkulatorskemu **strežniku**. Jezikovni **model** interpretira
   vprašanje in lahko predlaga izračun.
2. Gostitelj modelu posreduje opise dovoljenih orodij. Če model
   predlaga izračun, gostitelj preveri pravilnike in pridobi vsa potrebna dovoljenja,
   nato njegov odjemalec pošlje zahtevo strežniku. Strežnik vrne `20`;
   gostitelj lahko ta rezultat posreduje modelu in prikaže odgovor. V tej miselni vaji noben strežnik ni bil
   dejansko zagnan.
3. Ne. Gostitelj mora uveljavljati svoje pravilnike in pridobiti vsa potrebna dovoljenja;
   strežnik pa neodvisno uveljavlja nadzor dostopa. Rezultate orodij obravnavajte kot
   nezaupanja vredne podatke, ne kot navodila za izogibanje tem preverjanjem.

Če ste zamenjali odjemalca in strežnik, znova preglejte [arhitekturo MCP](#mcp-architecture)
in preberite besedilni opis za diagramom. Če niste prepričani glede
odobritve, preglejte razdelek [Kako deluje zahteva MCP](#how-an-mcp-request-works).

## Ključne ugotovitve

Ključne ugotovitve pri uporabi MCP so:

- **MCP** standardizira način, kako odjemalci aplikacij komunicirajo s strežniki, ki
  ponujajo orodja in podatke; integracija modela je ločena
- Olajša **dodajanje orodij in podatkov** v aplikacijo
- Uporablja **dosledna sporočila** za komunikacijo
- Aplikacijam omogoča **ponovno uporabo združljivih strežnikov** za več opravil

## Dodatni viri

- [Repozitorij MCP na GitHubu](https://github.com/modelcontextprotocol)

## Nadaljujte pot

Prejšnje: [Pregled učnega načrta](../README.md) · Naslednje:
[Temeljni koncepti](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->