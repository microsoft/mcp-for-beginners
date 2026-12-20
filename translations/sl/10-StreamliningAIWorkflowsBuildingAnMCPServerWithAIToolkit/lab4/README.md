# Laboratorijska vaja 4: Avtomatizirajte potek dela z GitHubom in VS Code

Ustvarite orodja MCP, ki klonirajo izrecno odobren GitHubov repozitorij in odprejo
nastalo mapo v VS Code z MCP SDK **2.3.0**.
Ta učna ura temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Stopnja:** Srednja. **Čas:** 45–90 minut, brez časa za namestitev, prenose
in zagotavljanje virov v oblaku.

## Učni cilji

- Ločite namen modela od pooblastila operaterja.
- Omejite dostop do datotečnega sistema in procesov, preden agentu dodate orodja.
- Vračajte tipizirane rezultate in izrecne napake pri izvajanju.
- Preizkusite orodja s stranskimi učinki prek resničnih poti MCP z izoliranimi testnimi podatki.
- Razlikujte med lokalno učno kodo in avtenticirano produkcijsko storitvijo.

## Pogoji

Dokončajte [laboratorijske vaje 1–3](../README.md#learning-path). Namestite CPython **3.13.17**
in Git. Za dejanski zagon urejevalnika sta potrebna tudi VS Code ali VS Code
Insiders ter izrecna odobritev operaterja. Za odpravljanje napak se po želji uporablja debugpy
**1.8.22** in [Inspector **2.18.0**](../inspector/README.md).
Za preizkuse ni potrebna naročnina na model.

## Načrtovanje orodij

Preberite [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Ponuja
`git_clone_repo` in `open_in_vscode`; kopirano vremensko orodje je bilo odstranjeno.
Orodja vračajo modele Pydantic, zato odjemalci prejmejo strojno berljiv izhod.

Operater ((oseba, ki poganja strežnik)) konfigurira namenski obstoječi
`MCP_WORKSPACE`. Seznam dovoljenih vrednosti je izrecen nabor dovoljenih vrednosti.
Vsaka zahtevana mapa mora biti razrešena strogo znotraj njega. Za kloniranje je poleg tega
potreben natančen URL GitHuba HTTPS v `MCP_ALLOWED_REPOSITORIES`.
Obstoječi cilji so zavrnjeni. Proces Git ne klonira podmodulov
in ima omejeno časovno omejitev. Lupina se ne uporablja.

Odpiranje projekta je ločen stranski učinek. Zahtevajte `MCP_ALLOW_EDITOR=1`
in zaupanja vredno izvorno izvedljivo datoteko v `MCP_VSCODE_EXE` ali
`MCP_VSCODE_INSIDERS_EXE`. Orodja poti, ki jo poda model, ne pretvorijo v
ukaz lupine in se ne zanašajo na povezave datotek v sistemu Windows.

Opomba, kot je `destructiveHint: false` je opisni metapodatek, ne
pooblastilo. Tudi avtenticirana uvedba še vedno potrebuje dovoljenja za posamezne uporabnike
in postopek potrditve pred kloniranjem ali zagonom urejevalnika.

## Zagon vzorca

Upoštevajte [natančna navodila za nastavitev in ukaze v vzorcu](code/github_mcp_server/README.md).
Privzeto odkrivanje deluje, vendar obe orodji zavrneta stranske učinke. Med
raziskovanjem shem in rezultatov napak v Inspectorju ohranite to privzeto nastavitev.
Preizkusite `git_clone_repo` z URL-jem GitHuba HTTPS in novo relativno mapo
brez nastavitve seznama dovoljenih vrednosti. Pričakujte napako, da repozitorija ni
v `MCP_ALLOWED_REPOSITORIES`; kloniranje se ne bi smelo začeti.

Za namizni Agent Builder ali način agenta Copilot ročno dodajte lokalno
končno točko Streamable HTTP ali konfigurirajte proces stdio. Uporabite le gostiteljsko
različico, ki podpira ciljni protokol, in odobrite samo predvidena orodja.
Izberite model, ki je na voljo v vašem računu; ne zanašajte se na ime modela iz
stare delavnice.

Ko operater konfigurira delovni prostor, seznam dovoljenih repozitorijev in urejevalnik,
je primer poziva:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Pozivi za orodja ne nadomeščajo potrditve, ki jo uveljavlja gostitelj. Ne posredujte
poverilnic in tega poziva med samodejnim preverjanjem ne izvajajte v resničnem
repozitoriju.

## Preizkus brez zunanjih sprememb

Iz [okolja za preverjanje korena modula](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Preizkus Gita ustvari in klonira začasni lokalni repozitorij. Nadomesti samo
oddaljeni vir GitHub, zato se dejansko delovanje Gita in datotečnega sistema izvaja znotraj
testnega okolja. Preizkus urejevalnika zajame natančen priklic izvornega procesa
brez odpiranja aplikacije. Primeri ponovljenega cilja, neveljavnega URL-ja, izhoda iz poti,
težav z dovoljenji in časovne omejitve prek MCP vrnejo izrecne napake.

Ti preizkusi niso dokaz, da je prišlo do dejanskega kloniranja z GitHuba ali da deluje namizni grafični vmesnik. Takšne
preveritve izvajajte le z ločenim dovoljenjem v namenskem imeniku. Pred uvedbo si oglejte
[omejitve za produkcijsko okolje](../README.md#connect-and-deploy-safely) pred uvedbo
katere koli storitve, ki zaganja procese.

## Preverjanje in odpravljanje težav

Zakaj primer poziva ne zadostuje kot pooblastilo? Model lahko zahteva
uporabo orodja, vendar strežnik uveljavlja omejitve delovnega prostora, seznam dovoljenih URL-jev in izbiro urejevalnika;
produkcijski gostitelj potrebuje tudi potrditev posameznega uporabnika. Če je klic
po odobritvi zavrnjen, preverite natančen URL, obstoječi delovni prostor in
relativno mapo v skladu z [navodili za vzorec](code/github_mcp_server/README.md#troubleshooting).

## Rezultati delavnice

Vadili ste izbiranje modelov, sodobno odkrivanje orodij, avtomatizacijo brskalnika,
tipizirane vremenske zmogljivosti in orodja za poteke dela, ki upoštevajo pooblastila.
Prejšnja: [Laboratorijska vaja 3: Izdelajte in razhroščite vremenski strežnik](../lab3/README.md).
Nadaljujte na
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), ali pa si znova oglejte
[pregled modula 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->