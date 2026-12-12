# Laboratórium 4: Automatizujte pracovný postup GitHubu a VS Code

Vytvorte nástroje MCP, ktoré klonujú výslovne autorizovaný repozitár GitHub a otvoria
výsledný priečinok vo VS Code pomocou MCP SDK **2.3.0**.
Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút, bez započítania nastavenia, sťahovania,
a zriaďovania cloudových zdrojov.

## Ciele vzdelávania

- Oddeliť zámer modelu od oprávnenia operátora.
- Obmedziť prístup k súborovému systému a procesom pred pridaním nástrojov agentovi.
- Vracanie typovaných výsledkov a explicitných chýb vykonávania.
- Testovať nástroje s vedľajšími účinkami cez skutočné trasy MCP s izolovanými testovacími dátami.
- Rozlišovať medzi lokálnym výučbovým kódom a autentifikovanou produkčnou službou.

## Požiadavky

Dokončite [Laboratóriá 1 – 3](../README.md#learning-path). Nainštalujte CPython **3.13.17**
a Git. Na skutočné spustenie editora je navyše potrebný VS Code alebo VS Code
Insiders a výslovné schválenie operátorom. Ladenie používa voliteľný debugpy
**1.8.22** a [Inspector **2.18.0**](../inspector/README.md).
Na testy nie je potrebné predplatné modelu.

## Návrh nástrojov

Prečítajte si [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Poskytuje
`git_clone_repo` a `open_in_vscode`; skopírovaný nástroj na počasie bol odstránený.
Nástroje vracajú modely Pydantic, takže klienti dostávajú strojovo čitateľný výstup.

Operátor (osoba, ktorá spúšťa server) nakonfiguruje vyhradený existujúci
`MCP_WORKSPACE`. Zoznam povolených hodnôt je výslovný súbor povolených hodnôt.
Každý požadovaný priečinok sa musí po striktnej normalizácii nachádzať v jeho vnútri. Klonovanie navyše
vyžaduje presnú HTTPS adresu URL GitHubu v `MCP_ALLOWED_REPOSITORIES`.
Existujúce ciele sa odmietajú. Proces Git rekurzívne nesťahuje submoduly
a má časový limit. Nepoužíva sa shell.

Otvorenie projektu je samostatný vedľajší účinok. Vyžadujte `MCP_ALLOW_EDITOR=1`
a dôveryhodný natívny spustiteľný súbor v `MCP_VSCODE_EXE` alebo
`MCP_VSCODE_INSIDERS_EXE`. Nástroje nemenia cestu zadanú modelom na
príkaz shellu ani sa nespoliehajú na priradenia súborov vo Windows.

Anotácia, ako napríklad `destructiveHint: false` je opisné metadátum, nie
udelenie oprávnenia. Autentifikované nasadenie stále vyžaduje oprávnenia pre jednotlivých používateľov
a proces potvrdzovania pred klonovaním alebo spustením editora.

## Spustenie ukážky

Postupujte podľa [presného nastavenia a príkazov v ukážke](code/github_mcp_server/README.md).
Predvolene funguje zisťovanie nástrojov, ale oba nástroje odmietajú vedľajšie účinky. Toto
predvolené nastavenie ponechajte pri skúmaní schém a výsledkov chýb v nástroji Inspector.
Skúste `git_clone_repo` s HTTPS adresou URL GitHubu a novým relatívnym priečinkom
bez nastavenia zoznamu povolených hodnôt. Očakávajte chybu, že repozitár nie je
v `MCP_ALLOWED_REPOSITORIES`; klonovanie sa nesmie spustiť.

V Agent Builder pre počítače alebo v režime agenta Copilotu manuálne pridajte lokálny
koncový bod Streamable HTTP alebo nakonfigurujte proces stdio. Použite iba verziu hostiteľa,
ktorá podporuje cieľový protokol, a schváľte iba zamýšľané nástroje.
Vyberte dostupný model vo svojom účte; nespoliehajte sa na názov modelu zo
starého workshopu.

Po nakonfigurovaní pracovného priestoru, zoznamu povolených repozitárov a editora operátorom
môže byť príkladom výzvy:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Výzvy pre nástroje nenahrádzajú potvrdenie vynútené hostiteľom. Nezadávajte
poverenia ani nespúšťajte túto výzvu so skutočným repozitárom počas automatizovanej
validácie.

## Testovanie bez externých zmien

Z prostredia na validáciu v [koreňovom adresári modulu](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Test Git vytvorí a naklonuje dočasný lokálny repozitár. Nahrádza iba
vzdialený zdroj GitHubu, takže skutočné správanie Gitu a súborového systému prebieha
v rámci testovacieho prostredia. Test editora zachytí presné vyvolanie natívneho procesu
bez otvorenia aplikácie. Prípady opakovaného cieľa, neplatnej adresy URL, úniku z cesty,
nedostatočných oprávnení a vypršania časového limitu vracajú explicitné chyby cez MCP.

Tieto testy nedokazujú, že sa úspešne vykoná skutočné klonovanie z GitHubu alebo spustí grafické rozhranie. Takéto
kontroly vykonávajte iba s osobitným povolením vo vyhradenom priečinku. Pred nasadením si prečítajte
[hranice produkčného prostredia](../README.md#connect-and-deploy-safely) pred nasadením
akejkoľvek služby, ktorá spúšťa procesy.

## Kontrola a riešenie problémov

Prečo príklad výzvy neposkytuje dostatočné oprávnenie? Model môže požiadať o
nástroj, ale server vynucuje pracovný priestor, zoznam povolených adries URL a prepínač editora;
produkčný hostiteľ potrebuje aj potvrdenie špecifické pre používateľa. Ak je volanie
odmietnuté aj po schválení, skontrolujte presnú adresu URL, existujúci pracovný priestor a
relatívny priečinok podľa [pokynov v ukážke](code/github_mcp_server/README.md#troubleshooting).

## Výsledky workshopu

Precvičili ste si výber modelu, moderné zisťovanie nástrojov, automatizáciu prehliadača,
typované možnosti práce s počasím a nástroje pracovných postupov zohľadňujúce oprávnenia.
Predchádzajúce: [Laboratórium 3: Vytvorenie a ladenie servera počasia](../lab3/README.md).
Pokračujte na
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), alebo si znova pozrite
[prehľad modulu 10.](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->