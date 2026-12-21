# 4&#46; labor&#58; GitHub&#45; és VS Code&#45;munkafolyamat automatizálása

Készíts MCP&#45;eszközöket, amelyek klónoznak egy kifejezetten engedélyezett GitHub&#45;tárolót, majd megnyitják
az eredményül kapott mappát a VS Code&#45;ban az MCP SDK&#45;val **2.3.0**.
Ez a lecke a következőre épül&#58; [MCP&#45;specifikáció 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).
**Szint:** Középhaladó&#46; **Időtartam:** 45–90 perc, a beállítás, a letöltések
és a felhő&#45;erőforrások létrehozásának ideje nélkül&#46;

## Tanulási célok

- Válaszd külön a modell szándékát az operátor engedélyétől&#46;
- Korlátozd a fájlrendszerhez és a folyamatokhoz való hozzáférést, mielőtt eszközöket adnál egy ügynökhöz&#46;
- Típusos eredményeket és egyértelmű végrehajtási hibákat adj vissza&#46;
- Teszteld a mellékhatással járó eszközöket valódi MCP&#45;útvonalakon, elkülönített tesztadatokkal&#46;
- Különböztesd meg a helyi oktatási kódot a hitelesített éles szolgáltatástól&#46;

## Előfeltételek

Végezd el az [1–3&#46; laborokat](../README.md#learning-path)&#46; Telepítsd a CPython&#45;t **3.13.17**
és a Gitet&#46; A szerkesztő tényleges elindításához VS Code vagy VS Code
Insiders, valamint az operátor kifejezett jóváhagyása is szükséges&#46; A hibakereséshez opcionálisan használható a debugpy
**1.8.22** és az [Inspector **2.18.0**](../inspector/README.md).
A tesztekhez nincs szükség modell&#45;előfizetésre&#46;

## Az eszközök megtervezése

Olvasd el a következőt&#58; [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)&#46; A fájl a következőket biztosítja&#58;
`git_clone_repo` és `open_in_vscode`; az átmásolt időjárás&#45;eszköz eltávolításra került&#46;
Az eszközök Pydantic&#45;modelleket adnak vissza, így az ügyfelek géppel olvasható kimenetet kapnak&#46;

Az operátor (a kiszolgálót futtató személy) egy dedikált, már létező
`MCP_WORKSPACE`&#46; Az engedélyezési lista az engedélyezett értékek kifejezett felsorolása&#46;
Minden kért mappának szigorúan ezen belülre kell feloldódnia&#46; A klónozáshoz ezenfelül
pontosan egyező HTTPS GitHub&#45;URL szükséges a következő helyen&#58; `MCP_ALLOWED_REPOSITORIES`.
A meglévő célpontokat a rendszer elutasítja&#46; A Git&#45;folyamat nem tölti le rekurzívan az almodulokat,
és időkorláttal rendelkezik&#46; A rendszer nem használ parancsértelmezőt&#46;

Egy projekt megnyitása külön mellékhatással jár&#46; Követeld meg a következőt&#58; `MCP_ALLOW_EDITOR=1`
és egy megbízható natív végrehajtható fájlt a következőben&#58; `MCP_VSCODE_EXE` vagy
`MCP_VSCODE_INSIDERS_EXE`&#46; Az eszközök nem alakítanak egy modell által megadott útvonalat
parancsértelmezőnek szánt paranccsá, és nem támaszkodnak a Windows fájltársításaira&#46;

Az olyan megjegyzés, mint például a `destructiveHint: false` leíró metaadat, nem pedig
engedélyezési jogosultság&#46; Egy hitelesített telepítéshez továbbra is felhasználónkénti
jogosultságokra és megerősítési folyamatra van szükség a klónozás vagy a szerkesztő elindítása előtt&#46;

## A példa futtatása

Kövesd a [példa pontos beállítási lépéseit és parancsait](code/github_mcp_server/README.md).
Alapértelmezés szerint az eszközök felderítése működik, de mindkét eszköz megtagadja a mellékhatások végrehajtását&#46; Tartsd meg ezt
az alapértelmezést a sémák és a hibaválaszok Inspectorban való áttekintése közben&#46;
Próbáld ki a következőt&#58; `git_clone_repo` egy HTTPS GitHub&#45;URL&#45;lel és egy új relatív mappával,
az engedélyezési lista beállítása nélkül&#46; Várhatóan hibaüzenetet kapsz, amely szerint a tároló nincs
a következőben&#58; `MCP_ALLOWED_REPOSITORIES`; a klónozásnak nem szabad elindulnia&#46;

A desktop Agent Builderben vagy a Copilot ügynökmódjában add hozzá kézzel a helyi
Streamable HTTP&#45;végpontot, vagy állítsd be a stdio&#45;folyamatot&#46; Csak olyan gazdagép&#45;
verziót használj, amely támogatja a célprotokollt, és csak a kívánt eszközöket hagyd jóvá&#46;
Válassz egy, a fiókodban elérhető modellt; ne hagyatkozz egy régi workshopban szereplő modellnévre&#46;
&#45;

Miután az operátor beállította a munkaterületet, a tárolók engedélyezési listáját és a szerkesztőt,
például ezt a promptot használhatod&#58;

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Az eszközpromptok nem helyettesítik a gazdagép által kikényszerített megerősítést&#46; Ne adj meg
hitelesítő adatokat, és ne futtasd ezt a promptot valódi tárolón automatizált
ellenőrzés közben&#46;

## Tesztelés külső módosítások nélkül

A következőből&#58; [modulgyökér validációs környezete](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

A Git&#45;teszt létrehoz és klónoz egy ideiglenes helyi tárolót&#46; Csak a távoli
GitHub&#45;forrást helyettesíti, így a tényleges Git&#45; és fájlrendszer&#45;műveletek
a tesztadatokon futnak&#46; A szerkesztőteszt rögzíti a pontos natív folyamatindítási hívást,
anélkül, hogy megnyitna egy alkalmazást&#46; Az ismételt célponttal, érvénytelen URL&#45;lel, útvonalon való kilépéssel,
jogosultsággal és időtúllépéssel kapcsolatos esetek egyértelmű hibákat adnak vissza az MCP&#45;n keresztül&#46;

Ezek a tesztek nem bizonyítják, hogy valódi GitHub&#45;klónozás vagy asztali grafikus felület működik&#46; Ilyen
ellenőrzéseket csak külön engedéllyel, erre a célra kijelölt mappában végezz&#46; Lásd a
[éles környezetre vonatkozó korlátozásokat](../README.md#connect-and-deploy-safely) az üzembe helyezés előtt
minden olyan szolgáltatás esetén, amely folyamatokat indít&#46;

## Ellenőrzés és hibaelhárítás

Miért nem jelent elegendő engedélyt a példaprompt? A modell kérhet
egy eszközt, de a kiszolgáló érvényesíti a munkaterületre, az URL&#45;ek engedélyezési listájára és a szerkesztőre vonatkozó
korlátozásokat; az éles gazdagépnek felhasználónkénti megerősítésre is szüksége van&#46; Ha egy hívást
a jóváhagyást követően elutasít a rendszer, ellenőrizd a pontos URL&#45;t, a meglévő munkaterületet és
a relatív mappát a [példa útmutatásai alapján](code/github_mcp_server/README.md#troubleshooting).

## A workshop eredményei

Gyakoroltad a modellválasztást, a modern eszközfelderítést, a böngésző&#45;automatizálást,
a típusos időjárási képességeket és a jogosultságokat figyelembe vevő munkafolyamat&#45;eszközöket&#46;
Előző&#58; [3&#46; labor&#58; Időjárási kiszolgáló készítése és hibakeresése](../lab3/README.md).
Folytatás&#58;
[11&#46; modul](../../11-MCPServerHandsOnLabs/README.md), vagy tekintsd át újra a
[10&#46; modul áttekintését](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->