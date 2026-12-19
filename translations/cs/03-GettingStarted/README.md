# Začínáme

Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Vytvořte svůj první server MCP](../../../translated_images/cs/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Kliknutím na obrázek výše zobrazíte video této lekce)_

## Vaše studijní cesta

Nejprve dokončete [Základní koncepty](../01-CoreConcepts/README.md). Poté postupujte podle následujících
lekcí v daném pořadí. A **server** zpřístupňuje nástroje nebo data; **klient** se k němu připojuje
k němu. Velký jazykový model (LLM) je u prvních dvou lekcí volitelný.
Stdio označuje standardní vstup a výstup: datové proudy, které hostitel používá k výměně
zpráv s procesem místního serveru.

1. [Vytvořte svůj první server](01-first-server/README.md).
2. [Vytvořte klienta](02-client/README.md).
3. [Přidejte do klienta LLM](03-llm-client/README.md).
4. [Použijte server ve Visual Studio Code](04-vscode/README.md).
5. [Použijte místní přenos stdio](05-stdio-server/README.md).
6. [Použijte Streamable HTTP](06-http-streaming/README.md).
7. [Prohlédněte si server a laďte jej](13-mcp-inspector/README.md).

Dále si prostudujte [zabezpečení MCP](../02-Security/README.md), poté
[jednoduché ověřování](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)a
[zabezpečení Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Vraťte se sem kvůli [testování](08-testing/README.md) a
[nasazení](09-deployment/README.md), poté pokračujte k
[praktické implementaci.](../04-PracticalImplementation/README.md).

### Volitelné cesty

Prozkoumejte [Microsoft Foundry Toolkit](07-aitk/README.md) nebo
[jiné hostitele MCP](12-mcp-hosts/README.md) poté, co budete umět spustit místní server.
Po dokončení základní cesty vyzkoušejte [pokročilé používání serveru](10-advanced/README.md),
[bezstavové požadavky a explicitní popisovače](17-stateless-core/README.md),
[vícekolové zadávání od uživatele](18-multi-round-trip/README.md) (včetně
režimu URL: zeptejte se v prohlížeči, aniž byste odhalili přihlašovací údaje),
[odběry a události změn](19-subscriptions/README.md),
[migrujte listopadového partnera a ověřte, který protokol byl spuštěn](20-migrate-legacy-peer/README.md)nebo
[MCP Apps](15-mcp-apps/README.md). Tyto možnosti přesahují rámec začátečnické cesty.

Samostatné ukázky Sampling byly odstraněny. Podívejte se,
[kam se přesunula lekce 3.14](14-sampling/README.md): požádejte uživatele v lekci 3.18 nebo zavolejte
model přímo v lekci 5.6.

**Volitelné – vyžaduje cloud:** [Co je Foundry Toolbox?](16-foundry-toolbox/README.md)
vypisuje nástroje v sadě nástrojů Microsoft Foundry. Vyžaduje Azure (placené prostředky)
a nespadá do bezplatné začátečnické cesty.

Model Context Protocol (MCP) je otevřený protokol, který standardizuje způsob, jakým aplikace poskytují kontext modelům LLM. Představte si MCP jako port USB-C pro aplikace AI – nabízí standardizovaný způsob připojení modelů AI k různým zdrojům dat a nástrojům.

## Cíle výuky

Na konci této lekce budete umět:

- Nastavit vývojová prostředí pro MCP v jazyce C#, Java, Python, TypeScript a JavaScript
- Vytvářet a nasazovat základní servery MCP s vlastními funkcemi (zdroji, prompty a nástroji)
- Vytvářet hostitelské aplikace, které se připojují k serverům MCP
- Testovat a ladit implementace MCP
- Porozumět běžným problémům s nastavením a jejich řešením
- Propojovat implementace MCP s oblíbenými službami LLM

## Nastavení prostředí MCP

Než začnete pracovat s MCP, je důležité připravit vývojové prostředí a porozumět základnímu pracovnímu postupu. Tato část vás provede počátečními kroky nastavení, aby byl začátek práce s MCP hladký.

### Požadavky

Než se pustíte do vývoje MCP, ujistěte se, že máte:

- **Vývojové prostředí**: Pro vybraný jazyk (C#, Java, Python, TypeScript nebo JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm nebo libovolný moderní editor kódu
- **Správci balíčků**: NuGet, Maven/Gradle, pip nebo npm/yarn
- **Klíče API**: Pouze pro příklady, které volají externí službu AI; první
  místní server a klient žádný nepotřebují. Neukládejte klíče do správy zdrojového kódu.


### Oficiální SDK

V následujících kapitolách uvidíte řešení vytvořená pomocí Pythonu, TypeScriptu,
Javy a .NET. Zde jsou oficiální SDK.

Podpora SDK pro MCP `2026-07-28` se zavádí nezávisle pro jednotlivé jazyky.
Před spuštěním příkladu zkontrolujte verzi jeho balíčku a poznámky k vydání SDK
ohledně podporovaných revizí protokolu. Viz
[seznam oficiálních SDK](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Udržováno ve spolupráci se společností Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Udržováno ve spolupráci se Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Oficiální implementace TypeScriptu
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Oficiální implementace Pythonu (`MCPServer`, nazývaná `FastMCP` před SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Oficiální implementace Kotlinu
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Udržováno ve spolupráci se společností Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Oficiální implementace Rustu
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Oficiální implementace Go

## Ověřte si porozumění

1. Jaký je rozdíl mezi klientem MCP a serverem MCP?
2. Který přenos spouští místní server jako podproces?
3. Co byste měli prostudovat, než server zpřístupníte ostatním uživatelům?

Klient MCP se připojuje k serveru, který zpřístupňuje funkce, například nástroje.
Přenos stdio používá místní podproces. Než server
zpřístupníte ostatním, prostudujte si část o zabezpečení.

## Klíčová zjištění

- Nastavení vývojového prostředí MCP je snadné díky SDK specifickým pro daný jazyk
- Vytváření serverů MCP zahrnuje tvorbu a registraci nástrojů s jasně definovanými schématy
- Klienti MCP se připojují k serverům a modelům, aby využívali rozšířené možnosti
- Testování a ladění jsou nezbytné pro spolehlivé implementace MCP
- Možnosti nasazení sahají od místního vývoje po cloudová řešení

## Procvičování

Máme sadu ukázek, která doplňuje cvičení v jednotlivých kapitolách této části. Každá kapitola má navíc také vlastní cvičení a úkoly

- [Java kalkulačka](./samples/java/calculator/README.md)
- [.NET kalkulačka](./samples/csharp/README.md)
- [JavaScript kalkulačka](./samples/javascript/README.md)
- [TypeScript kalkulačka](./samples/typescript/README.md)
- [Python kalkulačka](./samples/python/README.md)

## Další zdroje

- [Vytváření agentů pomocí Model Context Protocol v Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Co dál

Začněte první lekcí: [Vytvoření prvního serveru MCP](01-first-server/README.md)

Po Inspectoru pokračujte částmi věnovanými zabezpečení a testování ve
[vaší studijní cestě](#your-learning-path) než budete pokračovat modulem 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->