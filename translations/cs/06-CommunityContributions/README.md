# Komunita a příspěvky

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Odhadovaný čas:** 20–40 minut bez započtení přípravy.
Volitelné [praktické cvičení s CSV](samples/python/README.md) trvá odhadem
45–90 minut bez započtení přípravy.

**Než začnete:** Dokončete [Pokročilá témata modulu 05](../05-AdvancedTopics/README.md),
nebo si podle potřeby zopakujte jeho lekce. Měli byste vědět, jak klient MCP volá
nástroj serveru, a měli byste umět číst funkce Pythonu a JSON. Pro
volitelné cvičení potřebujete také terminál a Python; ukázkový soubor README
obsahuje pokyny k nastavení.

[![Jak přispívat do MCP: nástroje, dokumentace, kód a další](../../../translated_images/cs/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Kliknutím na obrázek spustíte lekci. Níže uvedený zdroj s označením verze použijte, pokud
video zobrazuje starší syntaxi SDK nebo postupy přispívání.

## Přehled

Přispějte k protokolu Model Context Protocol (MCP) prostřednictvím dokumentace, hlášení
problémů, sad pro vývoj softwaru (SDK) a jejich oprav i samostatně udržovaných
serverů. Tato lekce spojuje doporučení komunity se spustitelným nástrojem pro
hodnot oddělených čárkami (CSV), což je textový formát pro tabulková data.

SDK je knihovna, která vám pomáhá implementovat protokol. Ukázka používá
Python SDK `mcp==2.3.0` a CPython `3.13.17`. Jeho verze balíčku a
revize protokolu jsou různé identifikátory.

## Cíle učení

Na konci této lekce budete umět:

- Najděte vhodnou komunitu MCP a kanál pro příspěvky.
- Rozlišujte změny specifikace od příspěvků do SDK a serverů.
- Spusťte vlastní nástroj MCP a prozkoumejte jej.
- Připravte cílený příspěvek s reprodukovatelnými důkazy.
- Vysvětlete, jak sdílet server, aniž byste vymýšleli API balíčků na úrovni protokolu.

## Komunitní ekosystém MCP

Správci protokolu, správci SDK, autoři serverů, poskytovatelé integrací,
i uživatelé přispívají v různých repozitářích. Začněte příručkou pro přispěvatele daného projektu
místo předpokladu, že všude platí stejný postup.
Jedno **hlášení** popisuje problém nebo návrh; **požadavek na začlenění (PR)** navrhuje
konkrétní změnu, kterou mohou ostatní posoudit. Server zpřístupňuje operace nazývané
**nástroje**, a klient tyto operace volá jménem svého hostitele.

### Oficiální kanály a zdroje

- [Organizace MCP na GitHubu](https://github.com/modelcontextprotocol)
- [Dokumentace MCP](https://modelcontextprotocol.io/)
- [Specifikace MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Komunikační kanály MCP](https://modelcontextprotocol.io/community/communication)
- [Pracovní a zájmové skupiny](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referenční servery](https://github.com/modelcontextprotocol/servers)
- [Přehled oficiálních SDK](https://modelcontextprotocol.io/docs/sdk)
- [Registr MCP](https://modelcontextprotocol.io/registry/about)

### Zdroje pro komunitu

Komunitně spravované katalogy, jako například
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) a
[PulseMCP](https://www.pulsemcp.com/) vám pomohou objevovat projekty. Nejsou
důkazem toho, že je server bezpečný, udržovaný nebo kompatibilní s vaším hostitelem.
Prověřte jeho zdrojový kód, historii vydání, požadovaná oprávnění a důkazy o testování.
Na oficiální stránce komunikace najděte aktuální diskusní kanály
místo spoléhání na neověřenou pozvánku nebo označení.

## Přispívání do MCP

### Vyberte správný příspěvek

Každé **schéma** popisuje strukturu dat. Jeden **regresní test** zachytí nějaký
dříve pozorovaný problém, pokud se vrátí.

| Příspěvek | Podklady, které je třeba uvést |
| --- | --- |
| Specifikace nebo schéma | Problém, revize, skupinová diskuse, prototyp |
| Oprava chyby v SDK | Přesné vydání, reprodukce, selhávající regresní test |
| Dokumentace | Oprava podložená zdroji, odkazy, spustitelné příklady |
| Nový nástroj nebo server | Verze, schémata, limity, testy, instalace |
| Podpora komunity | Podrobnosti o reprodukci bez soukromých údajů |

Pro změny protokolu použijte pokyny pro přispívání ke specifikaci; příslušnému
SDK nahlaste chyby v SDK prostřednictvím jeho systému pro sledování problémů a pokyny v repozitáři dokumentace
pro opravy dokumentace. Nové servery mohou být umístěny ve vlastních repozitářích.

Dokumentace, třídění problémů, testování, mentoring a vylepšování přístupnosti
jsou také cennými příspěvky. Dodržujte kodex chování každého repozitáře,
licenci, požadavky na přispívání a zásady pro zveřejňování využití AI.

### Proces přispívání do specifikace

Tento [oficiální průvodce přispíváním](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
vyžaduje konkrétní důkazy o implementaci a návrhy předkládá v rámci
[Návrhu na vylepšení specifikace ((SEP)) procesu](https://modelcontextprotocol.io/community/sep-guidelines).
Před sepsáním návrhu jej prodiskutujte s příslušnou pracovní skupinou a
před označením pull requestu SEP za připravený k revizi si zajistěte sponzora.

K datu kontroly mohou žádosti o začlenění do repozitáře specifikace otevírat pouze členové organizace `modelcontextprotocol` GitHub
mohou otevírat
Nečlenové by měli využít její šablony issues nebo pracovní skupiny, aby byla změna
posouzena. Toto omezení se obecně nevztahuje na SDK ani nezávislé
serverové repozitáře; přečtěte si jejich vlastní návody.

### Nastavte cílové úložiště

Při práci na specifikaci se řiďte aktuálními
[pokyny k nastavení](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Použijte jeho `.nvmrc` (verze Node.js) a lockfile (verze závislostí), nikoli
požadavky na běhové prostředí nesouvisejícího SDK. Názvy skriptů níže byly ověřeny podle
[`package.json` v `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Úkol | Skript z upstreamu |
| --- | --- |
| Ověřit zdrojové schéma TypeScriptu | `npm run check:schema:ts` |
| Znovu vygenerovat artefakty schématu | `npm run generate:schema` |
| Zkontrolovat dokumentaci | `npm run check:docs` |
| Formátovat zdrojový kód a dokumentaci | `npm run format` |
| Náhled dokumentace | `npm run serve:docs` |

Místní cvičení s CSV tyto příkazy z upstreamu nespouští. Některé vyžadují
shell kompatibilní s POSIX, například Bash; informace pro vaše
prostředí najdete v příručce upstream projektu. Ručně neupravujte vygenerované artefakty schématu.

## Cvičení na příspěvky: lokální server CSV

Nástroj MCP je operace zpřístupněná serverem, nikoli podtřída nějaké
protokolem definované „standardní knihovny“. Tato ukázka vytvořená pro výukové materiály využívá
oficiální Python SDK, konkrétně `MCPServer` a `@mcp.tool()` rozhraní.

Otevřete [spustitelnou ukázku a pokyny k nastavení](samples/python/README.md).
Cvičení je volitelné: můžete si přečíst pokyny pro přispívání a pokračovat
k modulu 07, aniž byste cokoli instalovali. Komunikuje přes standardní
vstup a výstup (stdio), místní kanál mezi procesy.
Úplné zdrojové kódy jsou:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): sumarizuje CSV, filtruje řádky podle
  doslovného podřetězce nebo převádí řádky na záznamy kompatibilní s JSON.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): spouští server přes stdio a odesílá
  požadavek na zjištění dostupných funkcí, vypisuje jeho nástroj a testuje každou operaci.
- [Testy](../../../06-CommunityContributions/samples/python/test_csv_server.py): ověřují chování CSV, vstupy s omezenou velikostí,
  viditelné chyby a skutečné požadavky protokolu.

Cvičení přijímá pouze text CSV. Nestahuje adresy URL, nečte místní soubory,
nenačítá modely ani nevyžaduje pandas. Vstup je omezen na 16 384 bajtů UTF-8
(kódování znaků), 100 datových řádků a 32 sloupců. Odmítá
duplicitní nebo prázdná záhlaví a nekonzistentní šířky řádků. Hodnoty CSV zůstávají
řetězci: převod neodvozuje
číselné typy, nespouští vzorce ani neupravuje soubory.

### Přispějte opravou chyby

Předpokládejme, že filtr CSV nesprávně považuje hodnotu vyhledávání uživatele za regulární
výraz. Doslovný znak `.` by pak odpovídal téměř každému řádku místo
tečky. V ukázce
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) zamýšlené
chování při skutečném volání nástroje. Jde o cvičení v rámci osnov, nikoli o tvrzení
že oficiální SDK tuto chybu obsahuje.

Při přispívání do existujícího projektu:

1. Reprodukujte nahlášené chování na přesně určené verzi.
2. Přidejte cílený regresní test, který před opravou selže.
3. Proveďte co nejmenší opravu a spusťte předepsané kontroly projektu.
4. V žádosti o začlenění popište příčinu, očekávané chování a zjištěné výsledky.

### Rozšířit nástroj

Vyberte jedno vylepšení, například výběr podmnožiny sloupců. Definujte
vstupní/výstupní kontrakt, zachovejte stávající omezení, odmítejte neznámé sloupce,
a přidejte skutečný test klienta, než změníte implementaci. Nevracejte
zprávu o úspěchu u operace, která nebyla implementována.

Server již implementuje souhrn, filtrování a převod. Transformační
operace se záměrně neinzeruje; její přidání je úkolem rozšíření,
nikoli nedokončenou cestou skrytou za úspěšnou odpovědí.

### Pochopte současné chování protokolu

MCP `2026-07-28` přenáší verzi, identitu a možnosti v každém požadavku;
nepoužívá inicializační handshake ani ID relace MCP. Viz
[verzování a kompatibilita](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Ukázkový klient odesílá požadavek `server/discover` aby zjistil od serveru, které verze protokolu
a schopnosti podporuje. Ověří odpověď a vybere
cílovou revizi. Klient Pythonu s pevně stanovenou verzí může jinak použít místně vytvořený
výsledek zjišťování, takže explicitní požadavek ověřuje skutečný server. Poté
vypíše seznam nástrojů a provede skutečná volání přes stdio.

SDK generuje a ověřuje vstupní schéma nástroje (popis
přijímaných argumentů) z její signatury funkce s anotacemi. Aplikační
ověřování stále vynucuje limity počtu bajtů UTF-8 a počtu řádků.
Neplatný vstup CSV vrací chybový výsledek nástroje, nikoli smyšlená data ani úspěšnou
prázdnou odpověď. Testy také ověřují odmítnutí nepodporované revize protokolu.

## Vytváření a sdílení serverů MCP

### Používejte oficiální SDK

Tento [přehled SDK](https://modelcontextprotocol.io/docs/sdk) odkazuje na jazykové
implementace a jejich úrovně podpory. Pro jiný jazyk začněte u
jeho aktuálních příkladů a manifestů balíčků, místo abyste názvy tříd Pythonu
převáděli na domnělá API.

Spustitelný příklad tohoto modulu je v Pythonu. Pro jiný jazyk postupujte podle jeho
průvodce přispíváním do SDK a před zveřejněním ověřte zvolené vydání.

### Sdílení kódu a pokyny k instalaci

Sdílejte repozitář serveru s licencí, uzamčenými závislostmi a spustitelným
zdrojovým kódem, testy a souborem README. Zdokumentujte jeho transport a podporované protokolové
revize, vstupní/a výstupní schémata, chybové případy, oprávnění a limity prostředků.
Rozlišujte místní proces stdio od vzdálené služby.

Pokud distribuujete balíček Pythonu, postupujte podle
[Uživatelská příručka k balení Pythonu](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Použijte její aktuální `pyproject.toml` postup a otestujte instalaci sestaveného
artefaktu v čistém prostředí. Nepředpokládejte, že import fiktivního
`mcp_tools` nebo `mcp_server` balíčku implementuje MCP SDK. Oficiální SDK
závislost použitá zde je `mcp`.

Toto cvičení nepublikuje balíček, neodesílá záznam do registru ani nenasazuje
vzdálenou službu. Publikování vyžaduje vlastní identitu balíčku, přihlašovací údaje,
a kontrolu vydání. Nikdy nevkládejte přihlašovací údaje do zdrojového kódu ani logů.

### Použijte stávající registr MCP

Oficiální [registr MCP](https://modelcontextprotocol.io/registry/about)
již umožňuje vyhledávání metadat serverů. Odkazuje na balíčky nebo vzdálené
servery; nejde o hostitele balíčků ani registr jednotlivých volání nástrojů.
V současnosti je dokumentován jako náhled, proto si ověřte aktuální schéma a
[průvodce publikováním](https://modelcontextprotocol.io/registry/quickstart)
před odesláním metadat.

U komunitního projektu zvažte vylepšení dokumentace nebo vytvoření
adresáře pouze pro čtení v souladu s jeho zdokumentovaným API. Nezaměňujte demo CRUD v paměti
za produkční registr. Publikování a mazání vyžadují ověření totožnosti
a autorizaci, trvalé úložiště, opatření proti zneužití a
osobu odpovědnou za provoz. Výpis registru nenahrazuje kontrolu serveru.

### Laboratoř: objevit neznamená důvěřovat

[Objevování není totéž co důvěra](discover-vs-trust/README.md) (45–60 min,
plus 15minutová volitelná část) porovnává záznam v registru, serverovou
kartu, `server/discover`, a `tools/list`. Ověříte místní `server.json`
vůči připnutému schématu a metadatům jeho balíčku, připnete definice nástrojů, aby
změna popisu vyžadovala nové schválení a oddělujete objevování od
oprávnění. Srovnání [rozšíření](discover-vs-trust/extensions-comparison.md)
opatřuje Skills, Server Cards a Events jejich zveřejněnou fází životního cyklu.
Do skutečného registru se nic nezveřejňuje.

## Osvědčené postupy pro spolupráci a sdílení

Udržujte pull requesty zaměřené a na připomínky reagujte konstruktivně. Užitečný
kontrolní seznam pro revizi:

- **Srozumitelnost:** může si jiný přispěvatel ukázku nainstalovat a pochopit?
- **Správnost:** pokrývají testy skutečné chování protokolu a chybové stavy?
- **Kompatibilita:** jsou verze SDK, běhového prostředí a protokolu uvedeny výslovně?
- **Oprávnění:** jsou přístup k datům, externí volání a vedlejší účinky jasně popsané?
- **Úplnost:** jsou zdokumentované závislosti, omezení a příkazy?

Bezpečnostní problémy oznamujte soukromě prostřednictvím bezpečnostních
zásad cílového projektu. Neuvádějte nezveřejněné podrobnosti, tokeny, soukromá data CSV ani citlivé
protokoly reprodukce ve veřejném issue ani PR.

## Klíčové poznatky

- Vyberte správný repozitář a řiďte se jeho aktuálním postupem pro přispívání.
- Používejte oficiální API SDK a poctivě označujte příklady z kurikula.
- Testujte úspěšné operace i selhání přes skutečný transport.
- Sdílejte reprodukovatelné důkazy, nikoli tvrzení, že neprovedené příklady fungují.
- Rozlišujte distribuci balíčků, vyhledávání serverů a vyvolání nástrojů.

## Ověřte si, zda látce rozumíte

1. Server vrací nesprávné řádky při doslovném filtru. Kam byste nahlásili
   problém a jaké důkazy by správci pomohly jej reprodukovat?
2. Proč výpis registru nedokazuje, že je bezpečné server spustit?
3. Proč ukázka výslovně požaduje `server/discover`?

<details>
<summary>Navrhované odpovědi</summary>

1. Použijte systém pro hlášení chyb daného serveru a uveďte jeho verzi, malý, necitlivý
   vstup, očekávaný výsledek, skutečný výsledek a kroky k reprodukci.
2. Výpis popisuje server; samostatně však neověřuje jeho kód,
   oprávnění, údržbu ani kompatibilitu.
3. Požadavek ověřuje verze a možnosti inzerované skutečným serverem,
   místo toho, aby se spoléhal na výsledek zjišťování vytvořený lokálně klientem.

</details>

Pro procvičení spusťte [volitelné cvičení s CSV](samples/python/README.md)a potom
vyzkoušejte vylepšení v nástroji [Rozšiřte nástroj](#extend-the-tool). Pokud sdílíte
změnu, řiďte se pravidly pro přispívání do cílového projektu.

## Další zdroje

- [Python SDK `v2.3.0` zdrojový kód](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Průvodce přispíváním do Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Komunitní projekty MCP](https://github.com/topics/model-context-protocol)

## Co dál

Předchozí: [Pokročilá témata](../05-AdvancedTopics/README.md) |
Volitelné procvičení: [Příklad lokálního CSV](samples/python/README.md) |
Další: [Poznatky z raného zavádění](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->