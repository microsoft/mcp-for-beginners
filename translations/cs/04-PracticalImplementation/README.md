# Praktická implementace

[![Vytváření, testování a nasazování aplikací MCP](../../../translated_images/cs/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Použijte níže uvedený verzovaný zdrojový kód, pokud video ukazuje starší syntaxi SDK.

V této kapitole převedeme koncepty MCP na funkční nástroje, zdroje, výzvy a
klienty. Začněte místním příkladem, vyzkoušejte jeho chování v rámci protokolu a poté
zvažte další opatření potřebná pro vzdálené nasazení.

Tato lekce se zaměřuje na specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Odhadovaná doba procvičování:** 60–120 minut,
bez započítání přípravy, stahování a zřizování cloudových prostředků.

## Než začnete

Nejprve dokončete lekce [testování](../03-GettingStarted/08-testing/README.md) a
[nasazování](../03-GettingStarted/09-deployment/README.md) .
Měli byste umět spustit místní server, pomocí klienta zavolat nástroj a
vysvětlit, proč vzdálený přístup vyžaduje ověřování i autorizaci. Vyberte si
jazyk, kterému rozumíte; nemusíte instalovat všechna běhová prostředí.

Sada **SDK** ((sada pro vývoj softwaru)) je soubor knihoven pro vytváření
softwaru. **stdio** (standardní vstup/výstup) umožňuje klientovi vyměňovat si zprávy
s procesem, který spustí. Mezipaměť **cache** ukládá výsledek pro případné opětovné použití; metadata
mezipaměti klientovi sdělují, zda a jak dlouho může výsledek znovu použít. Brána
**gateway** se nachází mezi klientem a serverem a může kontrolovat nebo směrovat síťové
požadavky.

## Cíle výuky

Na konci této lekce budete umět:

- Implementovat funkce MCP pomocí oficiálního SDK.
- Ladit a testovat skutečnou komunikaci mezi klientem a serverem.
- Vytvářet opakovaně použitelné nástroje, zdroje a výzvy.
- Navrhnout pracovní postup, který propojuje několik nástrojů.
- Vysvětlit stránkování, zpracování chyb a hranice vzdáleného nasazení.

## Procvičení: vyberte jeden příklad

1. Vyberte jeden řádek a postupujte podle pokynů k nastavení a testování. Python je
   dobrým výchozím bodem, pokud chcete vidět server i klienta pohromadě.
2. Najděte jeden zaregistrovaný nástroj a sledujte jeho vstupy při volání klientem
   a při vrácení výsledku. Poté najděte zdroj nebo výzvu, pokud je daný příklad nabízí.
3. V testech příkladu vyzkoušejte kontrolu neplatného vstupu. Určete, zda
   jde o chybu ověření, chybu nástroje, nebo problém s připojením.
4. Vraťte se sem k procvičení a níže uvedené kontrole znalostí.

V souborech README k příkladům jsou příkazy PowerShellu; spouštějte je z uvedených
adresářů. Nastavení a závislosti se liší podle jazyka.

| Příklad | Cílové SDK | Cílové běhové prostředí | Zaměření |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | HTTP server a místní orchestraci Aspire |
| [Java](samples/java/containerapp/README.md) | SDK pro Javu `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integraci Spring a hranice poskytovatele |
| [JavaScript](samples/javascript/README.md) | Modulární server/klient `2.4.0` | Node.js `26.14.0` | Nástroj pro dokončování, šablona zdroje, události |
| [TypeScript](samples/typescript/README.md) | Modulární server/klient `2.4.0` | Node.js `26.14.0` | Typovou obdobu a sdílené testy protokolu |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Nástroje, zdroje, výzvy, úplného klienta |
| [Stránkování](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Omezené stránky katalogu a ověřené kurzory |
| [Ukládání do mezipaměti](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` a `cacheScope` nápovědu, režimy mezipaměti, sdílená úložiště |

Jde o cíle ověřování, nikoli o příslib, že tuto revizi podporuje každý externí hostitel či
služba. Vydání SDK a revize protokolu mají
odlišná čísla verzí. Postupujte podle pokynů a dokladů v souboru README každého příkladu.

Nástroje pro dokončování v Node a Pythonu používají `demo-model` a simulované odpovědi.
Nevolají poskytovatele ani nedokládají skutečnou kvalitu modelu, latenci či spotřebu
tokenů. Testy podle potřeby simulují hranice poskytovatele; živá volání cloudu
se ověřují samostatně.

Oficiální odkazy:

- [Přehled SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK pro Javu](https://github.com/modelcontextprotocol/java-sdk)
- [SDK pro TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK pro Python](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuální specifikace](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementace primitiv serveru

**Zdroje** zpřístupňují kontext prostřednictvím URI. Vypište zdroje nebo šablony zdrojů
a poté načtěte konkrétní URI. Příklad v Pythonu zpřístupňuje `models://` a
`greeting://{name}` šablonu. Přístup ke zdrojům stále vyžaduje autorizaci, pokud
data nejsou veřejná.

**Výzvy** poskytují opakovaně použitelné zprávy, které může aplikace předložit
modelu. Výzva v Pythonu `review_code` vkládá zadaný kód do požadavku na revizi;
kód sama nespouští ani revizi neprovádí.

**Nástroje** zpřístupňují volatelné operace se schématy vstupů. Model může navrhnout
volání, ale hostitel řídí jeho provedení, schválení uživatelem i přístup. Ověřujte
argumenty, autorizujte požadovanou operaci a při selhání vraťte viditelnou chybu.
Samotné ověření schématu akci neautorizuje.

Prohlédněte si odkazovaný zdrojový kód, místo abyste kopírovali starší `.tool(...)`, inicializační
nebo fragmenty zpětných volání ze serveru klientovi. Příklady v Node používají modulární registraci SDK
a moderní vstupní bod `serveStdio` . Klient v Pythonu připíná
revizi a výslovně odesílá zjišťování funkcí, čímž obchází syntetickou mezipaměť
zjišťování připnuté verze v jeho SDK.

## Testování chování protokolu

Moderní protokol nepoužívá `initialize`,
`notifications/initialized`ani `Mcp-Session-Id`. Každý požadavek obsahuje svou
verzi a metadata klienta. Servery implementují `server/discover`, vracejí
metadata serveru a odmítají nepodporované revize.

Testy spouštějí skutečné klienty a servery. Některé si vyměňují zprávy mezi
procesy prostřednictvím stdio; jiné posílají HTTP požadavky na adresu loopback, která
zůstává ve vašem počítači. Některé testy také kontrolují původní zprávy,
včetně typu výsledku a metadat mezipaměti, nikoli jen naformátované zobrazení v Inspectoru.
zobrazení.

Sdílená sada testů Node nainstaluje obě jazykové varianty, sestaví TypeScript
a spustí se jednou z JavaScriptu. Sada Pythonu spouští také programy pro stránkování
a ukládání do mezipaměti. Přesné příkazy najdete v příslušných souborech README.

U serverů používajících stdio nesměřujte protokoly na stdout. Než požadavek zopakujete, zjistěte příčinu chyby;
opakování zápisu bez aplikačního klíče operace a ověření stavu může
zopakovat jeho vedlejší účinek. Klíč operace je identifikátor, který aplikace
používá k rozpoznání opakovaných pokusů o tentýž zápis; server jej musí kontrolovat a zaznamenávat,
aby tato ochrana fungovala. Ověření stavu znamená zjistit, zda se zápis
již projevil, a teprve potom rozhodnout, co dál. U rozsáhlejších
výpisů využijte cvičení se [stránkováním](pagination/README.md).

## Nastavení CLI Inspectoru

Inspector je volitelný nástroj pro odesílání požadavků serveru MCP;
testy příkladů jej nevyžadují. Postupujte podle pokynů k [sestavení ze zdrojového kódu](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a sestavte Inspector `2.18.0`, pak v PowerShellu nastavte cestu k CLI:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Vraťte se do adresáře zvoleného příkladu a spusťte zdokumentované příkazy CLI.
Vždy uveďte `--protocol-era modern`: příkazy ad hoc jinak ve výchozím nastavení používají
starší verzi. `--connect-timeout 15000` je v milisekundách. Pro více argumentů použijte jedinou variadickou
`--tool-arg` volbu pro několik `key=value` argumentů.

Tím se sestaví CLI, nikoli interaktivní webová aplikace. Používejte pouze
necitlivá ukázková data a před použitím soukromých dat zkontrolujte závislosti.

## Zabezpečení vzdáleného nasazení

Místní příklady stdio spoléhají na důvěryhodné spuštění procesu. Přesunutím za
síťový naslouchací port se automaticky nepřidá ověřování ani autorizace.
U Streamable HTTP musí každý požadavek obsahovat odpovídající `Mcp-Method` a případně
požadované `Mcp-Name` hlavičky. Brána musí zachovat tělo a požadovaná
metadata, ověřit nebo předat příslušnou výzvu k ověření
a znovu nezavádět odstraněné ID relace ani starší `/sse` postup.

Jedním příkladem brány je Azure API Management. Může uplatňovat zásady a
omezovat četnost požadavků, ale server přesto musí kontrolovat, zda byl token vydán
pro něj a zda volající smí požadovanou operaci provést. Nepředávejte
službě nižší úrovně přímo token určený pro jiný prostředek.
Z protokolů odstraňujte přihlašovací údaje i citlivá těla požadavků.

Po úspěšném ověření místního příkladu proveďte toto cvičení nasazení:

1. Vyberte příklad HTTP a zaznamenejte jeho skutečný port, koncový bod a běhové prostředí.
2. Zabalte aktuální zdrojový kód, nikoli starší externí šablonu, u níž se pouze předpokládá
   kompatibilita s protokolem. Tajné údaje uchovávejte v úložišti tajných údajů platformy.
3. Před zpřístupněním veřejnosti nastavte HTTPS a autorizaci. Ověřte, že
   je token určen pro tento server a uděluje pouze oprávnění, která
   volající potřebuje.
4. Nastavte zpracování hlaviček/požadavků v bráně a omezenou velikost požadavků,
   dobu provádění a četnost požadavků.
5. Pomocí skutečného klienta SDK ověřte přes bránu zjišťování funkcí i povolenou operaci.
   Ověřte také, že požadavky bez tokenů, s nesprávným publikem či nedostatečnými
   oprávněními a s konfliktními hlavičkami názvu/metody selžou.
6. Otestujte úklid, obměnu přihlašovacích údajů a pozorovatelnost, aniž byste zaznamenávali
   tokeny nebo surový soukromý obsah.

Místní příklady nenastavují vzdálené nasazení, poskytovatele identity
ani zásady brány. Před zpřístupněním služby ověřte každou z těchto částí samostatně.
Zřizování prostředků může být zpoplatněno; použijte testovací předplatné a prostředky
po sobě ukliďte.

Před nasazením si prostudujte [specifikaci autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [lekce o zabezpečení](../02-Security/README.md) .

## Procvičení

Navrhněte pracovní postup pro problém z vaší oblasti:

1. Určete tři nebo čtyři užitečné operace a potřebná oprávnění.
2. Nakreslete, jak spolu komunikují hostitel, poskytovatel modelu, klient MCP a server.
3. Implementujte jednu operaci podle skutečného vzoru SDK z funkčního příkladu.
4. Přidejte výzvu, která popisuje, jak operaci použít, aniž by udělovala další oprávnění.
5. Otestujte úspěšné provedení, neplatný vstup, zamítnutí a opakovaný požadavek.
6. Rozhodněte, který stav vyžaduje výslovný identifikátor, dobu platnosti nebo klíč operace.

## Ověřte si znalosti

1. Jaký je rozdíl mezi nástrojem, zdrojem a výzvou?
2. Proč samotné ověření schématu neautorizuje volání nástroje?
3. Co musí klient udělat se stránkovacím kurzorem?

**Kontrola:** Nástroj provádí operaci, zdroj poskytuje kontext a
výzva poskytuje opakovaně použitelné zprávy. O autorizaci se zvlášť rozhoduje, zda
volající smí operaci provést. Předávejte kurzor beze změny, dokud
server nevrátí žádný další kurzor.

## Shrnutí a další kroky

Sledovali jste místní operaci MCP a zvážili, co se mění na hranici sítě.
Pokračujte tématy [stránkování](pagination/README.md) a
[ukládání do mezipaměti](caching/README.md) a vyzkoušejte si tato volitelná cvičení. Poté uplatněte, co
jste se naučili, v tématech
[osvědčené postupy](../08-BestPractices/README.md) a
[případové studie](../09-CaseStudy/README.md). Pokud chcete pokračovat do větší hloubky, prohlédněte si
[pokročilá témata](../05-AdvancedTopics/README.md).

**Předchozí lekce:** [Nasazování serverů MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->