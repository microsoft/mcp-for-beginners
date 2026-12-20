# GitHub workflow MCP ဆာဗာ

Git ကို clone လုပ်ခြင်းနှင့် editor ကို ဖွင့်ခြင်းအတွက် အတိအလင်း ခွင့်ပြုချက်ပေးနည်းကို လေ့လာပါ။
ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython ကို အသုံးပြုပါ **3.13.17**, MCP SDK **2.3.0**, ရွေးချယ်နိုင်သော debugpy **1.8.22**,
နှင့် ရွေးချယ်နိုင်သော Inspector **2.18.0**. ဤစက်တွင်းသင်ကြားရေးကိရိယာများသည်
အထောက်အထားစိစစ်ထားသော ထုတ်လုပ်မှုပတ်ဝန်းကျင်ဝန်ဆောင်မှု မဟုတ်ပါ။

ဤအရာသည် [Lab 4](../../README.md)၏ လက်တွေ့လုပ်ဆောင်နိုင်သော အထောက်အကူဖြစ်သည်။ ဆာဗာတွင်
ကိရိယာနှစ်ခုကို ပေးထားသော်လည်း ၎င်းတို့၏ ဘေးထွက်ဆိုးကျိုးများကို လုပ်ဆောင်ရန် အော်ပရေတာက အတိအလင်း ခွင့်ပြုရမည်။
allowlist ဆိုသည်မှာ အော်ပရေတာက ခွင့်ပြုထားသော repository URL များ စာရင်းဖြစ်သည်။

## ထည့်သွင်းပြီး လုပ်ဆောင်ရန်

PowerShell တွင် ဤလမ်းညွှန်မှ:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

endpoint သည် `http://127.0.0.1:3001/mcp`ဖြစ်သည်။ stdio client များအတွက် အလားတူ
interpreter ကို `src\__init__.py stdio`ဖြင့် အသုံးပြုပါ။ ကိရိယာနှစ်ခုစလုံးကို ချက်ချင်းစာရင်းပြုစုထားသော်လည်း
အော်ပရေတာက ခွင့်ပြုချက်များကို သတ်မှတ်မထားမချင်း ဘေးထွက်ဆိုးကျိုးများကို တားမြစ်ထားသည်။
ပြီးသွားလျှင် HTTP ဆာဗာကို Ctrl+C ဖြင့် ရပ်ပါ။

