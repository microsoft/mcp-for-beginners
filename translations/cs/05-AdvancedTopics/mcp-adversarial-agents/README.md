# Adversariální uvažování více agentů s MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17**, `mcp` **2.3.0**, a `openai` **3.44.0**, připnuté v souboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaná doba 60–120 minut**, bez započítání nastavení, stahování
a zřizování cloudových prostředků. Dokončete [Modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Adversariální zde znamená, že agenti záměrně zvažují protichůdné argumenty;
nedává jim to oprávnění obcházet bezpečnostní opatření nástrojů.
Výchozí stav je srovnávací přístup, například odpovídání na stejné otázky
pomocí jednoho agenta, vůči němuž vyhodnocujete debatu.

## Výukové cíle

- Přiřaďte nezávislým agentům protichůdné role v uvažování nad společnými důkazy MCP.
- Zachovejte původ informací a zároveň oddělte konverzaci každého agenta.
- Přidejte omezený krok posuzovatele, který uvede míru nejistoty.
- Rozlišujte shodu v debatě od správnosti a zásady používání nástrojů vynucujte centrálně.

## Prozkoumejte příklad

Funkce [debate](../../../../05-AdvancedTopics/samples/debate.py) využívá aktuální SDK poskytovatele a
oficiální server MCP `Client`. Získává stejné důkazy pouze ke čtení prostřednictvím
`route_query`, a poté je předává dvěma nezávislým voláním Responses:

| Role | Pokyn |
| --- | --- |
| Pro | Argumentujte ve prospěch tvrzení, uveďte zdroj a míru nejistoty |
| Proti | Argumentujte proti tvrzení na základě stejných důkazů |
| Posuzovatel | Porovnejte oba argumenty s důkazy; shoda není důkazem |

`asyncio.TaskGroup` omezuje dvě paralelní úlohy argumentace a ruší souběžnou úlohu
v případě selhání jedné z nich. Výsledky posuzuje třetí, samostatné volání poskytovatele.
Výstup každého argumentu je omezen na 400 tokenů; výstup posuzovatele na 500 tokenů.
Nedochází k rekurzivnímu spouštění agentů ani k neomezené debatní smyčce.

Důkazy pocházejí z výslovně uvedeného syntetického testovacího příkladu v souboru
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Nejsou vydávány za
aktuální počasí ani se nepoužívají jako náhrada v případě selhání poskytovatele. Pro živé výzkumné
cvičení záměrně nahraďte tento příklad
[otestovaným vyhledávacím serverem](../web-search-mcp/README.md)a zachovejte adresy URL i data.

## Spuštění a testování

V `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test volá `debate` se skutečným moderním klientem MCP a napodobeným
poskytovatelem. Ověřuje sdílené důkazy, protichůdné role, samostatná volání,
vstup posuzovatele, limity výstupu a zpracování selhání. Most
[Foundry](../mcp-foundry-agent-integration/README.md) zajišťuje postup pro
nasazení a přihlašovací údaje pro živou hostitelskou aplikaci.

Chcete-li z této hostitelské aplikace spustit debatu, předejte jí nakonfigurovaného klienta poskytovatele,
`Client(..., mode="2026-07-28")`, název nasazení a omezené tvrzení.
Přihlašovací údaje poskytovatele uchovávejte mimo výzvy a argumenty nástrojů.
Místní testy neověřují debaty se živými modely ani nepotvrzují zlepšení
kvality či chování cloudového účtování. K jejich vyhodnocení jsou potřeba přihlašovací údaje
a vyhodnocovací datová sada.

## Omezení a bezpečnost

Dva agenti mohou sdílet stejný mylný předpoklad. Posuzovatel může dát přednost plynulému textu
před důkazy. Vyhodnoťte tento přístup ve srovnání s výchozím stavem jednoho agenta pomocí
otázek se známou odpovědí, kontroly citací a lidského posouzení. Měřte také dodatečnou
latenci a náklady, nejen chybovost.

Přístup k nástrojům zůstává rozhodnutím o zásadách hostitelského/serveru. Protichůdné role neudělují
oprávnění spouštět kód, procházet soukromé zdroje ani obcházet schvalování.
Tento příklad záměrně nezpřístupňuje žádný nástroj pro libovolné spouštění kódu.
Získaný text zůstává nedůvěryhodnými daty, i když jej citují oba agenti.

MCP nemá protokolovou relaci, která by implicitně sdílela historii agentů. Tato
funkce předává samostatným voláním poskytovatele explicitní balíček důkazů.
Pokud ukládáte artefakty debaty, svážte identifikátory s ověřenou identitou uživatele,
omezujte dobu uchovávání a při čtení znovu ověřujte oprávnění.

## Cvičení

Vytvořte malou vyhodnocovací sadu obsahující nejednoznačná a nepravdivá tvrzení. Porovnejte
výsledky jednoho agenta, debaty a lidského posouzení. Přidejte případ selhání poskytovatele
a ověřte, že aplikace oznámí selhání, místo aby vytvořila
argument nebo prohlásila, že panuje shoda.

## Ověření a rekapitulace

Je tvrzení dokázané, pokud oba agenti souhlasí? Ne. Mohou sdílet mylný předpoklad
nebo zavádějící důkazy. Nezávisle ověřte zdroje a porovnejte debatu
s výchozím stavem; hostitel nadále vynucuje stejná oprávnění nástrojů.

## Co dál

**Předchozí:** [funkce protokolu](../mcp-protocol-features/README.md) ·
**Další:** Přejděte zpět na [přehled pokročilých témat](../README.md) a vyberte si jiné téma.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->