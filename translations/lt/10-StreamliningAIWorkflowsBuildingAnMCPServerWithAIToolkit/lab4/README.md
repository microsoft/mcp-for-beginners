# 4 laboratorinis darbas: automatizuokite GitHub ir VS Code darbo eigą

Sukurkite MCP įrankius, kurie klonuoja aiškų leidimą turinčią GitHub saugyklą ir atidaro
gautą aplanką VS Code naudojant MCP SDK **2.3.0**.
Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Lygis:** Vidutinis. **Trukmė:** 45–90 minučių, neskaičiuojant sąrankos, atsisiuntimų,
ir debesijos išteklių parengimo.

## Mokymosi tikslai

- Atskirti modelio ketinimus nuo operatoriaus suteikto leidimo.
- Apriboti prieigą prie failų sistemos ir procesų prieš įtraukiant įrankius į agentą.
- Grąžinti tipizuotus rezultatus ir aiškias vykdymo klaidas.
- Testuoti šalutinį poveikį turinčius įrankius per tikrus MCP maršrutus su izoliuotais testiniais duomenimis.
- Atskirti vietinį mokomąjį kodą nuo autentifikuotos produkcinės paslaugos.

## Būtinosios sąlygos

Užbaikite [1–3 laboratorinius darbus](../README.md#learning-path)Įdiekite CPython **3.13.17**
ir Git. Norint paleisti redaktorių, taip pat reikia VS Code arba VS Code
Insiders ir aiškaus operatoriaus patvirtinimo. Derinimui pasirinktinai naudojamas debugpy
**1.8.22** ir [Inspector **2.18.0**](../inspector/README.md).
Testams modelio prenumerata nereikalinga.

## Įrankių projektavimas

Peržiūrėkite [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Jame pateikiami
`git_clone_repo` ir `open_in_vscode`; nukopijuotas orų įrankis pašalintas.
Įrankiai grąžina Pydantic modelius, todėl klientai gauna kompiuterio skaitomus duomenis.

Operatorius (asmuo, paleidžiantis serverį) sukonfigūruoja tam skirtą esamą
`MCP_WORKSPACE`Leidžiamų reikšmių sąrašas – aiškiai apibrėžtas leidžiamų reikšmių rinkinys.
Kiekvienas prašomas aplankas turi būti griežtai šio katalogo viduje. Klonuojant taip pat
reikalaujama tikslaus HTTPS GitHub URL, nurodyto `MCP_ALLOWED_REPOSITORIES`.
Esami tikslai atmetami. Git procesas neklonuoja submodulių rekursyviai,
be to, jam nustatytas laiko limitas. Apvalkalas nenaudojamas.

Projekto atidarymas yra atskiras šalutinis veiksmas. Reikalaukite `MCP_ALLOW_EDITOR=1`
ir patikimos savosios vykdomosios programos, esančios `MCP_VSCODE_EXE` arba
`MCP_VSCODE_INSIDERS_EXE`. Įrankiai nepaverčia modelio pateikto kelio
apvalkalo komanda ir nepasikliauja Windows failų susiejimais.

Anotacija, pavyzdžiui, `destructiveHint: false` yra aprašomieji metaduomenys, o ne
leidimas. Autentifikuotam diegimui vis tiek reikia kiekvienam naudotojui
pritaikytų leidimų ir patvirtinimo prieš klonuojant ar paleidžiant redaktorių.

## Paleiskite pavyzdį

Vykdykite [tikslias pavyzdžio sąrankos ir komandų instrukcijas](code/github_mcp_server/README.md).
Pagal numatytuosius nustatymus įrankių paieška veikia, tačiau abu įrankiai atsisako atlikti šalutinius veiksmus. Kol susipažįstate su schemomis ir klaidų rezultatais programoje Inspector, palikite šį
numatytąjį nustatymą.
Išbandykite `git_clone_repo` su HTTPS GitHub URL ir nauju santykiniu aplanku
nesukonfigūravę leidžiamų saugyklų sąrašo. Tikėkitės klaidos, kad saugyklos nėra
sąraše `MCP_ALLOWED_REPOSITORIES`; klonavimas neturėtų prasidėti.

Jei naudojate Agent Builder darbalaukio programą arba Copilot agento režimą, rankiniu būdu pridėkite vietinį
Streamable HTTP galinį punktą arba sukonfigūruokite stdio procesą. Naudokite tik pagrindinės programos
versiją, palaikančią reikiamą protokolą, ir patvirtinkite tik numatytus įrankius.
Pasirinkite savo paskyroje pasiekiamą modelį; nepasikliaukite modelio pavadinimu iš
senųjų praktinių užsiėmimų.

Operatoriui sukonfigūravus darbo sritį, leidžiamų saugyklų sąrašą ir redaktorių,
pavyzdinė užklausa galėtų būti tokia:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Užklausos įrankiams nepakeičia pagrindinės programos privalomo patvirtinimo. Nepateikite
kredencialų ir nevykdykite šios užklausos su tikra saugykla automatinio
tikrinimo metu.

## Testavimas neatliekant išorinių pakeitimų

Iš [modulio šakninio katalogo tikrinimo aplinkos](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git testas sukuria ir klonuoja laikiną vietinę saugyklą. Pakeičiamas tik
nuotolinis GitHub šaltinis, todėl tikrasis Git ir failų sistemos veikimas vyksta
testinėje aplinkoje. Redaktoriaus testas užfiksuoja tikslius savosios programos proceso iškvietimo parametrus
neatidarydamas programos. Pakartotinio tikslo, netinkamo URL, kelio už saugios srities,
leidimų ir laiko limito atvejais per MCP grąžinamos aiškios klaidos.

Šie testai neįrodo, kad klonavimas iš tikros GitHub saugyklos ar darbalaukio grafinė sąsaja veikia. Tokius
patikrinimus atlikite tik gavę atskirą leidimą, tam skirtame kataloge. Prieš diegdami peržiūrėkite
[produkcijos ribas](../README.md#connect-and-deploy-safely) prieš diegdami
bet kokią paslaugą, paleidžiančią procesus.

## Tikrinimas ir trikčių šalinimas

Kodėl pavyzdinės užklausos nepakanka leidimui suteikti? Modelis gali paprašyti
įrankio, tačiau serveris užtikrina darbo srities, URL leidžiamų reikšmių sąrašo ir redaktoriaus
apribojimus; produkcinei pagrindinei programai taip pat reikia naudotojo patvirtinimo. Jei iškvietimas
atmetamas jį patvirtinus, patikrinkite tikslų URL, esamą darbo sritį ir
santykinį aplanką pagal [pavyzdžio instrukcijas](code/github_mcp_server/README.md#troubleshooting).

## Praktinių užsiėmimų rezultatai

Išbandėte modelių pasirinkimą, šiuolaikinį įrankių aptikimą, naršyklės automatizavimą,
tipizuotas orų funkcijas ir leidimų paisančius darbo eigos įrankius.
Ankstesnis: [3 laboratorinis darbas: sukurkite ir derinkite orų serverį](../lab3/README.md).
Tęskite į
[11 modulį](../../11-MCPServerHandsOnLabs/README.md), arba peržiūrėkite
[10 modulio apžvalgą](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->