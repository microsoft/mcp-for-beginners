# Lekcia 4: Automatizácia pracovného postupu GitHubu a VS Code

Vytvorte nástroje MCP, ktoré klonujú výslovne autorizovaný repozitár GitHubu a otvoria
výsledný priečinok vo VS Code pomocou MCP SDK **2.3.0**.
Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút bez času na nastavenie, sťahovanie
a zriaďovanie cloudových prostriedkov.

## Ciele vzdelávania

- Oddeľte zámer modelu od autorizácie operátora.
- Skôr než pridáte nástroje do agenta, obmedzte prístup k súborovému systému a procesom.
- Vracajte typované výsledky a explicitné chyby vykonávania.
- Testujte nástroje s vedľajšími účinkami prostredníctvom skutočných trás MCP s izolovanými testovacími dátami.
- Rozlišujte medzi miestnym výučbovým kódom a autentifikovanou produkčnou službou.

## Predpoklady

Dokončite [lekcie 1 – 3](../README.md#learning-path). Nainštalujte CPython **3.13.17**
a Git. Na skutočné spustenie editora je navyše potrebné VS Code alebo VS Code
Insiders a výslovný súhlas operátora. Ladenie voliteľne používa debugpy
**1.8.22** a [Inspector **2.18.0**](../inspector/README.md).
Na testovanie sa nevyžaduje predplatné žiadneho modelu.

## Navrhnite nástroje

Prečítajte si [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Poskytuje
`git_clone_repo` a `open_in_vscode`; skopírovaný nástroj počasia bol odstránený.
Nástroje vracajú modely Pydantic, aby klienti dostali strojovo čitateľný výstup.

Operátor (osoba, ktorá spúšťa server) konfiguruje vyhradený existujúci
`MCP_WORKSPACE`. Zoznam povolených hodnôt je explicitný súbor povolených hodnôt.
Každý požadovaný priečinok sa musí striktne nachádzať v jeho vnútri. Klonovanie navyše
vyžaduje presnú HTTPS URL GitHubu v `MCP_ALLOWED_REPOSITORIES`.
Existujúce ciele sa odmietajú. Proces Git nerekurzívne nesťahuje submoduly
a má obmedzený časový limit. Nepoužíva sa shell.

Otvorenie projektu je samostatný vedľajší účinok. Vyžadujte `MCP_ALLOW_EDITOR=1`
a dôveryhodný natívny spustiteľný súbor v `MCP_VSCODE_EXE` alebo
`MCP_VSCODE_INSIDERS_EXE`. Nástroje nemenia cestu zadanú modelom na
príkaz shellu ani sa nespoliehajú na priradenia súborov v systéme Windows.

Anotácia, napríklad `destructiveHint: false` , je opisné metadátum, nie
udelenie oprávnenia. Autentifikované nasadenie stále vyžaduje oprávnenia
pre jednotlivých používateľov a proces potvrdenia pred klonovaním alebo spustením editora.

## Spustenie ukážky

Postupujte podľa [presného nastavenia a príkazov ukážky](code/github_mcp_server/README.md).
Predvolene funguje zisťovanie nástrojov, ale oba nástroje odmietnu vedľajšie účinky. Počas
skúmania schém a výsledkov chýb v Inspectore ponechajte toto predvolené nastavenie.
Skúste `git_clone_repo` s HTTPS URL GitHubu a novým relatívnym priečinkom
bez nastavenia zoznamu povolených hodnôt. Očakávajte chybu, že repozitár sa nenachádza
v `MCP_ALLOWED_REPOSITORIES`; klonovanie by sa nemalo spustiť.

V desktopovom Agent Builderi alebo režime agenta Copilot manuálne pridajte miestny
koncový bod Streamable HTTP alebo nakonfigurujte proces stdio. Používajte iba verziu hostiteľa,
ktorá podporuje cieľový protokol, a schváľte len zamýšľané nástroje.
Vyberte dostupný model vo svojom účte; nespoliehajte sa na názov modelu zo
starého workshopu.

Po nakonfigurovaní pracovného priestoru, zoznamu povolených repozitárov a editora operátorom
môže príklad výzvy znieť takto:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Výzvy pre nástroje nenahrádzajú potvrdenie vynucované hostiteľom. Nezadávajte
prihlasovacie údaje ani nespúšťajte túto výzvu so skutočným repozitárom počas automatizovaného
overovania.

## Testovanie bez externých zmien

Z [validačného prostredia koreňového adresára modulu](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Test Git vytvorí a naklonuje dočasný miestny repozitár. Nahradí sa iba
vzdialený zdroj GitHubu, takže skutočné správanie Gitu a súborového systému prebieha v rámci
testovacích dát. Test editora zachytáva presné vyvolanie natívneho procesu
bez otvorenia aplikácie. Prípady opakovaného cieľa, neplatnej URL, úniku z cesty,
nedostatočných oprávnení a časového limitu vracajú explicitné chyby cez MCP.

Tieto testy nedokazujú, že sa podarilo naklonovať skutočný repozitár GitHubu ani otvoriť desktopové GUI. Takéto
kontroly vykonávajte iba s osobitným povolením vo vyhradenom adresári. Pred nasadením si pozrite
[hranice produkčného prostredia](../README.md#connect-and-deploy-safely) pred nasadením
akejkoľvek služby spúšťajúcej procesy.

## Kontrola a riešenie problémov

Prečo príklad výzvy neposkytuje dostatočné oprávnenie? Model môže požiadať o
použitie nástroja, ale server vynucuje pracovný priestor, zoznam povolených URL a prepínač
editora; produkčný hostiteľ navyše potrebuje potvrdenie špecifické pre používateľa. Ak je volanie
po schválení odmietnuté, skontrolujte presnú URL, existujúci pracovný priestor a
relatívny priečinok podľa [pokynov v ukážke](code/github_mcp_server/README.md#troubleshooting).

## Výsledky workshopu

Precvičili ste si výber modelov, moderné zisťovanie nástrojov, automatizáciu prehliadača,
typované možnosti nástroja počasia a nástroje pracovného postupu zohľadňujúce autorizáciu.
Predchádzajúca lekcia: [Lekcia 3: Vytvorenie a ladenie servera počasia](../lab3/README.md).
Pokračujte na
[Modul 11](../../11-MCPServerHandsOnLabs/README.md)alebo si znova pozrite prehľad
[Modulu 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->