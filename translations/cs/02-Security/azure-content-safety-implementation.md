# Implementace Azure Content Safety s MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28][mcp-spec].
Použijte aktuální [požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [oficiální osvědčené bezpečnostní postupy](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Popisuje integrační vzor, nikoli spustitelnou implementaci sady Azure SDK.
S doprovodnou ukázkou místní autorizace se nenasazují žádné prostředky Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenční návrh pro středně pokročilé. **Odhadovaný čas:** 20 minut,
bez započítání přípravy.

**Předpoklady:** Přečtěte si [koncepty Azure Content Safety](./azure-content-safety.md)
a absolvujte [lekci zabezpečení](./README.md). **Middleware** je kód, který
běží jako součást zpracování požadavku; **klasifikátor** analyzuje obsah z hlediska
potenciálních rizik. Výsledek klasifikátoru neuděluje oprávnění. Viz
[pokročilé termíny](./README.md#terms-for-the-advanced-references) pro OAuth
pojmy požadavků. Tato stránka popisuje, kam kontroly patří; nejde o spustitelnou
implementaci Azure SDK. K nastavení služby použijte odkazovaný rychlý start Azure.

## Cíle výuky

Po přečtení této příručky k návrhu budete schopni:

- Umístěte kontrolu obsahu a autorizaci do toku požadavku.
- Popište, co dělat, když vyprší časový limit požadované kontroly.

> **OWASP MCP řešené riziko**: [MCP06 - Zneužití průtoku záměrů (Intent Flow Subversion)](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Pro posílení bezpečnosti MCP proti injektáži výzev, otravování nástrojů a dalším specifickým zranitelnostem AI se důrazně doporučuje integrace Azure Content Safety. Tento průvodce implementací je v souladu s workshopem [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrace s MCP serverem

Pro integraci Azure Content Safety s vaším MCP serverem přidejte filtr bezpečnosti obsahu jako middleware do pipeline zpracování požadavků:

1. Inicializujte filtr při spuštění serveru.
2. Ověřujte každý požadavek, validujte rozsahy a argumenty a kontrolujte jeho
   `Host`, `Origin`, vyhrazené `_meta`, a zrcadlené hlavičky HTTP.
3. Před spuštěním nástroje zkontrolujte nedůvěryhodný obsah. Oprávnění k operacím ponechte
   nezávislá na rozhodnutí klasifikátoru obsahu.
4. Před vrácením zkontrolujte odchozí obsah, včetně obsahu získaného
   z navazujících nástrojů. Zachovejte protokolovou `resultType` obálku.
5. Zaznamenávejte redigované bezpečnostní události a upozorňujte na porušení zásad, aniž byste
   zaznamenávali tokeny, osobní údaje nebo nezpracovaný citlivý obsah.
6. Při selhání kontroly zastavte chráněnou akci a vraťte jasnou
   chybu. Nikdy nepokračujte, jako by bezpečnostní kontrola prošla.

MCP `2026-07-28` nemá inicializační handshake ani protokolovou relaci. Použijte
`server/discover` a explicitní argumenty nebo úchyty vázané na identitu principála. V případě
MRTR znovu autorizujte a při každém opakování zkontrolujte obsah; ověřte chráněné
`requestState` před použitím. Viz
[kontrolní seznam modelu požadavků](./README.md#secure-the-current-request-model).

Kontrola obsahu může pomoci odhalit nebezpečný nebo útočný text, ale nemůže
zaručit odhalení otravy nástrojů, exfiltrace dat nebo škodlivého obsahu.
Používejte kontroly integrity nástrojů, řízení přístupu a zpracování výstupu jako samostatné
obrany.

## Kontrola cesty při selhání

Předpokládejme, že u kontrolní služby vyprší časový limit dříve, než nástroj provede akci
kterou podle vašich zásad musí zkontrolovat. Zastavte tuto akci a vraťte
explicitní chybu namísto toho, abyste vypršení časového limitu považovali za úspěšný výsledek. Opakujte pouze
až bude nový požadavek autorizován a kontrola úspěšně dokončena.

## Nejlepší postupy pro integraci Azure Content Safety

1. **Vlastní seznamy blokování**: Vytvářejte vlastní seznamy blokování speciálně pro vzory injektáže MCP
2. **Nastavení úrovně závažnosti**: Upravte prahové hodnoty závažnosti podle konkrétního použití a míry přijatelného rizika
3. **Komplexní pokrytí**: Provádějte kontroly bezpečnosti obsahu u všech vstupů a výstupů
4. **Ukládání do mezipaměti**: Výsledky kontroly indexujte podle obsahu, zásad/verze modelu a
   hranice tenanta. U výsledků MCP respektujte `ttlMs`/`cacheScope` pro výsledky MCP; znovu nepoužívejte
   obsah ani autorizační rozhodnutí uložená v mezipaměti jiného principála.
5. **Chování při selhání**: U operací vyžadujících kontrolu postupujte při selhání bezpečně
   v případě vypršení časového limitu služby nebo její nedostupnosti; vraťte výslovnou chybu
6. **Zpětná vazba od uživatelů**: Jasně informujte uživatele, když je obsah z bezpečnostních důvodů zablokován
7. **Průběžné zlepšování**: Pravidelně aktualizujte seznamy blokování a vzory podle nově vznikajících hrozeb

Klasifikátory spolehlivě nezabrání každé injekci do promptu. Přijatý
obsah považujte za nedůvěryhodný, uplatňujte princip nejnižších oprávnění a přístup k souborovému systému izolujte až po
vyřešení symbolických odkazů. U citlivých akcí vždy vyžadujte lidské schválení.

## Další zdroje

### OWASP MCP bezpečnostní doporučení
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexní OWASP MCP Top 10 s implementací Azure
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Podrobné vzory mitigace injektáže výzev
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Praktický Camp 3: I/O Security pokrývá bezpečnost obsahu

### Dokumentace Azure
- [Přehled Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Dokumentace Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Rychlý start Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Shrnutí

Kontrolujte obsah jako samostatnou vrstvu a zastavte chráněné akce, pokud požadovaná
kontrola selže. Pokračujte v autorizaci požadavků a omezujte přístup k nástrojům.

## Co dál

- Předchozí: [Koncepty Azure Content Safety](./azure-content-safety.md)
- Zpět na: [Lekce zabezpečení](./README.md)
- Pokračujte v hlavní cestě: [Jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->