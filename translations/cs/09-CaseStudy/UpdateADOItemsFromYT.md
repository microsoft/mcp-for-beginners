# Případová studie: Aktualizace položek Azure DevOps z dat YouTube pomocí MCP

> **Prohlášení:** Existují online nástroje a reporty, které dokážou automatizovat proces aktualizace položek Azure DevOps s daty z platforem jako YouTube. Následující scénář je poskytnut čistě jako ukázkový případ použití, který ilustruje, jak lze nástroje MCP použít pro úkoly automatizace a integrace.

## Přehled

Tato případová studie demonstruje jeden příklad, jak lze Model Context Protocol (MCP) a jeho nástroje použít k automatizaci procesu aktualizace pracovních položek Azure DevOps (ADO) s informacemi získanými z online platforem, jako je YouTube. Popisovaný scénář je pouze jednou ilustrací širších schopností těchto nástrojů, které lze přizpůsobit mnoha podobným automatizačním potřebám.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Čas:** 20–40 minut, bez započítání nastavení a
zřizování. Dokončete [dokumentační případ](./docs-mcp/README.md) a
projděte si [zabezpečení MCP](../02-Security/README.md). Níže uvedené cvičení je
návrhové cvičení na papíře: nejsou vyžadovány žádné účty ani úpravy. Pracovní položka je
záznam Azure DevOps a jeho revize označuje verzi, kterou čtete.

## Cíle výuky

- Sledujte data z pracovní položky přes nástroj prohlížeče až k navržené úpravě.
- Vysvětlete, proč jsou kontroly schválení a revizí důležité při operaci zápisu.

V tomto příkladu sleduje Advocate online sezení pomocí položek ADO, kde každá položka obsahuje URL videa YouTube. Využitím nástrojů MCP může Advocate udržovat položky ADO aktuální s nejnovějšími metrikami videí, jako je počet zhlédnutí, opakovatelným a automatizovaným způsobem. Tento přístup lze zobecnit i na jiné případy, kde je potřeba integrovat informace z online zdrojů do ADO nebo jiných systémů.

## Scénář

Advocate je odpovědný za sledování dopadu online sezení a komunitních zapojení. Každé sezení je zaznamenáno jako pracovní položka ADO v projektu 'DevRel' a pracovní položka obsahuje pole pro URL videa YouTube. Pro přesné vykázání dosahu sezení musí Advocate aktualizovat položku ADO o aktuální počet zhlédnutí videa a datum, kdy byla tato informace získána.

## Použité nástroje

Jde o koncepční pracovní postup pro externí službu, nikoli o spustitelný příklad.
Jejich podpora cílové revize protokolu zde nebyla ověřena.
Před připojením postupujte podle jejich pokynů k nastavení a ověřte kompatibilitu.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Umožňuje programový přístup a aktualizace pracovních položek ADO přes MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizuje akce v prohlížeči pro získání živých dat z webových stránek, jako jsou statistiky videí YouTube.

## Postup krok za krokem

1. **Určete položku ADO**: Začněte ID pracovní položky ADO (např. 1234) v projektu „DevRel“.
2. **Získejte URL YouTube**: Použijte nástroj Azure DevOps MCP k získání URL YouTube z pracovní položky.
3. **Extrahujte počet zhlédnutí videa**: Použijte nástroj Playwright MCP k otevření URL YouTube a zjištění aktuálního počtu zhlédnutí.
4. **Zkontrolujte a aktualizujte položku ADO**: Zobrazte načtený počet zhlédnutí, zdrojovou URL,
   čas načtení a navrhovanou změnu pole ke schválení před zápisem
   prostřednictvím nástroje Azure DevOps. Zachovejte nesouvisející obsah pracovní položky a
   použijte kontrolu revize API, abyste zabránili přepsání souběžných úprav. Pokud
   počet zhlédnutí nelze spolehlivě zjistit, uveďte, že není k dispozici, místo abyste
   vymýšleli hodnotu nebo zapisovali nulu.

## Ukázkový prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Technická implementace

- **Orchestrace**: Hostitelská aplikace nebo agent koordinuje samostatné MCP
  klienty pro Azure DevOps a Playwright. MCP poskytuje přístup ke každému serveru a jeho
  nástrojům; samo o sobě neplánuje pracovní postupy ani neurčuje, který server je orchestrátorem.
- **Hranice důvěry**: Považujte stránky v prohlížeči a text pracovních položek za nedůvěryhodná data,
  nikoli za pokyny. Omezte navigaci v prohlížeči na očekávaný veřejný zdroj videa
  a udělte pouze ta oprávnění k pracovním položkám, která jsou nezbytná pro schválenou úpravu.
- **Automatizace**: Proces lze spustit ručně nebo naplánovat jeho pravidelné spouštění, aby byly položky ADO stále aktuální.
- **Rozšiřitelnost**: Stejný vzor lze rozšířit o aktualizaci položek ADO pomocí dalších online metrik (např. lajků, komentářů) nebo z jiných platforem.

## Procvičování a kontrola

Bez připojení k žádné z těchto služeb napište návrh aktualizace položky `1234`:
uveďte zdrojovou URL, zjištěný počet, čas jeho získání a revizi položky.
Použijte smyšlené hodnoty a označte je jako takové. Pokud počet chybí,
váš návrh má uvádět „unavailable“ a nesmí provést žádnou aktualizaci. Pokud se revize
po přečtení změnila, přečtěte ji znovu a vyžádejte si schválení upraveného návrhu.
Pokud se rozhodnete pro volitelné nasazení v ostrém provozu, před povolením zápisů ověřte, zda vybraný nástroj podporuje
kontrolu revize; pokud ne, nepokračujte v
nechráněné aktualizaci.

## Shrnutí

- **Efektivita**: Snižuje množství ruční práce pro zástupce automatizací získávání a aktualizace metrik videa.
- **Cíl přesnosti**: Zaznamenejte zjištěný počet a dobu načítání, místo abyste
  tvrdili, že jde o přesnou aktuální metriku. Změny rozvržení stránky, zkrácené počty a
  nedostupný obsah mohou zabránit extrakci; pokud je k dispozici, upřednostněte autorizované strukturované
  datové API.
- **Opakovatelnost**: Poskytuje opakovaně použitelný pracovní postup pro podobné scénáře zahrnující jiné zdroje dat nebo metriky.

## Reference

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Co dál

- Předchozí volitelná případová studie: [Cestovní kanceláře](./travelagentsample.md)
- Následující volitelná případová studie: [Správa API](./apimsample.md)
- Zpět na: [Přehled případových studií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->