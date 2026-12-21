# Case Study: Aktualizácia položiek Azure DevOps z údajov YouTube pomocou MCP

> **Upozornenie:** Existujú online nástroje a správy, ktoré môžu automatizovať proces aktualizácie položiek Azure DevOps údajmi z platforiem, ako je YouTube. Nasledujúci scenár je poskytnutý čisto ako ukážka použitia na ilustráciu, ako možno nástroje MCP použiť na úlohy automatizácie a integrácie.

## Prehľad

Táto prípadová štúdia demonštruje jeden príklad toho, ako možno Model Context Protocol (MCP) a jeho nástroje využiť na automatizáciu procesu aktualizácie pracovných položiek Azure DevOps (ADO) s informáciami získanými z online platforiem, ako je YouTube. Opísaný scenár je iba jednou ukážkou širších možností týchto nástrojov, ktoré je možné prispôsobiť mnohým podobným potrebám automatizácie.

Táto lekcia sa zameriava na [Špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút, bez započítania času na nastavenie a
zabezpečenia. Dokončite [prípad dokumentácie](./docs-mcp/README.md) a
preskúmajte [zabezpečenie MCP](../02-Security/README.md). Nasledujúce cvičenie je
návrhom na papieri: nie sú potrebné žiadne účty ani úpravy. Pracovná položka je
záznam Azure DevOps a jej revízia označuje verziu, ktorú ste si prečítali.

## Ciele vzdelávania

- Sledujte údaje z pracovnej položky cez nástroj prehliadača až po navrhovanú úpravu.
- Vysvetlite, prečo sú kontroly schválenia a revízie dôležité pri operácii zápisu.

V tomto príklade sleduje Odborník online relácie pomocou položiek ADO, pričom každá položka obsahuje URL adresu videa YouTube. Využitím nástrojov MCP môže Odborník udržiavať položky ADO aktuálne s najnovšími metrikami videa, ako je počet zobrazení, opakovateľným a automatizovaným spôsobom. Tento prístup je možné zobecniť na ďalšie prípady použitia, kde je potrebné integrovať informácie z online zdrojov do ADO alebo iných systémov.

## Scenár

Odborník je zodpovedný za sledovanie dosahu online relácií a angažovanosti komunity. Každá relácia je zaznamenaná ako pracovná položka ADO v projekte „DevRel“ a pracovná položka obsahuje pole pre URL videa YouTube. Na presné hlásenie dosahu relácie potrebuje Odborník aktualizovať položku ADO aktuálnym počtom zobrazení videa a dátumom získania týchto informácií.

## Použité nástroje

Toto je koncepčný pracovný postup pre externú službu, nie spustiteľná ukážka.
Ich podpora cieľovej revízie protokolu tu nebola overená.
Riaďte sa ich pokynmi na nastavenie a pred pripojením overte kompatibilitu.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Umožňuje programatický prístup a aktualizácie pracovných položiek ADO cez MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizuje prehliadačové akcie na extrakciu živých údajov z webových stránok, ako sú štatistiky videozáznamov YouTube.

## Postup krok za krokom

1. **Identifikujte položku ADO**: Začnite ID pracovnej položky ADO (napr. 1234) v projekte „DevRel“.
2. **Získajte URL adresu YouTube**: Pomocou nástroja Azure DevOps MCP získajte URL adresu YouTube z pracovnej položky.
3. **Získajte počet zhliadnutí videa**: Pomocou nástroja Playwright MCP prejdite na URL adresu YouTube a zistite aktuálny počet zhliadnutí.
4. **Skontrolujte a aktualizujte položku ADO**: Zobrazte získaný počet, zdrojovú URL adresu,
   čas získania a navrhovanú zmenu poľa na schválenie pred zápisom
   prostredníctvom nástroja Azure DevOps. Zachovajte nesúvisiaci obsah pracovnej položky a
   použite kontrolu revízie API, aby ste zabránili prepísaniu súbežných úprav. Ak
   počet zhliadnutí nemožno spoľahlivo zistiť, nahláste ho ako nedostupný namiesto toho, aby ste
   vymysleli hodnotu alebo zapísali nulu.

## Príklad výzvy

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid diagram toku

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

## Technická implementácia

- **Orchestrácia**: Hostiteľská aplikácia alebo agent koordinuje samostatných klientov MCP
  pre Azure DevOps a Playwright. MCP poskytuje prístup ku každému serveru a k jeho
  nástrojom; samo osebe neplánuje pracovné postupy ani neurčuje jeden server ako orchestrátor.
- **Hranica dôvery**: Považujte stránky v prehliadači a text pracovných položiek za nedôveryhodné údaje,
  nie za pokyny. Obmedzte navigáciu v prehliadači na očakávaný verejný zdroj videa
  a udeľte iba tie oprávnenia k pracovnej položke, ktoré sú potrebné na schválenú úpravu.
- **Automatizácia**: Proces možno spustiť manuálne alebo naplánovať jeho spúšťanie v pravidelných intervaloch, aby položky ADO zostali aktuálne.
- **Rozšíriteľnosť**: Rovnaký postup možno rozšíriť a aktualizovať položky ADO o ďalšie online metriky (napr. lajkami, komentármi) alebo metrikami z iných platforiem.

## Precvičujte a overujte

Bez pripojenia k žiadnej z oboch služieb navrhnite aktualizáciu položky `1234`:
uveďte URL adresu zdroja, zistený počet, čas jeho získania a položkovú
revíziu. Použite vymyslené hodnoty a označte ich ako také. Ak počet chýba,
váš návrh má uvádzať „unavailable“ a nemá sa vykonať žiadna aktualizácia. Ak sa revízia
po jej prečítaní zmenila, prečítajte ju znova a získajte schválenie upraveného návrhu.
Pri prípadnej implementácii v reálnom prostredí pred povolením zápisov overte, či vybraný nástroj podporuje
kontrolu revízie; ak ju nepodporuje, nepokračujte s nechránenou
aktualizáciou.

## Zhrnutie

- **Efektívnosť**: Znižuje manuálnu námahu advokátov automatizáciou získavania a aktualizácie metrík videí.
- **Cieľ presnosti**: Zaznamenajte pozorovaný počet a čas získania, namiesto
  tvrdenia, že ide o presnú aktuálnu metriku. Zmeny rozloženia stránky, skrátené počty a
  nedostupný obsah môžu znemožniť extrakciu; ak je k dispozícii, uprednostnite autorizované štruktúrované
  dátové API.
- **Opakovateľnosť**: Poskytuje opakovateľný pracovný postup pre podobné scenáre zahŕňajúce iné zdroje údajov alebo metriky.

## Odkazy

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Čo ďalej

- Predchádzajúca voliteľná prípadová štúdia: [Cestovné kancelárie](./travelagentsample.md)
- Nasledujúca voliteľná prípadová štúdia: [Správa rozhraní API](./apimsample.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->