uv အတွက် `UV_PROJECT_ENVIRONMENT` ကဲ့သို့ သီးသန့်တိုတောင်းသော လမ်းကြောင်းတစ်ခုအဖြစ် သတ်မှတ်ပါ
`$env:TEMP\mcp10-github-uv`။ commit လုပ်ထားသော transitive resolution အတွက်
`uv sync --frozen --extra dev
--python 3.13.17`ကို လုပ်ဆောင်ပြီး၊ ထို့နောက် `uv run --frozen python src/__init__.py http`.
ကို ကြည့်ပါ [မော်ဂျူး၏ စနစ်ထည့်သွင်းမှုနှင့် ပလက်ဖောင်းဆိုင်ရာ မှတ်စုများ](../../../README.md#install-and-test-the-complete-module).

## သီးခြား workflow တစ်ခုကို ခွင့်ပြုပါ

၎င်း၏ ပတ်ဝန်းကျင်ကို မပြောင်းလဲမီ listener ကို ရပ်ပါ။ သင့်ကိုယ်ပိုင် terminal တွင်
သင်ရိုးညွှန်းတမ်း checkout မဟုတ်သော၊ ရှိပြီးသား သီးသန့် workspace တစ်ခုကို ရွေးပါ။
ဖတ်ရှုခွင့်ရှိသော HTTPS GitHub repository ကို အသုံးပြုပါ:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

ကို အရင်ဆုံး `C:\mcp-workshop` သင်ကိုယ်တိုင် ဖန်တီးပါ။ ဆာဗာက workspace တစ်ခုကို
သင့်အတွက် ရွေးပေးမည်မဟုတ်ပါ။ macOS သို့မဟုတ်/Linux တွင် shell wrapper မဟုတ်ဘဲ native VS Code executable ၏ absolute path ကို အသုံးပြုပါ။
Insiders တွင် `MCP_VSCODE_INSIDERS_EXE` နှင့်
`use_insiders: true` tool argument ကို အသုံးပြုသည်။

| ကိရိယာ | အကြောင်းအရာများ | အောင်မြင်သော structured result |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | ဖိုလ်ဒါနှင့် URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | ဖိုလ်ဒါနှင့် editor |

clone လုပ်ရန် allowlist ထဲမှ တိကျသော URL တစ်ခုနှင့် အသစ်ဖြစ်သော relative target folder ကို အသုံးပြုပါ။
Editor ကို ဖွင့်ရန် ရှိပြီးသား relative folder တစ်ခုနှင့် ရွေးချယ်နိုင်သော `use_insiders`.
အတည်ပြုထားသော repository URL များစွာကို ကော်မာဖြင့် ခွဲ၍ ထည့်နိုင်သည်။ wildcard များ၊
URL ထဲရှိ အထောက်အထားအချက်အလက်များ၊ စက်တွင်း Git URL များ သို့မဟုတ် မသတ်မှတ်ထားသော host များကို လက်ခံမည်မဟုတ်ပါ။
submodule များကို အတွင်းအဆင့်ဆင့် clone လုပ်မည်မဟုတ်ပါ။ ဖိုလ်ဒါ argument များသည် တင်းကျပ်စွာ
workspace အတွင်းတွင်သာ ရှိရမည်။ ယုံကြည်စိတ်ချရခြင်းမရှိသော စက်တွင်းအသုံးပြုသူများကို ထို
workspace တွင် ရေးသားခွင့် မပေးပါနှင့်။ path စစ်ဆေးမှုများသည် တစ်ပြိုင်နက်တည်း ဖိုင်စနစ်ပြောင်းလဲမှုများကို တားဆီးနိုင်သော sandbox မဟုတ်ပါ။

ရှာဖွေတွေ့ရှိမှုနှင့် ငြင်းပယ်မှု အပြုအမူများကို ဦးစွာ စမ်းသပ်ရန်
[မျှဝေထားသော Inspector ညွှန်ကြားချက်များ](../../../inspector/README.md)ကို အသုံးပြုပါ။ အမှန်တကယ် clone လုပ်ရန်
အော်ပရေတာ၏ ခွင့်ပြုချက်နှင့် ကွန်ရက်အသုံးပြုခွင့် လိုအပ်သည်။ ကိရိယာရလဒ်က editor ဖွင့်ကြောင်း အတည်ပြုခြင်းသည် ၎င်း၏ GUI
ပေါ်လာကြောင်း သို့မဟုတ် ပရောဂျက်ကို ယုံကြည်စိတ်ချရကြောင်း သက်သေမပြပါ။
clone လုပ်ထားသောကုဒ်ကို စစ်ဆေးပြီး extension များ၊
task များ သို့မဟုတ် ပရောဂျက် script များကို ဖွင့်မသုံးမီ VS Code Workspace Trust ကို အသုံးပြုပါ။

## အမှားရှာဖွေပြီး စမ်းသပ်ရန်

listener ကို ရပ်ပြီး debugpy ဖြင့် ပြန်လည်စတင်ပါ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Code တွင် environment ကို ရွေးပြီး port 5678 သို့ Python Debugger ဖြင့် ချိတ်ဆက်ပါ။
MCP client ကို သီးခြားချိတ်ဆက်ပါ။ အလိုအလျောက် Toolkit launch profile မရှိပါ။

ပြင်ပ GitHub သို့မဟုတ် desktop လုပ်ဆောင်ချက်များ မပါဘဲ ကိရိယာများကို စမ်းသပ်ရန်
[မော်ဂျူး root ၏ validation environment](../../../README.md#install-and-test-the-complete-module).
ကို အသုံးပြုပါ။ မော်ဂျူးလမ်းညွှန်မှ:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

စမ်းသပ်မှုများတွင် ယာယီ Git repository တစ်ခု၊ မှတ်တမ်းယူထားသော editor process တစ်ခုနှင့် အမှန်တကယ် MCP
tool dispatch ကို အသုံးပြုသည်။ ၎င်းတို့သည် GitHub မှ clone မလုပ်ပါ၊ သင်ရိုးညွှန်းတမ်း checkout ကို မပြင်ဆင်ပါ၊
သို့မဟုတ် အမှန်တကယ် editor ကို မဖွင့်ပါ။

## အသုံးပြုချထားမှု၏ ကန့်သတ်ချက်

HTTP သည် loopback တွင် bind လုပ်ပြီး တိကျသော Host/Origin allowlist ကို အသုံးပြုသည်။ `PORT` ကို သတ်မှတ်ခြင်းဖြင့်
ပြောင်းလဲပြီး client URL အားလုံးကို အပ်ဒိတ်လုပ်ပါ။ အထောက်အထားစိစစ်မှု မရှိသော listener ကို အများသို့ မထုတ်ပြန်ပါနှင့်။
Desktop application များအတွက် stdio ကို ဦးစားပေးပါ။ ထုတ်လုပ်ရေးတွင် အသုံးပြုရန်
[ခွင့်ပြုချက်နှင့် သီးခြားခွဲထားမှု ထိန်းချုပ်ချက်များ](../../../README.md#connect-and-deploy-safely)
လိုအပ်ပြီး ၎င်းတို့ကို မော်ဂျူးခြုံငုံသုံးသပ်ချက်တွင် ဖော်ပြထားသည်။

## ပြဿနာဖြေရှင်းခြင်း

- clone လုပ်ခြင်းကို ငြင်းပယ်ပါက URL သည်
  `MCP_ALLOWED_REPOSITORIES`ထဲရှိ စာရင်းတစ်ခုနှင့် တိတိကျကျ ကိုက်ညီကြောင်း၊ ထို့အပြင် `MCP_WORKSPACE` ရှိကြောင်း စစ်ဆေးပါ။ ပတ်ဝန်းကျင် variable များကို ပြောင်းလဲပြီးနောက်
  ဆာဗာကို ပြန်လည်စတင်ပါ။
- target ရှိပြီးသားဖြစ်ပါက အခြား relative folder တစ်ခုကို ရွေးပါ။
  အချိန်ကုန်သွားပါက ပြန်လည်ကြိုးစားမီ မပြည့်စုံသေးသော target ရှိမရှိ စစ်ဆေးပါ။
- editor ဖွင့်ခြင်းကို ငြင်းပယ်ပါက သင့်ခွင့်ပြုချက်၊ `MCP_ALLOW_EDITOR`,
  native executable path နှင့် ရှိပြီးသားဖိုလ်ဒါတို့ကို အတည်ပြုပါ။ ကြိုးစားဖွင့်ခဲ့ခြင်းသည်
  editor window ပွင့်လာကြောင်း သက်သေမပြပါ။
- port 3001 ကို အခြားတစ်ခုက အသုံးပြုနေပါက အခြား listener ကို ရပ်ပါ၊ သို့မဟုတ် `PORT` ကို သတ်မှတ်ပြီး
  client URL ကို အပ်ဒိတ်လုပ်ပါ။

သို့ ပြန်သွားရန် [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->