# Úvod do Model Context Protocolu (MCP)

[![Volitelné video: úvod do Model Context Protocolu](../../../translated_images/cs/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video je volitelné; tato písemná lekce obsahuje potřebné informace.
Video má automatické anglické titulky, jejichž přesnost nebyla
ověřena. Mohou popisovat starší revizi protokolu.

Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI asistent může před odpovědí potřebovat vyhledat dokument nebo vypočítat výsledek. Jak může jeho aplikace využívat tyto funkce, aniž by
pro každou z nich vytvářela samostatnou integraci? MCP poskytuje společný způsob, jakým může aplikace komunikovat se softwarem, který tyto funkce nabízí.
MCP poskytuje společný způsob, jakým může aplikace komunikovat se softwarem, který tyto funkce nabízí.
MCP poskytuje společný způsob, jakým může aplikace komunikovat se softwarem, který tyto funkce nabízí.

**Odhadovaná doba:** 20–40 minut na probrání pojmů, bez započítání přípravy. K přečtení lekce ani k vypracování cvičení k zamyšlení není potřeba
nic instalovat, mít účet či klíč API ani zkušenosti s programováním.
Znalost práce s AI asistentem je užitečná, ale není nutná. Volitelné praktické cvičení na konci zabere
dalších 45–90 minut, bez započítání stahování balíčků.
dalších 45–90 minut, bez započítání stahování balíčků.

## Cíle výuky

Po absolvování této lekce budete umět:

- Vysvětlit, co MCP propojuje a proč je užitečný společný protokol.
- Určit hostitele, klienta, server a model v jednoduché interakci.
- Rozlišovat nástroje, zdroje a výzvy.
- Popsat, jakou roli mají oprávnění a schválení uživatele při požadavku na nástroj.

## Co je Model Context Protocol?

Protokol **Model Context Protocol (MCP)** je **otevřený protokol,** jehož prostřednictvím se aplikace s umělou inteligencí
propojují s daty a operacemi. Protokol je **protokol** soubor pravidel
pro výměnu zpráv. Velký jazykový model je **velký jazykový model (LLM)** je model trénovaný
k porozumění jazyku a jeho generování. Nástroj **nástroj** je operace, kterou může aplikace
vyžádat, například vyhledávání nebo výpočet. MCP **server** je program,
který nabízí nástroje nebo data. MCP **klient** je součást aplikace, která
odesílá požadavky serveru. Rozhraní pro programování aplikací (API) je
způsob, jak může software požádat jinou komponentu o funkčnost. LLM může navrhnout akci, ale aplikace rozhoduje, zda ji provede a jaké
výsledky modelu předá.
výsledky modelu předá.

---

## Proč je společný protokol důležitý

S růstem AI aplikací může společný protokol usnadnit vytváření,
změny a opakované používání integrací. MCP k tomu přispívá tím, že:

- poskytuje společné rozhraní mezi klienty a servery aplikací
- omezuje křehká jednorázová vlastní řešení
- umožňuje znovu používat kompatibilní servery v různých hostitelských aplikacích

Sledujte
[oficiální repozitář MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
kvůli změnám protokolu a informacím o jeho správě. Otevřený protokol nezaručuje,
že každá implementace podporuje stejnou revizi nebo volitelné funkce.

## Jak MCP omezuje opakovanou práci s integracemi

Bez společného protokolu může aplikace potřebovat samostatnou integraci
pro každý nástroj nebo zdroj dat. MCP nahrazuje část této opakované práce
společnými zprávami. Každý server stále potřebuje vlastní integraci se službou,
kterou zpřístupňuje, a na kompatibilitě a údržbě stále záleží.

### Výhody společného protokolu

| Výhoda | Popis |
| --- | --- |
| Kompatibilita | Společný způsob komunikace mezi různými aplikacemi |
| Konzistence | Společné formáty zpráv |
| Opakované použití | Servery lze sdílet s hostiteli, kteří mají oprávnění je používat |
| Rychlejší vývoj | Sdílené knihovny omezují opakovanou práci s integracemi |

---

## Architektura MCP

MCP využívá **model klient–server,**, v němž:

- **Hostitelé MCP** jsou aplikace, například editor kódu nebo asistent, které koordinují
  přístup k modelu, interakci s uživatelem a oprávnění. Hostitel může využívat místní model
  nebo vzdáleného poskytovatele modelu.
- **Klienti MCP** jsou komponenty protokolu v hostiteli, které odesílají požadavky
  serverům MCP.
- **Servery MCP** nabízejí nástroje, zdroje, výzvy a další funkce protokolu.

### Co může server nabízet

- **Zdroje** – Data, která může klient číst, například dokument.
- **Výzvy** – Opakovaně použitelné šablony zpráv, které uživatelům nebo aplikacím pomáhají
  vést model.
- **Nástroje** – Operace, které může klient vyžádat, například vyhledávání nebo výpočet.

Následující volitelné podrobnosti protokolu nejsou pro cvičení potřeba:

- **Další vstup** – Pokud server potřebuje k dokončení operace další informace,
  může požádat hostitele, aby si je vyžádal. Hostitel se může zeptat
  uživatele, zkontrolovat svá pravidla a odeslat nový požadavek se schválenou odpovědí.
- **Sampling** – Starší funkce, která serveru umožňovala požádat hostitele o použití jeho
  modelu. Sampling je zastaralá funkce (a její použití se v nových implementacích
  nedoporučuje) v MCP `2026-07-28`. Nové servery by funkci Sampling neměly používat.
  Server, který potřebuje model, může použít samostatné, schválené připojení ke
  službě poskytující model. MCP modely nespouští.
- **Roots** – Starší funkce pro sdílení umístění v souborovém systému se serverem.
  Roots je zastaralá funkce (a její použití se v nových implementacích nedoporučuje) v MCP
  `2026-07-28`. Místo toho použijte vstupy nástrojů, identifikátory zdrojů nebo důvěryhodnou konfiguraci
  serveru.

### Jak se přenášejí zprávy

MCP určuje zprávy i způsob jejich přenosu:

- **Zprávy**: MCP používá JSON-RPC 2.0, běžný způsob, jakým software odesílá
  požadavky a odpovědi.
- **Přenos**: Standardní vstup a výstup (stdio) umožňuje hostiteli komunikovat
  s místním programem. Streamable HTTP se připojuje k serveru přes HTTP; server
  může běžet na stejném počítači nebo na jiném. K odesílání odpovědi po částech, jakmile jsou připravené, může používat
  události odesílané serverem (SSE) Starší přenos HTTP+SSE
  je zastaralý (a jeho použití se v nových implementacích nedoporučuje).

Podrobnosti o zprávách si zatím nemusíte pamatovat. V MCP `2026-07-28`každý
požadavek obsahuje v metadatech podrobnosti o protokolu a klientovi (doplňující
informace připojené k požadavku). Server může klientovi sdělit, které
funkce podporuje. Pokud se jejich verze protokolu neshodují, server
vrátí chybu. Aplikace nadále odpovídá za sledování vlastního
stavu a rozhodování o tom, kdo smí provést jednotlivé akce.

---

## Jak funguje požadavek MCP

Asistent může například použít server s kalkulačkou, aby odpověděl na otázku:

1. Uživatel položí otázku hostiteli. Hostitel ověří, jaké funkce server nabízí,
   a prostřednictvím svého klienta MCP zobrazí seznam dostupných nástrojů.
2. Model obdrží povolený kontext a popisy nástrojů a může navrhnout
   volání nástroje.
3. Hostitel zkontroluje pravidla pro povolené akce, vyžádá případné potřebné schválení
   a odešle volání prostřednictvím klienta. Server samostatně ověří,
   zda je požadavek povolen.
4. Server provede operaci a vrátí výsledek hostiteli. Hostitel jej může předat modelu
   a poté zobrazí odpověď uživateli.

Následující diagram také znázorňuje volitelný druhý server. Hostitel
komunikuje se svým modelem odděleně od klientů MCP.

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

**Textový popis:** Aplikace komunikuje s modelem umělé inteligence samostatně. Používá
jednoho klienta MCP ke komunikaci s místním serverem kalkulačky a dalšího klienta MCP
ke komunikaci se vzdáleným vyhledávacím serverem. Uživatel pošle otázku aplikaci
a obdrží její odpověď.

## Později vytvořte server

Servery MCP umožňují AI aplikacím využívat více nástrojů a dat.

Po lekci se základními pojmy vás úvodní lekce provedou
vytvořením serveru a klienta. Sada pro vývoj softwaru (SDK) poskytuje
knihovny a příklady pro práci s MCP:

- [SDK pro Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK pro TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK pro Javu](https://github.com/modelcontextprotocol/java-sdk)

- [SDK pro C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lekce [První server](../03-GettingStarted/01-first-server/README.md) je
praktickým výchozím bodem po lekci se základními pojmy. Praktické
[implementace](../04-PracticalImplementation/README.md) jsou
volitelným pozdějším zdrojem informací. Řiďte se pokyny k nastavení a kompatibilitě v každé lekci; samotná verze SDK kompatibilitu protokolu nezaručuje.
Řiďte se pokyny k nastavení a kompatibilitě v každé lekci; samotná verze SDK kompatibilitu protokolu nezaručuje.

## Příklady použití MCP

MCP umožňuje AI aplikacím používat různé nástroje a data:

| Aplikace | Popis |
| --- | --- |
| Podnikové informace | Vyhledávání informací ve schválených podnikových systémech |
| Vícekrokové úlohy | Kombinování povolených nástrojů k dokončení úlohy |
| Aplikace pro text, obrázky a zvuk | Práce s podporovanými typy obsahu |
| Aktuální data | Získávání aktuálních informací ze zdroje dat |

### Společné rozhraní, nikoli API modelu

Přirovnání k USB-C pomáhá pochopit společné rozhraní, ale má
své meze. MCP standardizuje komunikaci mezi klienty a servery aplikací,
nikoli způsob, jakým jazykový model vytváří odpověď, ani fungování každé služby. Server
stále potřebuje kód pro připojení ke svému zdroji dat a hostitel se stále musí
připojit k jazykovému modelu, kontrolovat oprávnění a podporovat stejnou verzi MCP
jako jeho servery.

Server může nabízet více nástrojů. Každý nástroj má název, popis a
schéma vstupu (popis informací, které očekává). Kompatibilní
klient může zobrazit seznam nástrojů a požádat server o spuštění jednoho z nich. Nástroj je jedna
operace nabízená serverem, nikoli jiné označení serveru.

### Přístup k informacím

Server může také zpřístupnit informace aplikaci. Například
může aplikaci umožnit vyhledávat dokumenty ve firemní knihovně. Jiný server
může nabízet nástroje pro odesílání e-mailů nebo aktualizaci záznamů. Klient může dokument přečíst jako zdroj nebo požádat server o spuštění vyhledávacího nástroje; zdroje a
nástroje jsou odlišné funkce.
nástroje jsou odlišné funkce.

Po nastavení serveru a schválení jeho použití může hostitel zjistit, které
funkce nabízí, a prostřednictvím standardního formátu zobrazit seznam povolených nástrojů nebo zdrojů.
Stále může být potřeba konfigurace, přihlašovací údaje, schválení uživatele nebo podporovaný model.
Vrácené popisy a obsah jsou nedůvěryhodná data, nikoli
oprávnění k obejití pravidel hostitele.

Následující diagram znázorňuje aplikaci, která používá dva servery pro různé
informace a operace.

### Příklad: aplikace se dvěma servery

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

**Textový popis:** Uživatel položí aplikaci otázku. Aplikace
používá připojení k modelu pro AI model a samostatné klienty MCP pro dva
servery. Každý server může poskytovat informace a nástroje. Aplikace
řídí, které výsledky předá modelu.

Hostitel kombinuje povolené nástroje a data z více serverů. MCP servery mezi sebou
automaticky nepropojuje. Server se také může pomocí klienta MCP připojit k jinému serveru, ale to vyžaduje vlastní nastavení,
přihlašovací údaje, oprávnění a bezpečnostní kontroly.
přihlašovací údaje, oprávnění a bezpečnostní kontroly.

Kombinování serverů neslučuje jejich oprávnění. Každému připojení poskytněte pouze
nezbytný přístup. Nikdy nepředávejte přístupový token jedné služby (přihlašovací údaj, který
prokazuje oprávnění k přístupu) jiné službě.

### Volitelné: další vstup během volání nástroje

Tento volitelný příklad rozšiřuje výše uvedenou funkci dalšího vstupu. Pokud server
nemůže dokončit operaci bez dalších informací, požádá o ně hostitele.
Hostitel rozhodne, zda se zeptá uživatele a zda je odpověď povolená.
Poté odešle serveru nový požadavek. Server vrátí výsledek hostiteli,
který rozhodne, jaké informace předat modelu.

## Praktické přínosy a omezení

MCP může aplikaci pomoci:

- **Získávat aktuální informace**: Modely mohou využívat informace ze zdrojů mimo
  svá tréninková data.
- **Používat specializované operace**: Modely mohou požádat nástroje o provedení úloh, které samy nedokážou
  vykonat.
- **Používat další kontext**: Získané informace mohou pomoci s odpovědí na otázku,
  ale mohou být neúplné, nesprávné nebo škodlivé a je třeba je ověřovat.
- **Řídit sdílená data**: Hostitel může omezit, která data se dostanou k modelu.
  Samotné MCP nezaručuje soukromí ani nezabraňuje tomu, aby se citlivá data dostala do
  výzev, protokolů nebo výsledků nástrojů

## Volitelné praktické cvičení: spusťte místní server kalkulačky

Níže uvedené cvičení k zamyšlení nevyžaduje žádný software. Pokud si chcete vyzkoušet, jak klient MCP
komunikuje se skutečným serverem, spusťte test kalkulačky v Pythonu z repozitáře.
Test spustí server jako místní proces, ověří jeho podporu protokolu
a zavolá jeho nástroje kalkulačky prostřednictvím standardního vstupu a výstupu
(stdio). Nepřipojuje se ke cloudové službě a nevyžaduje klíč API. Zdrojový kód serveru
a jeho testy najdete v
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Požadavky:** Místní kopie tohoto repozitáře, CPython 3.13.17 a
připojení k internetu ke stažení balíčků. Stáhněte a rozbalte repozitář
nebo použijte existující kopii. V těchto příkazech je kořenovým adresářem repozitáře
složka obsahující `03-GettingStarted`; začněte v ní. Ukázka připíná verzi Python
SDK MCP na verzi 2.3.0. Tyto příkazy vytvoří virtuální prostředí ve složce ukázky,
takže se balíčky nenainstalují do systémového Pythonu. Prostředí není nutné
aktivovat ani server spouštět ručně.

1. Přejděte do složky ukázky a ověřte, že je Python nainstalovaný. Příkaz pro zjištění verze
   by měl vypsat `Python 3.13.17`.
2. Vytvořte izolované prostředí, nainstalujte ukázku a závislosti pro testování
   a spusťte test.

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

**Očekávaný výsledek:** Pytest vypíše `1 passed`. Test ověří, že
klient zjistí, že server podporuje MCP `2026-07-28`, a poté zavolá
kalkulačkou ověřte, že sčítání, odčítání, násobení a
dělení vracejí očekávané výsledky a dělení nulou vrací chybu.

**Řešení problémů:** Pokud Python hlásí jinou verzi, nainstalujte CPython
3.13.17 a pomocí tohoto interpretu vytvořte prostředí. Pokud se zobrazí
`ModuleNotFoundError` pro `mcp` nebo `pytest`, spusťte znovu `pip install` příkaz
uvedený výše a poté spusťte test pomocí interpretu Python ze stejného virtuálního prostředí.
Pokud složku se vzorovým projektem nemůžete najít, vraťte se do kořenové složky úložiště
a zkuste to znovu. Neúspěšný test obsahuje tvrzení nebo chybu serveru, které je třeba
vyřešit; nepovažujte ho za úspěšný výsledek.

## Cvičení: sledujte průběh požadavku

K tomuto cvičení není potřeba žádný software ani účet. Představte si, že požádáte asistenta
o výpočet `12 + 8`. Jeho hostitel má přístup ke kalkulačkovému serveru MCP.

1. Určete hostitele, klienta, server a model v tomto scénáři.
2. Sledujte cestu požadavku od otázky uživatele až po odpověď. Kdo rozhoduje
   o tom, zda se navržený výpočet provede?
3. Pokud server nabízí také nástroj, který maže soubory, měl by samotný návrh modelu
   opravňovat k provedení této akce?

### Ověřte si své znalosti

1. Aplikace asistenta je **hostitel**. Její klient MCP **odesílá** požadavky kalkulačkovému
   serveru **Server**. Jazykový **model** interpretuje
   otázku a může navrhnout výpočet.
2. Hostitel poskytuje modelu popisy povolených nástrojů. Pokud model
   navrhne výpočet, hostitel ověří zásady a případné požadované schválení,
   poté jeho klient odešle požadavek serveru. Server vrátí výsledek `20`;
   a hostitel jej může předat modelu a zobrazit odpověď. V tomto myšlenkovém cvičení
   žádný server ve skutečnosti spuštěn nebyl.
3. Ne. Hostitel musí vynucovat své zásady a získat případné požadované schválení;
   server samostatně vynucuje řízení přístupu. S výsledky nástrojů zacházejte jako s
   nedůvěryhodnými daty, nikoli jako s pokyny k obcházení těchto kontrol.

Pokud jste zaměnili klienta a server, vraťte se k [architektuře MCP](#mcp-architecture)
a přečtěte si textový popis následující po diagramu. Pokud si nejste jisti
schválením, projděte si [Jak funguje požadavek MCP](#how-an-mcp-request-works).

## Klíčová shrnutí

Při používání MCP mějte na paměti tato klíčová shrnutí:

- **MCP** standardizuje způsob, jakým klientské aplikace komunikují se servery, které
  nabízejí nástroje a data; integrace modelů je oddělená
- Usnadňuje **přidávání nástrojů a dat** do aplikace
- Používá **konzistentní zprávy** pro komunikaci
- Umožňuje aplikacím **znovu používat kompatibilní servery** pro více úloh

## Další zdroje

- [Repozitář MCP na GitHubu](https://github.com/modelcontextprotocol)

## Pokračujte dál

Předchozí: [Přehled osnovy](../README.md) · Další:
[Základní pojmy](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->