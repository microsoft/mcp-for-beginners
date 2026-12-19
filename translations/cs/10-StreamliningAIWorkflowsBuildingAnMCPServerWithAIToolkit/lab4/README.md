# Laboratoř 4: Automatizujte pracovní postup GitHubu a VS Code

Vytvořte nástroje MCP, které klonují výslovně schválený repozitář GitHubu a otevřou
výslednou složku ve VS Code pomocí MCP SDK **2.3.0**.
Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Středně pokročilá. **Doba:** 45–90 minut, bez započítání přípravy, stahování
a zřizování cloudových prostředků.

## Cíle výuky

- Rozlišovat mezi záměrem modelu a oprávněním operátora.
- Omezit přístup k souborovému systému a procesům ještě před přidáním nástrojů agentovi.
- Vracívat typované výsledky a explicitní chyby při provádění.
- Testovat nástroje s vedlejšími účinky prostřednictvím skutečných tras MCP s izolovanými testovacími daty.
- Rozlišovat mezi místním výukovým kódem a ověřenou produkční službou.

## Předpoklady

Dokončete [laboratoře 1–3](../README.md#learning-path). Nainstalujte CPython **3.13.17**
a Git. Ke skutečnému spuštění editoru je navíc potřeba VS Code nebo VS Code
Insiders a výslovný souhlas operátora. Ladění používá volitelný balíček debugpy
**1.8.22** a [Inspector **2.18.0**](../inspector/README.md).
Pro testy není potřeba předplatné žádného modelu.

## Návrh nástrojů

Prohlédněte si [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Poskytuje
`git_clone_repo` a `open_in_vscode`; zkopírovaný nástroj pro počasí byl odstraněn.
Nástroje vracejí modely Pydantic, takže klienti dostávají strojově čitelný výstup.

Operátor ((osoba, která spouští server)) nastaví vyhrazený existující
`MCP_WORKSPACE`. Seznam povolených hodnot představuje výslovně určenou sadu povolených položek.
Každá požadovaná složka musí být po striktním vyhodnocení umístěna uvnitř něj. Klonování navíc
vyžaduje přesnou HTTPS adresu URL GitHubu v `MCP_ALLOWED_REPOSITORIES`.
Existující cíle jsou odmítnuty. Proces Git nerekurzuje do podmodulů
a má omezený časový limit. Nepoužívá se shell.

Otevření projektu je samostatný vedlejší účinek. Vyžadujte `MCP_ALLOW_EDITOR=1`
a důvěryhodný nativní spustitelný soubor v `MCP_VSCODE_EXE` nebo
`MCP_VSCODE_INSIDERS_EXE`. Nástroje nepřevádějí cestu zadanou modelem na
příkaz shellu ani nespoléhají na přiřazení souborů ve Windows.

Anotace, jako je `destructiveHint: false` , jsou popisná metadata, nikoli
oprávnění. Ověřené nasazení stále vyžaduje oprávnění pro jednotlivé uživatele
a potvrzovací postup před klonováním nebo spuštěním editoru.

## Spuštění ukázky

Postupujte podle [přesného nastavení a příkazů ukázky](code/github_mcp_server/README.md).
Ve výchozím nastavení funguje zjišťování, ale oba nástroje odmítají vedlejší účinky. Při prozkoumávání schémat a chybových výsledků v Inspectoru toto
výchozí nastavení zachovejte.
Vyzkoušejte `git_clone_repo` s HTTPS adresou URL GitHubu a novou relativní složkou
bez nastavení seznamu povolených hodnot. Očekávejte chybu oznamující, že repozitář není
v `MCP_ALLOWED_REPOSITORIES`; klonování by se nemělo spustit.

Pro desktopový Agent Builder nebo režim agenta Copilot ručně přidejte místní
koncový bod Streamable HTTP nebo nakonfigurujte proces stdio. Používejte pouze verzi hostitele
podporující cílový protokol a schvalujte jen zamýšlené nástroje.
Vyberte dostupný model ve svém účtu; nespoléhejte na název modelu ze
starého workshopu.

Po nastavení pracovního prostoru, seznamu povolených repozitářů a editoru operátorem
může být příkladem výzvy:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Výzvy pro nástroje nenahrazují potvrzení vynucené hostitelem. Nezadávejte
přihlašovací údaje ani tuto výzvu nespouštějte na skutečném repozitáři během automatizovaného
ověřování.

## Testování bez externích změn

V prostředí pro ověřování kořenového adresáře [modulu](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Test Gitu vytvoří a naklonuje dočasný místní repozitář. Nahrazuje pouze
vzdálený zdroj GitHubu, takže skutečné chování Gitu a souborového systému probíhá uvnitř
testovacího prostředí. Test editoru zachytí přesné vyvolání nativního procesu
bez otevření aplikace. Případy opakovaného cíle, neplatné adresy URL, úniku z cesty,
oprávnění a časového limitu vracejí prostřednictvím MCP explicitní chyby.

Tyto testy nedokazují, že skutečné klonování z GitHubu nebo grafické rozhraní počítače fungují. Takové
kontroly provádějte jen se samostatným oprávněním ve vyhrazeném adresáři. Před nasazením si prostudujte
[hranice produkčního prostředí](../README.md#connect-and-deploy-safely) , než nasadíte
jakoukoli službu spouštějící procesy.

## Kontrola a řešení problémů

Proč výzva v ukázce nestačí jako oprávnění? Model může požádat o použití
nástroje, ale server vynucuje pracovní prostor, seznam povolených adres URL a přepínač
editoru; produkční hostitel potřebuje také potvrzení pro konkrétního uživatele. Pokud je volání
po schválení odmítnuto, zkontrolujte přesnou adresu URL, existující pracovní prostor a
relativní složku podle [pokynů k ukázce](code/github_mcp_server/README.md#troubleshooting).

## Výsledky workshopu

Procvičili jste výběr modelu, moderní zjišťování nástrojů, automatizaci prohlížeče,
typované možnosti pro práci s počasím a nástroje pracovního postupu zohledňující oprávnění.
Předchozí: [Laboratoř 3: Vytvořte a laděte server pro počasí](../lab3/README.md).
Pokračujte na
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), nebo si znovu prohlédněte
[přehled modulu 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->