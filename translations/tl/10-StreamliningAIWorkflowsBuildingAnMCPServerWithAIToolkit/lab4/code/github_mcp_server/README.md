# MCP server para sa workflow ng GitHub

Alamin ang tahasang pahintulot para sa pag-clone ng Git at paglulunsad ng editor.
Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumamit ng CPython **3.13.17**, MCP SDK **2.3.0**, opsyonal na debugpy **1.8.22**,
at opsyonal na Inspector **2.18.0**. Ang mga lokal na kagamitang panturo na ito ay hindi isang
serbisyo sa produksyon na may pagpapatotoo.

Ito ang kasamang maipapatakbong gabay para sa [Lab 4](../../README.md). Nagbibigay ang server ng
dalawang tool, pero dapat tahasang pahintulutan ng operator ang mga side effect ng mga ito.
Ang allowlist ay ang hanay ng mga URL ng repository na pinahihintulutan ng operator.

## Mag-install at magpatakbo

Mula sa direktoryong ito sa PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Ang endpoint ay `http://127.0.0.1:3001/mcp`. Para sa mga stdio client, gamitin ang parehong
interpreter na may `src\__init__.py stdio`. Agad na nakalista ang dalawang tool,
pero tinatanggihan ang mga side effect hangga't hindi nagtatakda ng mga pahintulot ang operator.
Ihinto ang HTTP server gamit ang Ctrl+C kapag tapos na.

Para sa uv, itakda ang `UV_PROJECT_ENVIRONMENT` sa isang maikli at nakalaang path gaya ng
`$env:TEMP\mcp10-github-uv`. Para sa naka-commit na transitive resolution, patakbuhin ang
`uv sync --frozen --extra dev
--python 3.13.17`, pagkatapos ay `uv run --frozen python src/__init__.py http`.
Tingnan ang mga tala sa pag-setup at platform ng [module](../../../README.md#install-and-test-the-complete-module).

## Pahintulutan ang isang partikular na workflow

Ihinto ang listener bago baguhin ang environment nito. Sa sarili mong terminal,
pumili ng nakalaang workspace na umiiral na at hindi ang checkout ng kurikulum.
Gumamit ng HTTPS GitHub repository na may pahintulot kang basahin:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Ikaw mismo ang gumawa muna ng `C:\mcp-workshop` ; hindi pipili ang server ng workspace
para sa iyo. Sa macOS/Linux, gumamit ng ganap na native na path ng VS Code executable, hindi ng
shell wrapper. Ginagamit ng Insiders ang `MCP_VSCODE_INSIDERS_EXE` at ang
`use_insiders: true` argumento ng tool.

| Tool | Mga argumento | Matagumpay na structured na resulta |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folder at URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folder at editor |

Gumamit ng eksaktong URL na nasa allowlist at ng bagong relative na target folder para sa pag-clone.
Kailangan ng paglulunsad ng editor ang isang umiiral na relative na folder at opsyonal na `use_insiders`.
Maaaring paghiwa-hiwalayin ng kuwit ang maraming inaprubahang URL ng repository. Hindi tinatanggap ang mga wildcard,
mga kredensyal sa mga URL, mga lokal na Git URL, o mga arbitraryong host.
Hindi recursively kino-clone ang mga submodule. Dapat mahigpit na malutas ang mga argumento ng folder
sa loob ng workspace. Huwag bigyan ng pahintulot sa pagsulat sa workspace na iyon ang mga hindi pinagkakatiwalaang lokal na user:
hindi panangga laban sa magkakasabay na pagbabago sa file system ang mga pagsusuri ng path.

Subukan muna ang pagtuklas ng tool at pagtanggi gamit ang mga
[nakabahaging tagubilin para sa Inspector](../../../inspector/README.md). Ang aktuwal na pag-clone
ay nangangailangan ng pahintulot ng operator at access sa network. Hindi patunay na naipakita ang GUI nito o mapagkakatiwalaan ang proyekto ang resulta ng tool na nagkukumpirma sa paglulunsad ng editor.
o mapagkakatiwalaan ang proyekto.
Suriin ang na-clone na code at gamitin ang VS Code Workspace Trust bago paganahin ang mga extension,
task, o script ng proyekto.

## Mag-debug at sumubok

Ihinto ang listener at simulan ito gamit ang debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Sa VS Code, piliin ang environment at ikabit ang Python Debugger sa port 5678.
Hiwalay na ikonekta ang MCP client; walang awtomatikong Toolkit launch profile.

Para subukan ang mga tool nang walang mga panlabas na pagkilos sa GitHub o desktop, gamitin ang
[validation environment sa root ng module](../../../README.md#install-and-test-the-complete-module).
Mula sa direktoryo ng module:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Gumagamit ang mga test ng pansamantalang Git repository, nakuhang proseso ng editor, at aktuwal na dispatch ng MCP
tool. Hindi sila nagki-clone mula sa GitHub, nagbabago sa checkout ng kurikulum,
o naglulunsad ng aktuwal na editor.

## Hangganan sa deployment

Naka-bind ang HTTP sa loopback gamit ang eksaktong Host/Origin allowlist. Itakda ang `PORT` para baguhin ang
nito at i-update ang lahat ng URL ng client. Huwag ilathala ang listener na walang pagpapatotoo.
Mas mainam ang stdio para sa mga desktop application. Nangangailangan ang paggamit sa produksyon ng mga
[kontrol sa pahintulot at paghihiwalay](../../../README.md#connect-and-deploy-safely)
na inilalarawan sa pangkalahatang-ideya ng module.

## Pag-troubleshoot

- Kung tinanggihan ang pag-clone, tiyaking eksaktong tumutugma ang URL sa isang entry sa
  `MCP_ALLOWED_REPOSITORIES`, at tiyaking `MCP_WORKSPACE` ay umiiral. I-restart ang
  server pagkatapos baguhin ang mga environment variable.
- Kung umiiral na ang target, pumili ng ibang relative na folder. Pagkatapos ng
  timeout, siyasatin ang anumang bahagyang nalikhang target bago subukang muli.
- Kung tinanggihan ang paglulunsad ng editor, tiyakin ang iyong pahintulot, `MCP_ALLOW_EDITOR`,
  ang native na path ng executable, at ang umiiral na folder. Hindi patunay ang pagtatangkang maglunsad
  na bumukas ang window ng editor.
- Kung ginagamit na ang port 3001, ihinto ang ibang listener o itakda ang `PORT` at i-update ang
  URL ng client.

Bumalik sa [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->