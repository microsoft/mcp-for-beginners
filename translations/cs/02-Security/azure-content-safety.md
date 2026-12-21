# Pokročilá bezpečnost MCP s Azure Content Safety

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28][mcp-spec].
Uplatněte aktuální [požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [osvědčené bezpečnostní postupy](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
před přidáním kontroly obsahu. Filtrování obsahu je jednou z vrstev ochrany,
nikoli důkazem, že je operace autorizována nebo že je výstup nástroje bezpečný.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Koncept pro začátečníky až mírně pokročilé. **Odhadovaná doba:** 20 minut,
bez započítání přípravy.

**Předpoklady:** Nejprve absolvujte [lekci o zabezpečení](./README.md) . Pokus o
**jailbreak** se snaží přimět systém AI, aby ignoroval svá bezpečnostní opatření.
Kontrola obsahu prověřuje text z hlediska rizik; nerozhoduje o tom, zda volající
má oprávnění. Tento koncept nevyžaduje účet Azure ani nasazení.

## Cíle výuky

Po přečtení tohoto konceptu budete schopni:

- Popište, jak může kontrola obsahu pomoci identifikovat rizikový text.
- Vysvětlete, proč úspěšný výsledek kontroly nenahrazuje autorizaci.

O JWT a MRTR viz [pokročilé pojmy](./README.md#terms-for-the-advanced-references).

> **Řešené riziko OWASP MCP**: [MCP06 - Zneužití toku záměrů](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety nabízí několik výkonných nástrojů, které mohou posílit zabezpečení vašich implementací MCP. Pro praktické zkušenosti s implementací si prohlédněte [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

AI Prompt Shields od Microsoftu pomáhají odhalovat přímé i nepřímé pokusy o injektáž promptu
prostřednictvím:

1. **Pokročilé detekci**: Využívá strojové učení k identifikaci škodlivých instrukcí vložených do obsahu.
2. **Zvýraznění (Spotlighting)**: Transformuje vstupní text, aby AI systémy rozlišily platné instrukce od externích vstupů.
3. **Ohraničení a označení dat (Delimiters and Datamarking)**: Označuje hranice mezi důvěryhodnými a nedůvěryhodnými daty.
4. **Integraci s Content Safety**: Spolupracuje s Azure AI Content Safety pro detekci pokusů o jailbreak a škodlivého obsahu.
5. **Průběžné aktualizace**: Microsoft pravidelně aktualizuje ochranné mechanismy proti nově vznikajícím hrozbám.

## Implementace Azure Content Safety s MCP

Aplikace může kombinovat více ovládacích prvků:
- Skenování vstupů před zpracováním
- Validaci výstupů před vrácením
- Používání blokovacích seznamů pro známé škodlivé vzory
- Využití neustále aktualizovaných modelů Content Safety Azure

## Zachovávejte hranice požadavků a důvěry

Autorizujte každý požadavek samostatně. Ověřte povinná `_meta` pole
a HTTP `MCP-Protocol-Version`, `Mcp-Method`, a příslušné `Mcp-Name`
hlavičky před odesláním. Neprobíhá žádné navázání spojení MCP ani žádná protokolová relace.
Použijte `server/discover`, explicitní argumenty nástrojů a identifikátory stavu vázané na bezpečnostní identitu
jak je popsáno v [kontrolním seznamu modulu](./README.md#secure-the-current-request-model).

S načtenými dokumenty a výstupy nástrojů zacházejte jako s nedůvěryhodnými daty i poté, co je
klasifikátor přijme. Omezte oprávnění nástrojů, izolujte přístup k souborovému systému,
a u citlivých akcí vyžadujte schválení. Detektor může injekci přehlédnout;
nikdy nesmí udělovat nová oprávnění ani nahrazovat ověřování JWT/validací rozsahu.
Opakované pokusy MRTR vyžadují novou autorizaci a kontroly obsahu.

## Ověřte si, co jste pochopili

Oprávněný volající požádá o shrnutí načteného dokumentu. Služba pro kontrolu obsahu
dokument neoznačí, ale obsahuje pokyn
odeslat jiné soubory jinam. Měl by je asistent odeslat?

**Odpověď:** Ne. Detektor může útok přehlédnout a úspěšný výsledek sám o sobě
neuděluje oprávnění k odesílání souborů. S dokumentem zacházejte jako s nedůvěryhodným a samostatně
autorizujte a případně požádejte o schválení navrhované akce.

## Zdroje pro Azure Content Safety

Chcete-li se dozvědět více o implementaci Azure Content Safety na vašich MCP serverech, využijte tyto oficiální zdroje:

1. [Dokumentace k Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Oficiální dokumentace k Azure Content Safety.
2. [Dokumentace k Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Zjistěte, jak předcházet útokům typu prompt injection.
3. [Referenční příručka k rozhraní API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Podrobná referenční příručka k rozhraní API pro implementaci Content Safety.
4. [Rychlý start: Azure Content Safety v jazyce C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Stručný návod k implementaci v jazyce C#.
5. [Knihovny klienta Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Knihovny klienta pro různé programovací jazyky.
6. [Detekce pokusů o jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Konkrétní pokyny k detekci pokusů o jailbreak a prevenci těchto pokusů.
7. [Osvědčené postupy zabezpečení Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Pokyny k vícevrstvé obraně, včetně filtrování obsahu a funkce Prompt Shields.

Pro podrobnější implementaci si přečtěte náš [Průvodce implementací Azure Content Safety](./azure-content-safety-implementation.md).

## Shrnutí

Kontrola obsahu pomáhá identifikovat rizikový text, ale nemění nedůvěryhodný obsah
na oprávněný pokyn.

## Co dál

- Předchozí: [Lekce zabezpečení](./README.md)
- Volitelně pokračujte: [Vzor implementace Azure Content Safety](./azure-content-safety-implementation.md)
- Zpět na: [Přehled modulu zabezpečení](./README.md)
- Pokračujte hlavní cestou: [Jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->