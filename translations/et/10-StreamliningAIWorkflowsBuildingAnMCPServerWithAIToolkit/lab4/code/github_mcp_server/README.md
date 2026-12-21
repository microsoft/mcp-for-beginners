# GitHubi töövoo MCP-server

Õpi Git-kloonimiseks ja redaktori käivitamiseks selgesõnalist autoriseerimist.
See õppetund on mõeldud [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta CPythonit **3.13.17**, MCP SDK **2.3.0**, valikuline debugpy **1.8.22**,
ja valikuline Inspector **2.18.0**. Need kohalikud õppevahendid ei ole
autenditud tootmisteenus.

See on käivitatav kaaslane juhendile [Labor 4](../../README.md). Server pakub
kahte tööriista, kuid operaator peab nende kõrvalmõjud sõnaselgelt lubama.
Lubatud loend on hoidla URL-ide kogum, mida operaator lubab.

## Installimine ja käivitamine

Selles kataloogis PowerShellis:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Lõpp-punkt on `http://127.0.0.1:3001/mcp`. stdio-klientide puhul kasuta sama
interpretaatorit koos `src\__init__.py stdio`. Mõlemad tööriistad kuvatakse kohe,
kuid kõrvalmõjudest keeldutakse, kuni operaator on õigused seadistanud.
Kui oled lõpetanud, peata HTTP-server klahvikombinatsiooniga Ctrl+C.

uv puhul määra `UV_PROJECT_ENVIRONMENT` lühikeseks spetsiaalseks asukohaks, näiteks
`$env:TEMP\mcp10-github-uv`. Salvestatud transitiivse sõltuvuste lahenduse jaoks käivita
`uv sync --frozen --extra dev
--python 3.13.17`, seejärel `uv run --frozen python src/__init__.py http`.
Vaata [mooduli seadistus- ja platvormimärkmeid](../../../README.md#install-and-test-the-complete-module).

## Konkreetse töövoo autoriseerimine

Peata kuulaja enne keskkonna muutmist. Ava oma terminalis
olemasolev spetsiaalne tööruum, mis ei ole õppekava checkout.
Kasuta HTTPS-i kaudu GitHubi hoidlat, mida sul on õigus lugeda:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Loo `C:\mcp-workshop` esmalt ise; server ei vali sinu eest tööruumi
sinu eest. macOS-is/ja Linuxis kasuta absoluutset natiivset VS Code'i käivitatava faili teed, mitte
käsuümbrist. Insiders kasutab `MCP_VSCODE_INSIDERS_EXE` ja
`use_insiders: true` tööriista argumenti.

| Tööriist | Argumendid | Edukas struktureeritud tulemus |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Kaust ja URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Kaust ja redaktor |

Kasuta kloonimiseks täpselt lubatud URL-i ja uut suhtelist sihtkausta.
Redaktori käivitamiseks on vaja olemasolevat suhtelist kausta ja valikulist `use_insiders`.
Mitu heakskiidetud hoidla URL-i võib komadega eraldatult sisestada. Metamärke,
URL-ides olevaid mandaate, kohalikke Giti URL-e ega suvalisi hoste ei aktsepteerita.
Alammooduleid ei kloonita rekursiivselt. Kaustateed peavad asuma rangelt
tööruumi sees. Ära anna ebausaldusväärsetele kohalikele kasutajatele sellele tööruumile
kirjutamisõigust: teekontrollid ei kaitse samaaegsete failisüsteemi muudatuste eest.

Testi esmalt tööriistade leidmist ja keeldumiskäitumist, kasutades
[Inspectoriga seotud juhiseid](../../../inspector/README.md). Tegelik kloonimine
nõuab operaatori heakskiitu ja võrguühendust. Tööriista tulemus, mis kinnitab redaktori
käivitamist, ei tõesta, et selle graafiline kasutajaliides avanes või et projekt on usaldusväärne.
Vaata kloonitud kood üle ja kasuta VS Code'i Workspace Trusti enne laienduste,
ülesannete või projektiskriptide lubamist.

## Silumine ja testimine

Peata kuulaja ja käivita see debugpy all:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Code'is vali keskkond ja ühendu Python Debuggeriga pordil 5678.
Ühenda MCP-klient eraldi; automaatset Toolkiti käivitusprofiili pole.

Tööriistade katsetamiseks ilma väliste GitHubi või töölauatoiminguteta kasuta
[mooduli juurtaseme valideerimiskeskkonda](../../../README.md#install-and-test-the-complete-module).
Mooduli kataloogist:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testid kasutavad ajutist Giti hoidlat, salvestatud redaktoriprotsessi ja tegelikku MCP
tööriistade suunamist. Need ei klooni GitHubist, muuda õppekava checkout'i
ega käivita tegelikku redaktorit.

## Juurutamise piirid

HTTP seob end loopback-aadressiga, kasutades täpset Host-/ja Origin-lubatud loendit. Määra `PORT` selle muutmiseks
see ja uuenda kõiki kliendi URL-e. Ära avalda autentimata kuulajat.
Eelista töölauarakenduste puhul stdio't. Tootmiskasutus nõuab
[autoriseerimise ja isoleerimise meetmeid,](../../../README.md#connect-and-deploy-safely)
mida on kirjeldatud mooduli ülevaates.

## Tõrkeotsing

- Kui kloonimisest keeldutakse, kontrolli, et URL vastaks täpselt kirjele loendis
  `MCP_ALLOWED_REPOSITORIES`ja et `MCP_WORKSPACE` oleks olemas. Taaskäivita
  server pärast keskkonnamuutujate muutmist.
- Kui sihtkaust on juba olemas, vali teine suhteline kaust. Pärast
  ajalõppu vaata võimalik osaline sihtkaust enne uuesti proovimist üle.
- Kui redaktori käivitamisest keeldutakse, kontrolli heakskiitu, `MCP_ALLOW_EDITOR`,
  natiivse käivitatava faili teed ja olemasolevat kausta. Käivitamiskatse
  ei tõesta, et redaktori aken avanes.
- Kui port 3001 on hõivatud, peata teine kuulaja või määra `PORT` ja uuenda
  kliendi URL-i.

Naase juhendi juurde [Labor 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->