# Seva ya MCP ya mtiririko wa kazi wa GitHub

Jifunze kuhusu idhini ya wazi ya kuiga hazina za Git na kuzindua vihariri.
Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia CPython **3.13.17**, MCP SDK **2.3.0**, debugpy ya hiari **1.8.22**,
na Inspector ya hiari **2.18.0**. Zana hizi za ndani za kufundishia si
huduma ya uzalishaji iliyothibitishwa.

Huu ni mradi saidizi unaoweza kuendeshwa wa [Maabara ya 4](../../README.md). Seva hutoa
zana mbili, lakini mwendeshaji lazima aidhinishe wazi athari zake.
Orodha ya ruhusa ni seti ya URL za hazina ambazo mwendeshaji ameruhusu.

## Sakinisha na uendeshe

Kutoka kwenye saraka hii katika PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Mwisho wa muunganisho ni `http://127.0.0.1:3001/mcp`. Kwa wateja wa stdio, tumia
mkalimani huyo huyo pamoja na `src\__init__.py stdio`. Zana zote mbili huorodheshwa mara moja,
lakini athari zake huzuiwa hadi mwendeshaji asanidi ruhusa.
Ukimaliza, simamisha seva ya HTTP kwa kubonyeza Ctrl+C.

Kwa uv, weka `UV_PROJECT_ENVIRONMENT` kuwa njia fupi maalumu kama vile
`$env:TEMP\mcp10-github-uv`. Ili kutumia utatuzi wa vitegemezi vya mpito uliowekwa kwenye hazina, endesha
`uv sync --frozen --extra dev
--python 3.13.17`, kisha `uv run --frozen python src/__init__.py http`.
Tazama maelezo ya usanidi na mifumo ya uendeshaji ya [moduli](../../../README.md#install-and-test-the-complete-module).

## Idhinisha mtiririko mahususi wa kazi

Simamisha kisikilizaji kabla ya kubadilisha mazingira yake. Kwenye terminal yako mwenyewe,
chagua nafasi maalumu ya kazi iliyopo ambayo si nakala ya mtaala iliyotolewa kwenye hazina.
Tumia hazina ya GitHub ya HTTPS ambayo umeidhinishwa kuisoma:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Kwanza unda `C:\mcp-workshop` wewe mwenyewe; seva haitakuchagulia nafasi ya kazi
ya macOS/Linux, tumia njia kamili ya asili ya faili ya kitekelezaji ya VS Code, si
kifungashio cha ganda. Toleo la Insiders hutumia `MCP_VSCODE_INSIDERS_EXE` na hoja ya zana ya
`use_insiders: true` .

| Zana | Hoja | Matokeo yenye muundo yanayofaulu |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folda na URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folda na kihariri |

Tumia URL iliyo kwenye orodha ya ruhusa jinsi ilivyo na folda mpya lengwa ya njia linganishi kwa ajili ya kuiga hazina.
Uzinduzi wa kihariri hutumia folda iliyopo ya njia linganishi na hoja ya hiari ya `use_insiders`.
URL nyingi za hazina zilizoidhinishwa zinaweza kutenganishwa kwa koma. Vibambo vya wildcard,
vitambulisho ndani ya URL, URL za Git za ndani, au seva pangishi zisizoidhinishwa hazikubaliwi.
Moduli ndogo za hazina haziigiwi kwa kujirudia. Hoja za folda lazima zielekee kikamilifu
ndani ya nafasi ya kazi. Usiruhusu watumiaji wa ndani wasioaminika wawe na ruhusa ya kuandika kwenye
nafasi hiyo ya kazi: ukaguzi wa njia hauzuii mabadiliko ya wakati mmoja kwenye mfumo wa faili.

Jaribu kwanza ugunduzi wa zana na tabia ya kukataa kwa kutumia
[maelekezo ya pamoja ya Inspector](../../../inspector/README.md). Uigaji halisi
unahitaji idhini ya mwendeshaji na ufikiaji wa mtandao. Matokeo ya zana yanayothibitisha uzinduzi wa kihariri
hayathibitishi kwamba kiolesura chake cha picha kilionyeshwa au kwamba mradi ni wa kuaminika.
Kagua msimbo ulioigwa na utumie Uaminifu wa Nafasi ya Kazi ya VS Code kabla ya kuwezesha viendelezi,
kazi au hati za mradi.

## Utatuzi na majaribio

Simamisha kisikilizaji na ukianzisha tena chini ya debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Katika VS Code, chagua mazingira na uunganishe Python Debugger kwenye porti 5678.
Unganisha mteja wa MCP kando; hakuna wasifu wa uzinduzi wa Toolkit wa kiotomatiki.

Ili kujaribu zana bila vitendo vya nje vya GitHub au kompyuta ya mezani, tumia
[mazingira ya uthibitishaji katika mzizi wa moduli](../../../README.md#install-and-test-the-complete-module).
Kutoka kwenye saraka ya moduli:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Majaribio hutumia hazina ya Git ya muda, mchakato wa kihariri ulionaswa, na utumaji halisi wa
zana za MCP. Hayaigi hazina kutoka GitHub, hayabadilishi nakala ya mtaala iliyotolewa kwenye hazina,
wala kuzindua kihariri halisi.

## Mipaka ya uwekaji

HTTP huunganishwa kwenye loopback kwa kutumia orodha sahihi ya ruhusa ya Host/na Origin. Weka `PORT` ili kubadilisha
hilo na usasishe URL zote za wateja. Usichapishe kisikilizaji kisicho na uthibitishaji.
Pendelea stdio kwa programu za kompyuta ya mezani. Matumizi ya uzalishaji yanahitaji vidhibiti vya
[idhini na utengaji](../../../README.md#connect-and-deploy-safely)
vilivyoelezwa katika muhtasari wa moduli.

## Utatuzi wa matatizo

- Ikiwa uigaji wa hazina umekataliwa, hakikisha URL inalingana kabisa na ingizo katika
  `MCP_ALLOWED_REPOSITORIES`, na kwamba `MCP_WORKSPACE` ipo. Anzisha upya seva baada ya kubadilisha vigeu vya mazingira.
  seva baada ya kubadilisha vigeu vya mazingira.
- Ikiwa lengwa tayari lipo, chagua folda nyingine ya njia linganishi. Baada ya
  muda kuisha, kagua lengwa lolote lililoundwa kwa sehemu kabla ya kujaribu tena.
- Ikiwa uzinduzi wa kihariri umekataliwa, thibitisha idhini yako, `MCP_ALLOW_EDITOR`,
  njia ya asili ya faili ya kitekelezaji, na folda iliyopo. Jaribio la kuzindua
  halithibitishi kwamba dirisha la kihariri lilifunguka.
- Ikiwa porti 3001 inatumika, simamisha kisikilizaji kingine au weka `PORT` na usasishe URL ya
  mteja.

Rudi kwenye [Maabara ya 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->