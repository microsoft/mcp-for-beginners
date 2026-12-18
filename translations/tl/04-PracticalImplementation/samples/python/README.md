# Praktikal na server at client sa Python

Nakaayon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng CPython `3.13.17`, ang opisyal na `mcp` SDK `2.3.0`, at pytest `9.2.0`.
Isa ito sa mga opsyon sa [praktikal na aralin sa implementasyon](../../README.md):
maglaan ng 60–120 minuto para sa aralin, hindi kasama ang pag-setup at pag-download. Dapat
komportable kang magpatakbo ng Python at nauunawaan mo ang mga tool at resource.
Patatakbuhin mo ang client, susubaybayan ang isang tawag sa tool, at ibubukod ang isang prompt sa isang
tugon ng modelo.
Ang SDK ay isang library para bumuo ng MCP application. Inilalarawan ng template ng resource
ang isang pangkat ng mga address ng resource, gaya ng `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) naglalantad ng mga feature na ito:

| Uri | Pangalan o URI | Layunin |
| --- | --- | --- |
| Tool | `completion` | Magbalik ng ginayang tugon mula sa `demo-model` |
| Tool | `add` | Magdagdag ng dalawang integer |
| Resource | `models://` | Ilarawan ang lokal na modelong pangdemonstrasyon |
| Template ng resource | `greeting://{name}` | Magbalik ng pagbating naka-personalize |
| Prompt | `review_code` | Bumuo ng prompt para sa pagsusuri ng code |

Walang kinokontakang provider ng modelo. Mga halimbawang input ang mga parameter ng temperature at token;
hindi ito patunay ng aktuwal na pagbuo o paggamit ng modelo.
Ang mga token ay mga piraso ng tekstong ginagamit ng isang modelo; karaniwang nakaaapekto ang temperature
sa pagkakaiba-iba ng mga tugon ng modelo. Hindi binabago ng alinmang setting ang simulasyong ito.

## Mag-install at magpatakbo

Mula sa direktoryong ito, gamit ang target na interpreter ng Python:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) naglulunsad at nagsasara ng sarili nitong subprocess ng server gamit ang
parehong interpreter ng Python. Huwag magsimula ng isa pang server sa hiwalay na terminal.
Nagpi-print ito ng JSON na naglalaman ng natuklasang bersyon, mga pangalan ng tool, kabuuan, `12`,
ginayang pagkumpleto, paglalarawan ng modelo, pagbati, at prompt sa pagsusuri.
Halimbawa, hanapin ang `"sum": "12"` at `"greeting": "Hello, MCP Explorer!"`.

Kung hinaharang ang pag-activate, patakbuhin ang
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
pagkatapos `.\.venv\Scripts\python.exe client.py` nang hindi nag-a-activate. Gamitin ang
parehong interpreter para sa mga pagsubok sa ibaba. Kung mabigo ang isang import, tiyaking
matagumpay ang pag-install para sa interpreter na nagpapatakbo sa client.

**Limitasyon sa Windows:** Nag-time out ang pagtuklas habang sinusubukan gamit ang Python
`3.13.14` at `mcp` `2.3.0`. Inaalis ng setting sa itaas ang buffering ng client, ngunit hindi ipinapasa ng
SDK ang `PYTHONUNBUFFERED` sa subprocess ng server. Para alisin ang buffering ng
prosesong iyon, tahasang i-configure ang `env={"PYTHONUNBUFFERED": "1"}` sa
`StdioServerParameters` o idagdag ang `-u` bago ang script ng server sa mga argumento ng Python nito.
Wala sa dalawang pagbabagong ito ang napatunayang solusyon sa mga timeout ng pagination.

Para mapahintulutan ang isa pang stdio client na ilunsad ang server, i-configure ang `python server.py`.
Ang direktang pagpapatakbo sa command na iyon ay naghihintay ng mga mensahe ng MCP sa karaniwang
input/output (stdio). Napupunta ang mga log ng server sa karaniwang error (stderr), hindi kailanman sa
karaniwang output (stdout), na nagdadala ng mga mensahe ng protocol. Walang remote na
listener o OAuth sa halimbawang ito. Ang OAuth ay isang balangkas para magbigay ng access sa
mga serbisyo.

## Unawain ang pagtuklas sa kasalukuyang protocol

Nagbibigay-daan ang pagtuklas sa client na malaman kung ano ang sinusuportahan ng server. Pinipili ng client ang
`mode="2026-07-28"` upang hindi ito tahimik na makagamit ng mas lumang
bersyon. Sa SDK `2.3.0`, pinupunan din nang pauna ng pagpili ng bersyon ang lokal na resulta ng pagtuklas.
Ang pagtawag sa `session.discover()` lamang ay maaaring magbalik ng naka-save na resultang iyon
nang hindi nagtatanong sa server. Para tingnan ang aktuwal na server, nagpapadala ang client ng
`session.send_discover`, bine-verify ang tugon, tinitingnan ang iniaalok na bersyon,
at pagkatapos ay ginagamit ang tugong iyon.

Kasama sa mga kasunod na kahilingan ang bersyon ng protocol at metadata ng client,
impormasyong tumutukoy sa client. Walang `initialize` /
`notifications/initialized` pagpapalitan sa makabagong daloy na ito.

## Patakbuhin ang mga pagsubok

```powershell
python -m pytest -q tests
```

Naglulunsad ng mga tunay na server ng SDK ang limang pagsusuri, sinusubukan ang bawat feature, tinatanggihan ang
mga hindi sinusuportahang modelo at maling anyo ng mga argumento, pinapatakbo ang dalawang dokumentadong client,
at bine-verify ang metadata ng resulta ng raw stdio at mga error para sa hindi sinusuportahang bersyon.
Sinasaklaw din ng suite ang
[server at client ng pagination](../../pagination/README.md), kasama ang lahat ng
pahina, luma at di-wastong cursor, at nawawalang resource.

## Suriin ang server

Sundin ang [pag-setup ng Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Panatilihing aktibo ang virtual environment para mailunsad ng Inspector ang parehong interpreter
at naka-install na SDK.

## Suriin at magpatuloy

Hanapin ang `add` sa [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) at ang pagtawag dito sa [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Bakit hindi isang pagsusuri ng code ang `review_code` mismo? Nagbabalik ito ng prompt; hindi ito
tumatawag sa isang modelo.

Tinutuklas ng client ang server at ginagamit ang mga tool, resource, at prompt nito.
Ginaya ang tugon ng pagkumpleto; hindi ito binuo ng isang modelo. Bumalik sa
ang [pagsasanay sa aralin](../../README.md#exercise) o subukan ang
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->