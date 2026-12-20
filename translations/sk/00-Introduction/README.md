# Úvod do protokolu Model Context Protocol (MCP)

[![Voliteľné video: úvod do protokolu Model Context Protocol](../../../translated_images/sk/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video je voliteľné; táto písomná lekcia obsahuje potrebné informácie.
Video obsahuje automatické titulky v angličtine, ale ich presnosť nebola
overená. Môže opisovať staršiu verziu protokolu.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Asistent s umelou inteligenciou si možno bude musieť pred odpoveďou vyhľadať dokument alebo niečo vypočítať. Ako sa jeho aplikácia pripojí k týmto funkciám bez toho, aby
pre každú z nich vytvárala inú integráciu? MCP poskytuje spoločný spôsob, akým môže aplikácia komunikovať so softvérom, ktorý tieto funkcie ponúka.
MCP poskytuje spoločný spôsob, akým môže aplikácia komunikovať so softvérom, ktorý tieto funkcie ponúka.
MCP poskytuje spoločný spôsob, akým môže aplikácia komunikovať so softvérom, ktorý tieto funkcie ponúka.

**Odhadovaný čas:** 20 – 40 minút na prebratie konceptov, bez času na nastavenie. Na čítanie lekcie ani vypracovanie myšlienkového cvičenia nie je potrebná
inštalácia, účet, kľúč API ani programátorské skúsenosti. Znalosť asistenta s umelou inteligenciou
je užitočná, ale nie nevyhnutná. Voliteľné praktické cvičenie na konci trvá
ďalších 45 – 90 minút, bez času na stiahnutie balíkov.
ďalších 45 – 90 minút, bez času na stiahnutie balíkov.

## Ciele učenia

Po tejto lekcii budete vedieť:

- Vysvetliť, čo MCP prepája a prečo je spoločný protokol užitočný.
- Určiť hostiteľa, klienta, server a model v jednoduchej interakcii.
- Rozlíšiť nástroje, zdroje a výzvy.
- Opísať, akú úlohu majú oprávnenia a schválenie používateľom pri požiadavke na nástroj.

## Čo je Model Context Protocol?

Protokol **Model Context Protocol (MCP)** je **otvorený protokol** na komunikáciu aplikácií s umelou inteligenciou
s údajmi a operáciami. Protokol je **protokol** súbor pravidiel
na výmenu správ. Veľký jazykový model je **veľký jazykový model (LLM)** model natrénovaný
na porozumenie a tvorbu jazyka. Nástroj **nástroj** je operácia, ktorú môže aplikácia
požadovať, napríklad vyhľadávanie alebo výpočet. MCP **server** je program
ponúkajúci nástroje alebo údaje. MCP **klient** je súčasť aplikácie, ktorá
odosiela požiadavky serveru. Rozhranie na programovanie aplikácií (API) je
spôsob, akým môže softvér požiadať o funkčnosť iného komponentu. LLM môže
navrhnúť akciu, no aplikácia rozhoduje, či ju vykoná a aké
výsledky poskytne modelu.

---

## Prečo je spoločný protokol dôležitý

S rastom aplikácií umelej inteligencie môže spoločný protokol uľahčiť vytváranie,
úpravu a opätovné používanie integrácií. MCP pomáha tým, že:

- poskytuje spoločné rozhranie medzi klientmi aplikácií a servermi
- obmedzuje krehké, jednorazové vlastné riešenia
- umožňuje opätovné použitie kompatibilných serverov v rôznych hostiteľských aplikáciách

Sledujte
[oficiálny repozitár MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
a získajte informácie o zmenách protokolu a jeho správe. Otvorený protokol nezaručuje,
že každá implementácia podporuje rovnakú revíziu alebo voliteľné funkcie.

## Ako MCP obmedzuje opakovanú prácu pri integrácii

Bez spoločného protokolu by aplikácia mohla potrebovať samostatnú integráciu
pre každý nástroj alebo zdroj údajov. MCP nahrádza časť tejto opakovanej práce
spoločnými správami. Každý server stále potrebuje vlastnú integráciu so službou,
ktorú sprístupňuje, a dôležitá zostáva aj kompatibilita a údržba.

### Výhody spoločného protokolu

| Výhoda | Opis |
| --- | --- |
| Kompatibilita | Spoločný spôsob komunikácie rôznych aplikácií |
| Konzistentnosť | Spoločné formáty správ |
| Opätovné použitie | Servery možno zdieľať s hostiteľmi, ktorí majú oprávnenie ich používať |
| Rýchlosť vývoja | Zdieľané knižnice obmedzujú opakovanú prácu pri integrácii |

---

## Architektúra MCP

MCP sa riadi **modelom klient-server**, kde:

- **Hostitelia MCP** sú aplikácie, napríklad editor kódu alebo asistent, ktoré koordinujú
  prístup k modelu, interakciu s používateľom a oprávnenia. Hostiteľ môže používať lokálny model
  alebo vzdialeného poskytovateľa modelu.
- **Klienti MCP** sú komponenty protokolu v rámci hostiteľa, ktoré odosielajú požiadavky
  serverom MCP.
- **Servery MCP** ponúkajú nástroje, zdroje, výzvy a ďalšie funkcie protokolu.

### Čo môže server ponúkať

- **Zdroje** – Údaje, ktoré môže klient čítať, napríklad dokument.
- **Výzvy** – Opätovne použiteľné šablóny správ, ktoré pomáhajú používateľom alebo aplikáciám
  usmerňovať model.
- **Nástroje** – Operácie, ktoré môže klient požadovať, napríklad vyhľadávanie alebo výpočet.

Nasledujúce voliteľné podrobnosti protokolu nie sú na cvičenie potrebné:

- **Dodatočný vstup** – Ak server potrebuje na dokončenie operácie ďalšie
  informácie, môže požiadať hostiteľa, aby si ich vyžiadal. Hostiteľ sa môže opýtať
  používateľa, skontrolovať svoje pravidlá a odoslať novú požiadavku so schválenou odpoveďou.
- **Vzorkovanie** – Staršia funkcia, ktorá serveru umožňovala požiadať hostiteľa o použitie jeho
  modelu. Vzorkovanie je zastarané (a jeho používanie sa už neodporúča pri nových
  implementáciách) MCP `2026-07-28`. Nové servery by nemali používať vzorkovanie.
  Server, ktorý potrebuje model, môže použiť samostatné schválené pripojenie k
  službe poskytujúcej model. MCP modely nespúšťa.
- **Korene** – Staršia funkcia na zdieľanie umiestnení v súborovom systéme so serverom.
  Korene sú zastarané (a ich používanie sa už neodporúča pri nových implementáciách) MCP
  `2026-07-28`. Namiesto toho použite vstupy nástrojov, identifikátory zdrojov alebo dôveryhodnú konfiguráciu
  servera.

### Ako prebieha prenos správ

MCP definuje správy aj spôsob ich prenosu:

- **Správy**: MCP používa JSON-RPC 2.0, bežný spôsob, akým si softvér vymieňa
  požiadavky a odpovede.
- **Prenos**: Štandardný vstup a výstup (stdio) umožňuje hostiteľovi komunikovať
  s lokálnym programom. Streamable HTTP sa pripája k serveru cez HTTP; server
  môže bežať na tom istom počítači alebo na inom. Na odosielanie odpovede po častiach
  môže používať udalosti (SSE) hneď po ich pripravení. Starší prenos HTTP+SSE
  je zastaraný (a jeho používanie sa už neodporúča pri nových implementáciách).

Podrobnosti o správach si zatiaľ nemusíte pamätať. V MCP `2026-07-28`, každá
požiadavka obsahuje v metadátach podrobnosti o protokole a klientovi (dodatočné
informácie pripojené k požiadavke). Server môže klientovi oznámiť, ktoré
funkcie podporuje. Ak sa verzie ich protokolu nezhodujú, server
vráti chybu. Aplikácia naďalej zodpovedá za sledovanie vlastného
stavu a rozhodovanie o tom, kto môže vykonať jednotlivé akcie.

---

## Ako funguje požiadavka MCP

Asistent môže napríklad použiť server kalkulačky na zodpovedanie otázky:

1. Používateľ položí otázku hostiteľovi. Hostiteľ skontroluje, aké funkcie server ponúka,
   a prostredníctvom svojho klienta MCP vypíše dostupné nástroje.
2. Model dostane povolený kontext a opisy nástrojov a môže navrhnúť
   volanie nástroja.
3. Hostiteľ skontroluje pravidlá povoľujúce akcie, získa potrebné schválenie
   a odošle volanie cez klienta. Server nezávisle skontroluje,
   či je požiadavka povolená.
4. Server vykoná operáciu a vráti výsledok hostiteľovi. Hostiteľ ho
   môže poskytnúť modelu a potom zobrazí odpoveď používateľovi.

Nasledujúci diagram zobrazuje aj druhý voliteľný server. Hostiteľ
komunikuje so svojím modelom oddelene od klientov MCP.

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

**Textový opis:** Aplikácia komunikuje s modelom umelej inteligencie samostatne. Používa
jedného klienta MCP na komunikáciu s lokálnym serverom kalkulačky a ďalšieho klienta MCP
na komunikáciu so vzdialeným vyhľadávacím serverom. Používateľ odošle otázku aplikácii
a dostane jej odpoveď.

## Vytvorte si server neskôr

Servery MCP umožňujú aplikáciám umelej inteligencie používať viac nástrojov a údajov.

Po lekcii základných konceptov vás úvodné lekcie prevedú
vytvorením servera a klienta. Súprava na vývoj softvéru (SDK) poskytuje
knižnice a príklady na prácu s MCP:

- [SDK pre Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK pre TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK pre Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK# C](https://github.com/modelcontextprotocol/csharp-sdk)

Lekcia [Prvý server](../03-GettingStarted/01-first-server/README.md) je
praktickým východiskom po prebratí základných konceptov. Praktické
[implementácie](../04-PracticalImplementation/README.md) sú
voliteľným zdrojom, ku ktorému sa môžete vrátiť neskôr. Riaďte sa pokynmi jednotlivých lekcií na nastavenie a kompatibilitu; samotná verzia SDK nezaručuje kompatibilitu protokolu.
Riaďte sa pokynmi jednotlivých lekcií na nastavenie a kompatibilitu; samotná verzia SDK nezaručuje kompatibilitu protokolu.

## Príklady využitia MCP

MCP umožňuje aplikáciám umelej inteligencie používať rôzne nástroje a údaje:

| Aplikácia | Opis |
| --- | --- |
| Firemné informácie | Vyhľadávanie informácií v schválených firemných systémoch |
| Viackrokové úlohy | Kombinovanie povolených nástrojov na dokončenie úlohy |
| Aplikácie pre text, obrázky a zvuk | Práca s podporovanými druhmi obsahu |
| Aktuálne údaje | Získavanie najnovších informácií zo zdroja údajov |

### Spoločné rozhranie, nie API modelu

Pri vysvetľovaní spoločného rozhrania je užitočné prirovnanie k USB-C, no má
svoje obmedzenia. MCP štandardizuje komunikáciu medzi klientmi aplikácií a servermi,
nie spôsob, akým jazykový model vytvára odpoveď, ani fungovanie každej služby. Server
stále potrebuje kód na pripojenie k svojmu zdroju údajov a hostiteľ sa stále musí
pripojiť k jazykovému modelu, kontrolovať jeho oprávnenia a podporovať rovnakú verziu MCP
ako jeho servery.

Server môže ponúkať viacero nástrojov. Každý nástroj má názov, opis a
schému vstupu (opis informácií, ktoré očakáva). Kompatibilný
klient môže vypísať nástroje a požiadať server o spustenie jedného z nich. Nástroj je jedna
operácia ponúkaná serverom, nie iné označenie servera.

### Prístup k informáciám

Server môže aplikácii sprístupniť aj informácie. Server môže napríklad
umožniť aplikácii vyhľadávať dokumenty vo firemnej knižnici. Iný
server môže ponúkať nástroje na odosielanie e-mailov alebo aktualizáciu záznamov. Klient môže čítať
dokument ako zdroj alebo požiadať server o spustenie vyhľadávacieho nástroja; zdroje a
nástroje sú odlišné funkcie.

Po nastavení servera a schválení jeho používania môže hostiteľ zistiť, ktoré
funkcie ponúka, a prostredníctvom štandardného formátu vypísať povolené nástroje alebo zdroje.
Stále môže byť potrebná konfigurácia, prihlasovacie údaje, schválenie používateľom alebo podporovaný model.
Vrátené opisy a obsah sú nedôveryhodné údaje, nie
povolenie na obídenie pravidiel hostiteľa.

Nasledujúci diagram znázorňuje aplikáciu, ktorá používa dva servery na prácu s rôznymi
informáciami a operáciami.

### Príklad: aplikácia s dvoma servermi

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

**Textový opis:** Používateľ položí aplikácii otázku. Aplikácia
používa pripojenie k modelu umelej inteligencie a samostatných klientov MCP pre dva
servery. Každý server môže poskytovať informácie a nástroje. Aplikácia
riadi, ktoré výsledky poskytne modelu.

Hostiteľ kombinuje povolené nástroje a údaje z viacerých serverov. MCP servery
automaticky navzájom neprepája. Server sa môže pomocou klienta MCP pripojiť aj
k inému serveru, no vyžaduje si to samostatné nastavenie,
prihlasovacie údaje, oprávnenia a bezpečnostné kontroly.

Kombinovaním serverov sa ich oprávnenia nespájajú. Každému pripojeniu udeľte iba
nevyhnutný prístup. Nikdy neodovzdávajte prístupový token jednej služby (poverovacie údaje, ktoré
preukazujú prístup) k inej službe.

### Voliteľné: dodatočný vstup počas volania nástroja

Tento voliteľný príklad rozvíja vyššie uvedenú funkciu dodatočného vstupu. Ak server
nemôže dokončiť operáciu bez ďalších informácií, požiada o ne hostiteľa.
Hostiteľ rozhodne, či sa opýta používateľa a či je odpoveď povolená.
Potom odošle serveru novú požiadavku. Server vráti
výsledok hostiteľovi, ktorý rozhodne, aké informácie poskytne modelu.

## Praktické výhody a obmedzenia

MCP môže aplikácii pomôcť:

- **Vyhľadávať aktuálne informácie**: Modely môžu používať informácie zo zdrojov, ktoré nie sú súčasťou
  ich tréningových údajov.
- **Používať špecializované operácie**: Modely môžu požiadať nástroje o vykonanie úloh, ktoré samy nedokážu
  vykonať.
- **Používať ďalší kontext**: Získané informácie môžu pomôcť pri odpovedi na otázku,
  no môžu byť neúplné, nesprávne alebo škodlivé a treba ich overiť.
- **Riadiť zdieľané údaje**: Hostiteľ môže obmedziť, ktoré údaje sa dostanú k modelu.
  Samotné MCP nezaručuje súkromie ani nezabráni tomu, aby sa citlivé údaje dostali
  do výziev, protokolov alebo výsledkov nástrojov

## Voliteľné praktické cvičenie: spustenie lokálneho servera kalkulačky

Nižšie uvedené myšlienkové cvičenie nevyžaduje žiadny softvér. Ak si chcete vyskúšať, ako klient MCP
komunikuje so skutočným serverom, spustite test kalkulačky v repozitári pre Python.
Test spustí server ako lokálny proces, overí jeho podporu protokolu
a zavolá jeho nástroje kalkulačky cez štandardný vstup a výstup
(stdio). Nevolá cloudovú službu ani nevyžaduje kľúč API. Zdrojový kód servera
a jeho testy nájdete v
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Požiadavky:** Lokálna kópia tohto repozitára, CPython 3.13.17 a
internetové pripojenie na stiahnutie balíkov. Stiahnite a rozbaľte repozitár
alebo použite existujúcu kópiu. V týchto príkazoch je koreňový priečinok repozitára
priečinok, ktorý obsahuje `03-GettingStarted`; začnite v ňom. Ukážka pripína verziu 2.3.0 súpravy SDK MCP pre Python.
Tieto príkazy vytvoria virtuálne prostredie v priečinku ukážky, takže sa balíky nenainštalujú do systémového Pythonu.
Prostredie nemusíte aktivovať ani server spúšťať sami.
Prostredie nemusíte aktivovať ani server spúšťať sami.

1. Prejdite do priečinka ukážky a skontrolujte, či je Python nainštalovaný. Príkaz na zistenie verzie
   by mal vypísať `Python 3.13.17`.
2. Vytvorte izolované prostredie, nainštalujte závislosti ukážky a testu
   a spustite test.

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

**Bash (macOS a Linux):**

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

**Očakávaný výsledok:** Pytest vypíše `1 passed`. Test potvrdzuje, že
klient zistí podporu MCP na strane servera `2026-07-28`a potom zavolá jeho
nástroje kalkulačky na overenie, či sčítanie, odčítanie, násobenie a
delenie vracajú očakávané výsledky a delenie nulou vyvolá chybu.

**Riešenie problémov:** Ak Python nahlási inú verziu, nainštalujte CPython
3.13.17 a na vytvorenie prostredia použite tento interpret. Ak sa zobrazí
`ModuleNotFoundError` pre `mcp` alebo `pytest`, znova spustite `pip install` príkaz
uvedený vyššie a potom spustite test pomocou Pythonu z toho istého virtuálneho prostredia
spustiteľný súbor. Ak sa priečinok so vzorovými súbormi nedá nájsť, vráťte sa do koreňového priečinka
úložiska a skúste to znova. Neúspešný test obsahuje tvrdenie alebo chybu servera, ktorá si vyžaduje
pozornosť; nepovažujte ho za úspešný výsledok.

## Cvičenie: sledujte priebeh požiadavky

Na toto cvičenie nepotrebujete žiadny softvér ani účet. Predstavte si, že požiadate asistenta
o výpočet `12 + 8`. Jeho hostiteľ má prístup k serveru MCP s kalkulačkou.

1. Určte hostiteľa, klienta, server a model v tomto scenári.
2. Sledujte priebeh požiadavky od používateľovej otázky až po odpoveď. Kto rozhoduje
   o tom, či sa navrhovaný výpočet vykoná?
3. Ak server ponúka aj nástroj na odstránenie súboru, malo by samotné odporúčanie modelu
   oprávňovať vykonanie tejto akcie?

### Overte si, čo ste sa naučili

1. Aplikácia asistenta je **hostiteľom**. Jej MCP **klient** odosiela
   požiadavky kalkulačkovému **serveru**. Jazykový **model** interpretuje
   otázku a môže navrhnúť výpočet.
2. Hostiteľ poskytuje modelu povolené opisy nástrojov. Ak model
   navrhne výpočet, hostiteľ skontroluje pravidlá a prípadne vyžiada potrebné schválenie,
   potom jeho klient odošle požiadavku serveru. Server vráti `20`;
   hostiteľ môže tento výsledok odovzdať modelu a zobraziť odpoveď. V tomto myšlienkovom cvičení sa žiadny server
   v skutočnosti nespustil.
3. Nie. Hostiteľ musí uplatňovať svoje pravidlá a vyžiadať potrebné schválenie; server nezávisle
   uplatňuje riadenie prístupu. Výsledky nástrojov považujte za
   nedôveryhodné údaje, nie za pokyny na obídenie týchto kontrol.

Ak ste si pomýlili klienta a server, vráťte sa k časti [Architektúra MCP](#mcp-architecture)
a prečítajte si textový opis za diagramom. Ak si nie ste istí, ako je to so schvaľovaním, pozrite si
Ako funguje požiadavka MCP [Ako funguje požiadavka MCP](#how-an-mcp-request-works).

## Kľúčové poznatky

Pri používaní MCP si treba zapamätať tieto kľúčové poznatky:

- **MCP** štandardizuje spôsob, akým klienti aplikácií komunikujú so servermi, ktoré
  poskytujú nástroje a údaje; integrácia modelu je samostatná
- Uľahčuje **pridávanie nástrojov a údajov** do aplikácie
- Používa **jednotné správy** na komunikáciu
- Umožňuje aplikáciám **opätovne využívať kompatibilné servery** na ďalšie úlohy

## Ďalšie zdroje

- [Úložisko MCP na GitHube](https://github.com/modelcontextprotocol)

## Pokračujte ďalej

Predchádzajúce: [Prehľad učebného plánu](../README.md) · Nasledujúce:
[Základné pojmy](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->