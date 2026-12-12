# Úvod do protokolu Model Context Protocol (MCP)

[![Voliteľné video: úvod do protokolu Model Context Protocol](../../../translated_images/sk/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video je voliteľné; táto písomná lekcia obsahuje potrebné informácie.
Video má automatické anglické titulky, ktorých presnosť nebola
overená. Môže opisovať staršiu revíziu protokolu.

Táto lekcia sa venuje [špecifikácii MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Asistent s umelou inteligenciou si možno pred odpoveďou potrebuje vyhľadať dokument alebo vypočítať výsledok. Ako sa jeho aplikácia pripája k týmto funkciám bez toho, aby
pre každú z nich vytvárala samostatnú integráciu? MCP poskytuje spoločný spôsob, ktorým môže aplikácia komunikovať so softvérom, ktorý tieto funkcie ponúka.
MCP poskytuje spoločný spôsob, ktorým môže aplikácia komunikovať so softvérom, ktorý tieto funkcie ponúka.
MCP poskytuje spoločný spôsob, ktorým môže aplikácia komunikovať so softvérom, ktorý tieto funkcie ponúka.

**Odhadovaný čas:** 20–40 minút na preštudovanie konceptov, bez započítania nastavenia. Na prečítanie
lekcie ani na vypracovanie myšlienkového cvičenia nie je potrebná inštalácia, účet, kľúč API ani skúsenosti s programovaním.
Znalosť asistenta s umelou inteligenciou je užitočná, ale nie je nevyhnutná. Voliteľné miestne cvičenie na konci zaberie
ďalších 45–90 minút, bez započítania sťahovania balíkov.
ďalších 45–90 minút, bez započítania sťahovania balíkov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť, čo MCP prepája a prečo je spoločný protokol užitočný.
- Určiť hostiteľa, klienta, server a model v jednoduchej interakcii.
- Rozlišovať medzi nástrojmi, zdrojmi a výzvami.
- Opísať, akú úlohu majú pri požiadavke na nástroj oprávnenia a súhlas používateľa.

## Čo je protokol Model Context Protocol?

Protokol **Model Context Protocol (MCP)** je **otvorený protokol** na prepájanie aplikácií s umelou inteligenciou
s dátami a operáciami. Protokol **protokol** je súbor pravidiel
na výmenu správ. Veľký jazykový model **veľký jazykový model (LLM)** je model trénovaný
na porozumenie a generovanie jazyka. Nástroj **nástroj** je operácia, ktorú môže aplikácia
vyžiadať, napríklad vyhľadávanie alebo výpočet. Server MCP **server** je program
ponúkajúci nástroje alebo údaje. Klient MCP **klient** je súčasť aplikácie, ktorá
posiela požiadavky serveru. Rozhranie na programovanie aplikácií (API) je
spôsob, akým môže softvér požiadať o funkcie iného komponentu. LLM môže
navrhnúť akciu, ale aplikácia rozhoduje, či ju vykoná a aké
výsledky odovzdá modelu.

---

## Prečo je spoločný protokol dôležitý

S rastom aplikácií s umelou inteligenciou môže spoločný protokol uľahčiť vytváranie,
zmenu a opätovné používanie integrácií. MCP pomáha tým, že:

- poskytuje spoločné rozhranie medzi klientmi aplikácií a servermi
- obmedzuje krehké, jednorazové vlastné riešenia
- umožňuje opätovné používanie kompatibilných serverov v rôznych hostiteľských aplikáciách

Sledujte
[oficiálne úložisko MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
a získajte informácie o zmenách protokolu a jeho správe. Otvorený protokol nezaručuje,
že každá implementácia podporuje rovnakú revíziu alebo voliteľné funkcie.

## Ako MCP obmedzuje opakovanú prácu pri integrácii

Bez spoločného protokolu by aplikácia mohla potrebovať samostatnú integráciu
pre každý nástroj alebo zdroj údajov. MCP nahrádza časť tejto opakovanej práce
spoločnými správami. Každý server stále potrebuje vlastnú integráciu so službou,
ktorú sprístupňuje, a na kompatibilite a údržbe stále záleží.

### Výhody spoločného protokolu

| Výhoda | Opis |
| --- | --- |
| Kompatibilita | Spoločný spôsob komunikácie medzi rôznymi aplikáciami |
| Konzistentnosť | Spoločné formáty správ |
| Opätovné použitie | Servery možno zdieľať s hostiteľmi, ktorí majú oprávnenie ich používať |
| Rýchlosť vývoja | Zdieľané knižnice obmedzujú opakovanú prácu pri integrácii |

---

## Architektúra MCP

MCP sa riadi **modelom klient-server**, pričom:

- **Hostitelia MCP** sú aplikácie, napríklad editor kódu alebo asistent, ktoré koordinujú
  prístup k modelu, interakciu s používateľom a oprávnenia. Hostiteľ môže používať miestny model
  alebo vzdialeného poskytovateľa modelu.
- **Klienti MCP** sú komponenty protokolu v rámci hostiteľa, ktoré posielajú požiadavky
  serverom MCP.
- **Servery MCP** ponúkajú nástroje, zdroje, výzvy a ďalšie funkcie protokolu.

### Čo môže server ponúkať

- **Zdroje** – Údaje, ktoré môže klient čítať, napríklad dokument.
- **Výzvy** – Opakovane použiteľné šablóny správ, ktoré používateľom alebo aplikáciám pomáhajú
  usmerňovať model.
- **Nástroje** – Operácie, ktoré si môže klient vyžiadať, napríklad vyhľadávanie alebo výpočet.

Nasledujúce voliteľné podrobnosti protokolu nie sú na cvičenie potrebné:

- **Dodatočný vstup** – Ak server potrebuje na dokončenie operácie ďalšie informácie,
  môže požiadať hostiteľa, aby si ich vyžiadal. Hostiteľ sa môže opýtať používateľa,
  skontrolovať svoje pravidlá a odoslať novú požiadavku so schválenou odpoveďou.
- **Vzorkovanie** – Staršia funkcia, ktorá serveru umožňovala požiadať hostiteľa o použitie jeho
  modelu. Vzorkovanie je zastarané (a pri nových implementáciách sa už
  neodporúča) v MCP `2026-07-28`. Nové servery by nemali používať vzorkovanie.
  Server, ktorý potrebuje model, môže použiť samostatné schválené pripojenie k
  službe poskytujúcej model. MCP nespúšťa modely.
- **Korene** – Staršia funkcia na zdieľanie umiestnení v súborovom systéme so serverom.
  Korene sú zastarané (a pri nových implementáciách sa už neodporúčajú) v MCP
  `2026-07-28`. Namiesto toho použite vstupy nástrojov, identifikátory zdrojov alebo dôveryhodnú konfiguráciu servera
  .

### Ako sa prenášajú správy

MCP definuje správy aj spôsob ich prenosu:

- **Správy**: MCP používa JSON-RPC 2.0, bežný spôsob, akým softvér odosiela
  požiadavky a odpovede.
- **Prenos**: Štandardný vstup a výstup (stdio) umožňuje hostiteľovi komunikovať
  s miestnym programom. Streamable HTTP sa pripája k serveru cez HTTP; server
  môže bežať na tom istom počítači alebo na inom. Môže používať udalosti odosielané serverom
  udalosti (SSE) na odosielanie odpovede po častiach hneď, ako sú pripravené. Starší prenos HTTP+SSE
  je zastaraný (a pri nových implementáciách sa už neodporúča).

Zatiaľ si nemusíte pamätať podrobnosti správ. V MCP `2026-07-28`, každá
požiadavka obsahuje v metadátach informácie o protokole a klientovi (dodatočné
informácie pripojené k požiadavke). Server môže klientovi oznámiť, ktoré
funkcie podporuje. Ak sa ich verzie protokolu nezhodujú, server
vráti chybu. Aplikácia naďalej zodpovedá za sledovanie vlastného
stavu a rozhodovanie o tom, kto môže vykonať jednotlivé akcie.

---

## Ako funguje požiadavka MCP

Asistent môže napríklad použiť server kalkulačky na zodpovedanie otázky:

1. Používateľ položí otázku hostiteľovi. Hostiteľ zistí, ktoré funkcie server ponúka,
   a prostredníctvom klienta MCP vypíše dostupné nástroje.
2. Model dostane povolený kontext a opisy nástrojov a môže navrhnúť
   volanie nástroja.
3. Hostiteľ skontroluje pravidlá pre povolené akcie, získa prípadný potrebný súhlas
   a odošle volanie cez klienta. Server nezávisle skontroluje,
   či je požiadavka povolená.
4. Server vykoná operáciu a vráti výsledok hostiteľovi. Hostiteľ ho
   môže poskytnúť modelu a potom zobrazí odpoveď používateľovi.

Nasledujúci diagram zobrazuje aj voliteľný druhý server. Hostiteľ
komunikuje s modelom oddelene od svojich klientov MCP.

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
jedného klienta MCP na komunikáciu s miestnym serverom kalkulačky a ďalšieho klienta MCP
na komunikáciu so vzdialeným vyhľadávacím serverom. Používateľ pošle otázku aplikácii
a dostane jej odpoveď.

## Neskôr vytvorte server

Servery MCP umožňujú aplikáciám s umelou inteligenciou používať viac nástrojov a údajov.

Lekcie pre začiatočníkov vás po lekcii so základnými konceptmi prevedú
vytvorením servera a klienta. Súprava na vývoj softvéru (SDK) poskytuje
knižnice a príklady na prácu s MCP:

- [SDK pre Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK pre TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK pre Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK pre# C](https://github.com/modelcontextprotocol/csharp-sdk)

Lekcia [Prvý server](../03-GettingStarted/01-first-server/README.md) je
praktickým východiskovým bodom po zvládnutí základných konceptov. Neskoršiu referenciu predstavujú
[praktické implementácie](../04-PracticalImplementation/README.md) .
Pri každej lekcii sa riaďte pokynmi na nastavenie a kompatibilitu; samotná verzia SDK nezaručuje kompatibilitu protokolu.
Pri každej lekcii sa riaďte pokynmi na nastavenie a kompatibilitu; samotná verzia SDK nezaručuje kompatibilitu protokolu.

## Príklady použitia MCP

MCP umožňuje aplikáciám s umelou inteligenciou používať rôzne nástroje a údaje:

| Aplikácia | Opis |
| --- | --- |
| Firemné informácie | Vyhľadávanie informácií v schválených firemných systémoch |
| Viackrokové úlohy | Kombinovanie povolených nástrojov na dokončenie úlohy |
| Aplikácie s textom, obrázkami a zvukom | Práca s podporovanými typmi obsahu |
| Aktuálne údaje | Získavanie najnovších informácií zo zdroja údajov |

### Spoločné rozhranie, nie API modelu

Pri vysvetľovaní spoločného rozhrania je užitočné prirovnanie k USB-C, má však
svoje obmedzenia. MCP štandardizuje komunikáciu medzi klientmi aplikácií a servermi,
nie spôsob, akým jazykový model vytvára odpoveď, ani fungovanie každej služby. Server
stále potrebuje kód na pripojenie k svojmu zdroju údajov a hostiteľ sa stále musí
pripojiť k jazykovému modelu, skontrolovať jeho oprávnenia a podporovať rovnakú verziu MCP
ako jeho servery.

Server môže ponúkať viacero nástrojov. Každý nástroj má názov, opis a
schému vstupu (opis očakávaných informácií). Kompatibilný
klient môže vypísať nástroje a požiadať server o spustenie jedného z nich. Nástroj je jedna
operácia ponúkaná serverom, nie iný názov pre server.

### Prístup k informáciám

Server môže aplikácii sprístupniť aj informácie. Server môže napríklad
umožniť aplikácii vyhľadávať dokumenty vo firemnej knižnici. Iný
server môže ponúkať nástroje na odosielanie e-mailov alebo aktualizáciu záznamov. Klient môže čítať
dokument ako zdroj alebo požiadať server o spustenie vyhľadávacieho nástroja; zdroje a
nástroje sú odlišné funkcie.

Po nastavení servera a schválení jeho používania môže hostiteľ zistiť, ktoré
funkcie ponúka, a prostredníctvom štandardného formátu vypísať povolené nástroje alebo zdroje.
Stále môže byť potrebná konfigurácia, prihlasovacie údaje, súhlas používateľa alebo podporovaný model.
Vrátené opisy a obsah sú nedôveryhodné údaje, nie
oprávnenie obchádzať pravidlá hostiteľa.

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
určuje, ktoré výsledky poskytne modelu.

Hostiteľ kombinuje povolené nástroje a údaje z viacerých serverov. MCP servery
automaticky neprepája. Server môže na pripojenie k inému serveru použiť aj klienta MCP,
vyžaduje si to však samostatné nastavenie,
prihlasovacie údaje, oprávnenia a bezpečnostné kontroly.

Kombinovanie serverov neznamená kombinovanie ich oprávnení. Každému pripojeniu poskytnite iba
potrebný prístup. Nikdy neposielajte prístupový token jednej služby (údaj, ktorý
preukazuje oprávnenie na prístup) k inej službe.

### Voliteľné: dodatočný vstup počas volania nástroja

Tento voliteľný príklad rozširuje vyššie uvedenú funkciu dodatočného vstupu. Ak server
nedokáže dokončiť operáciu bez ďalších informácií, požiada o ne hostiteľa.
Hostiteľ rozhodne, či sa opýta používateľa a či je odpoveď
povolená. Potom odošle serveru novú požiadavku. Server vráti
výsledok hostiteľovi, ktorý rozhodne, ktoré informácie poskytne modelu.

## Praktické výhody a obmedzenia

MCP môže aplikácii pomôcť:

- **Získavať aktuálne informácie**: Modely môžu používať informácie zo zdroja, ktorý presahuje
  ich tréningové údaje.
- **Používať špecializované operácie**: Modely môžu požiadať nástroje o vykonanie úloh, ktoré samy nedokážu
  vykonať.
- **Používať ďalší kontext**: Získané informácie môžu pomôcť pri odpovedi na otázku,
  môžu však byť neúplné, nesprávne alebo škodlivé a treba ich overiť.
- **Kontrolovať zdieľané údaje**: Hostiteľ môže obmedziť, ktoré údaje sa dostanú k modelu.
  Samotné MCP nezaručuje súkromie ani nezabraňuje tomu, aby sa citlivé údaje dostali do
  výziev, záznamov alebo výsledkov nástrojov

## Voliteľné praktické cvičenie: spustenie miestneho servera kalkulačky

Nižšie uvedené myšlienkové cvičenie nevyžaduje žiadny softvér. Ak si chcete pozrieť, ako klient MCP
komunikuje so skutočným serverom, spustite test kalkulačky v Pythone z úložiska.
Test spustí server ako miestny proces, skontroluje jeho podporu protokolu
a zavolá jeho nástroje kalkulačky cez štandardný vstup a výstup
(stdio). Nevolá cloudovú službu a nevyžaduje kľúč API. Zdrojový kód servera
a jeho testy sa nachádzajú v
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Požiadavky:** Miestna kópia tohto úložiska, CPython 3.13.17 a
pripojenie na internet na stiahnutie balíkov. Stiahnite a rozbaľte úložisko
alebo použite existujúcu kópiu. V týchto príkazoch je koreňovým priečinkom úložiska
priečinok obsahujúci `03-GettingStarted`; začnite v ňom. Ukážka pripína verziu Python
MCP SDK na 2.3.0. Tieto príkazy vytvoria virtuálne prostredie v priečinku
ukážky, takže sa balíky nenainštalujú do systémového Pythonu. Prostredie
nemusíte aktivovať ani spúšťať server sami.

1. Prejdite do priečinka ukážky a skontrolujte, či je Python nainštalovaný. Príkaz
   na zistenie verzie by mal vypísať `Python 3.13.17`.
2. Vytvorte izolované prostredie, nainštalujte ukážku a závislosti na testovanie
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
klient zistí podporu MCP na strane servera `2026-07-28`, a potom zavolá
nástroje kalkulačky na overenie, že sčítanie, odčítanie, násobenie a
delenie vracajú očakávané výsledky a delenie nulou vráti chybu.

**Riešenie problémov:** Ak Python hlási inú verziu, nainštalujte CPython
3.13.17 a na vytvorenie prostredia použite tento interpret. Ak sa zobrazí
`ModuleNotFoundError` for `mcp` alebo `pytest`, spustite znova `pip install` príkaz
uvedený vyššie a potom spustite test pomocou spustiteľného súboru Python z toho istého virtuálneho prostredia.
Ak sa priečinok so vzorkou nedá nájsť, vráťte sa do koreňového priečinka úložiska
a skúste to znova. Neúspešný test obsahuje tvrdenie alebo chybu servera, ktorá si vyžaduje
pozornosť; nepovažujte ho za úspešný výsledok.

## Cvičenie: sledujte priebeh požiadavky

Na toto cvičenie nie je potrebný žiadny softvér ani účet. Predstavte si, že požiadate asistenta
o výpočet `12 + 8`. Jeho hostiteľ má prístup k serveru MCP s kalkulačkou.

1. Určite hostiteľa, klienta, server a model v tomto scenári.
2. Sledujte požiadavku od otázky používateľa až po odpoveď. Kto rozhoduje o tom,
   či sa navrhnutý výpočet vykoná?
3. Ak server ponúka aj nástroj na odstránenie súboru, mala by samotná
   sugescia modelu oprávňovať na vykonanie tejto akcie?

### Overte si, čo ste sa naučili

1. Aplikácia asistenta je **hostiteľ**. Jej klient MCP **klient** odosiela
   požiadavky na kalkulačkový **server**. Jazykový **model** interpretuje
   otázku a môže navrhnúť výpočet.
2. Hostiteľ poskytuje modelu opisy povolených nástrojov. Ak model
   navrhne výpočet, hostiteľ skontroluje pravidlá a prípadne vyžiada potrebné schválenie,
   a potom jeho klient odošle požiadavku serveru. Server vráti `20`;
   výsledok, ktorý môže hostiteľ odovzdať modelu a zobraziť odpoveď. V tomto myšlienkovom cvičení sa v skutočnosti nespustil žiadny server.
   nebol skutočne spustený v tomto myšlienkovom cvičení.
3. Nie. Hostiteľ musí vynucovať svoje pravidlá a získať potrebné schválenie;
   server nezávisle vynucuje riadenie prístupu. S výsledkami nástrojov zaobchádzajte ako s
   nedôveryhodnými údajmi, nie ako s pokynmi na obídenie týchto kontrol.

Ak ste si pomýlili klienta a server, znovu si prejdite [architektúru MCP](#mcp-architecture)
a prečítajte si textový opis po diagrame. Ak si nie ste istí, ako je to so
schválením, pozrite si časť [Ako funguje požiadavka MCP](#how-an-mcp-request-works).

## Kľúčové poznatky

Toto sú kľúčové poznatky o používaní MCP:

- **MCP** štandardizuje spôsob, akým klienti aplikácií komunikujú so servermi, ktoré
  ponúkajú nástroje a údaje; integrácia modelu je samostatná
- Uľahčuje **pridávanie nástrojov a údajov** do aplikácie
- Používa **konzistentné správy** na komunikáciu
- Umožňuje aplikáciám **opakovane používať kompatibilné servery** na ďalšie úlohy

## Ďalšie zdroje

- [Úložisko MCP na GitHube](https://github.com/modelcontextprotocol)

## Pokračujte ďalej

Predchádzajúce: [Prehľad učebných materiálov](../README.md) · Nasledujúce:
[Základné koncepty](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->