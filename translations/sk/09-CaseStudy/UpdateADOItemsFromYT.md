# Case Study: Aktualizácia položiek Azure DevOps z údajov YouTube pomocou MCP

> **Upozornenie:** Existujú online nástroje a správy, ktoré môžu automatizovať proces aktualizácie položiek Azure DevOps údajmi z platforiem, ako je YouTube. Nasledujúci scenár je poskytnutý čisto ako ukážka použitia na ilustráciu, ako možno nástroje MCP použiť na úlohy automatizácie a integrácie.

## Prehľad

Táto prípadová štúdia demonštruje jeden príklad toho, ako možno Model Context Protocol (MCP) a jeho nástroje využiť na automatizáciu procesu aktualizácie pracovných položiek Azure DevOps (ADO) s informáciami získanými z online platforiem, ako je YouTube. Opísaný scenár je iba jednou ukážkou širších možností týchto nástrojov, ktoré je možné prispôsobiť mnohým podobným potrebám automatizácie.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút, bez započítania prípravy a
zriaďovania. Dokončite [prípad z dokumentácie](./docs-mcp/README.md) a
preskúmajte [bezpečnosť MCP](../02-Security/README.md). Nasledujúce cvičenie je
návrhom na papieri: nie sú potrebné žiadne účty ani úpravy. Pracovná položka je
záznam Azure DevOps a jej revízia označuje verziu, ktorú čítate.

## Ciele vzdelávania

- Sledujte tok údajov z pracovnej položky cez nástroj prehliadača a späť k navrhovanej úprave.
- Vysvetlite, prečo sú kontroly schválenia a revízií dôležité pri operácii zápisu.

V tomto príklade sleduje Odborník online relácie pomocou položiek ADO, pričom každá položka obsahuje URL adresu videa YouTube. Využitím nástrojov MCP môže Odborník udržiavať položky ADO aktuálne s najnovšími metrikami videa, ako je počet zobrazení, opakovateľným a automatizovaným spôsobom. Tento prístup je možné zobecniť na ďalšie prípady použitia, kde je potrebné integrovať informácie z online zdrojov do ADO alebo iných systémov.

## Scenár

Odborník je zodpovedný za sledovanie dosahu online relácií a angažovanosti komunity. Každá relácia je zaznamenaná ako pracovná položka ADO v projekte „DevRel“ a pracovná položka obsahuje pole pre URL videa YouTube. Na presné hlásenie dosahu relácie potrebuje Odborník aktualizovať položku ADO aktuálnym počtom zobrazení videa a dátumom získania týchto informácií.

## Použité nástroje

Toto je koncepčný pracovný postup pre externú službu, nie spustiteľná ukážka.
Podpora cieľovej revízie protokolu z ich strany tu nebola overená.
Postupujte podľa ich pokynov na nastavenie a pred pripojením overte kompatibilitu.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Umožňuje programatický prístup a aktualizácie pracovných položiek ADO cez MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizuje prehliadačové akcie na extrakciu živých údajov z webových stránok, ako sú štatistiky videozáznamov YouTube.

## Postup krok za krokom

1. **Identifikujte položku ADO**: Začnite ID pracovnej položky ADO (napr. 1234) v projekte „DevRel“.
2. **Získajte adresu URL YouTube**: Pomocou nástroja Azure DevOps MCP získajte adresu URL YouTube z pracovnej položky.
3. **Získajte počet zhliadnutí videa**: Pomocou nástroja Playwright MCP prejdite na adresu URL YouTube a zistite aktuálny počet zhliadnutí.
4. **Skontrolujte a aktualizujte položku ADO**: Zobrazte získaný počet, zdrojovú adresu URL,
   časovú pečiatku získania a navrhovanú zmenu poľa na schválenie pred zápisom
   prostredníctvom nástroja Azure DevOps. Zachovajte nesúvisiaci obsah pracovnej položky a
   použite kontrolu revízie rozhrania API, aby ste predišli prepísaniu súbežných úprav. Ak
   počet zhliadnutí nemožno spoľahlivo zistiť, oznámte, že nie je k dispozícii, namiesto toho, aby ste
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
  pre Azure DevOps a Playwright. MCP poskytuje prístup k nástrojom každého servera;
  samo osebe však neplánuje pracovné postupy ani neurčuje jeden server ako orchestrátor.
- **Hranica dôvery**: Stránky prehliadača a text pracovných položiek považujte za nedôveryhodné údaje,
  nie za pokyny. Navigáciu v prehliadači obmedzte na očakávaný verejný zdroj videa
  a udeľte iba tie oprávnenia k pracovným položkám, ktoré sú potrebné na schválenú úpravu.
- **Automatizácia**: Proces možno spustiť manuálne alebo naplánovať jeho pravidelné spúšťanie, aby položky ADO zostali aktuálne.
- **Rozšíriteľnosť**: Rovnaký postup možno rozšíriť tak, aby aktualizoval položky ADO aj o ďalšie online metriky (napr. označenia Páči sa mi to, komentáre) alebo z iných platforiem.

## Precvičovanie a kontrola

Bez pripojenia k žiadnej z týchto služieb napíšte návrh aktualizácie položky `1234`:
uveďte URL zdroja, zistený počet, čas jeho získania a jej
revíziu. Použite vymyslené hodnoty a označte ich ako také. Ak počet chýba,
v návrhu uveďte „nedostupné“ a nevykonajte žiadnu aktualizáciu. Ak sa revízia
po jej prečítaní zmenila, prečítajte ju znova a získajte schválenie upraveného návrhu.
Ak sa rozhodnete pre voliteľnú implementáciu v reálnom prostredí, pred povolením zápisov overte, či vybraný nástroj podporuje
kontrolu revízie; ak ju nepodporuje, nepokračujte v
nechránenej aktualizácii.

## Zhrnutie

- **Efektívnosť**: Znižuje manuálnu námahu zástancov automatizáciou získavania a aktualizácie metrík videa.
- **Cieľ presnosti**: Zaznamenajte zistený počet a čas načítania, namiesto
  tvrdenia, že ide o presnú aktuálnu metriku. Zmeny rozloženia stránky, skrátené počty a
  nedostupný obsah môžu znemožniť extrakciu; ak je k dispozícii, uprednostnite autorizované štruktúrované
  dátové rozhranie API.
- **Opakovateľnosť**: Poskytuje opakovane použiteľný postup pre podobné scenáre zahŕňajúce iné zdroje údajov alebo metriky.

## Odkazy

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Čo ďalej

- Predchádzajúca voliteľná prípadová štúdia: [Cestovné kancelárie](./travelagentsample.md)
- Nasledujúca voliteľná prípadová štúdia: [Správa API](./apimsample.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->