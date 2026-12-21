# Lab 4: I-automate ang workflow sa pagitan ng GitHub at VS Code

Bumuo ng mga MCP tool na nagko-clone ng isang tahasang pinahintulutang GitHub repository at nagbubukas
ng nagresultang folder sa VS Code gamit ang MCP SDK **2.3.0**.
Ang araling ito ay para sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Antas:** Katamtaman. **Tagal:** 45–90 minuto, hindi kasama ang setup, mga download,
at paglalaan ng cloud resources.

## Mga layunin sa pagkatuto

- Ihiwalay ang intensiyon ng modelo sa pahintulot ng operator.
- Limitahan ang access sa filesystem at proseso bago magdagdag ng mga tool sa isang agent.
- Magbalik ng mga naka-type na resulta at tahasang mga error sa pagpapatupad.
- Subukan ang mga tool na nagdudulot ng side effect sa pamamagitan ng mga aktuwal na ruta ng MCP gamit ang mga nakahiwalay na fixture.
- Ihiwalay ang lokal na code para sa pagtuturo sa isang production service na nangangailangan ng authentication.

## Mga paunang kailangan

Kumpletuhin ang [Labs 1–3](../README.md#learning-path). I-install ang CPython **3.13.17**
at Git. Para aktuwal na mabuksan ang editor, kailangan din ang VS Code o VS Code
Insiders at tahasang pag-apruba ng operator. Opsyonal ang debugpy para sa pag-debug
**1.8.22** at [Inspector **2.18.0**](../inspector/README.md).
Hindi kailangan ng subscription sa modelo para sa mga pagsubok.

## Idisenyo ang mga tool

Basahin ang [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Nagbibigay ito ng
`git_clone_repo` at `open_in_vscode`; inalis na ang kinopyang weather tool.
Nagbabalik ang mga tool ng mga Pydantic model para makatanggap ang mga client ng output na nababasa ng makina.

Ang operator (ang taong nagpapatakbo sa server) ay nagtatakda ng nakalaang umiiral na
`MCP_WORKSPACE`Ang allowlist ay tahasang hanay ng mga pinahihintulutang value.
Dapat matukoy na nasa loob nito ang bawat hinihinging folder. Nangangailangan din ang pag-clone
ng eksaktong HTTPS GitHub URL sa `MCP_ALLOWED_REPOSITORIES`.
Tinatanggihan ang mga target na umiiral na. Hindi nagre-recurse ang proseso ng Git sa mga submodule
at may nakatakdang maximum na timeout. Walang shell na ginagamit.

Hiwalay na side effect ang pagbubukas ng proyekto. Atasan ang `MCP_ALLOW_EDITOR=1`
at isang pinagkakatiwalaang native executable sa `MCP_VSCODE_EXE` o
`MCP_VSCODE_INSIDERS_EXE`. Hindi ginagawang shell command ng mga tool ang path na ibinigay ng modelo, at hindi rin sila umaasa sa mga file association ng Windows.
o umaasa sa mga file association ng Windows.

Ang anotasyong gaya ng `destructiveHint: false` ay metadata na naglalarawan lamang, hindi
pagbibigay ng pahintulot. Nangangailangan pa rin ang isang deployment na may authentication ng mga pahintulot para sa bawat user
at proseso ng pagkumpirma bago mag-clone o magbukas ng editor.

## Patakbuhin ang halimbawa

Sundin ang [eksaktong setup at mga command ng halimbawa](code/github_mcp_server/README.md).
Bilang default, gumagana ang pagtuklas pero tinatanggihan ng dalawang tool ang mga side effect. Panatilihin ang ganitong
default habang sinusuri ang mga schema at resulta ng error sa Inspector.
Subukan ang `git_clone_repo` gamit ang HTTPS GitHub URL at bagong relatibong folder
nang hindi nagko-configure ng allowlist. Asahan ang error na nagsasabing wala ang repositoryo
sa `MCP_ALLOWED_REPOSITORIES`; hindi dapat magsimula ang pag-clone.

Para sa desktop Agent Builder o Copilot agent mode, manu-manong idagdag ang lokal na
Streamable HTTP endpoint, o i-configure ang prosesong stdio. Gumamit lamang ng bersiyon ng host
na sumusuporta sa target na protocol at aprubahan lamang ang mga nilalayong tool.
Pumili ng modelong available sa account mo; huwag umasa sa pangalan ng modelo mula sa
lumang workshop.

Matapos i-configure ng operator ang workspace, allowlist ng repositoryo, at editor,
maaaring ganito ang isang halimbawa ng prompt:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Hindi kapalit ng kumpirmasyong ipinapatupad ng host ang mga prompt para sa tool. Huwag magbigay ng
mga kredensyal o isagawa ang prompt na ito laban sa isang aktuwal na repositoryo habang may awtomatikong
validation.

## Subukan nang hindi nagdudulot ng mga panlabas na pagbabago

Mula sa [kapaligiran ng validation sa ugat ng module](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Lumilikha at nagko-clone ng pansamantalang lokal na repositoryo ang pagsubok sa Git. Pinapalitan lamang nito
ang pinagmulan sa remote na GitHub, kaya tumatakbo ang aktuwal na gawi ng Git at filesystem sa loob
ng fixture. Kinukuha ng pagsubok sa editor ang eksaktong tawag sa native na proseso
nang hindi nagbubukas ng application. Nagbabalik ng mga tahasang error sa pamamagitan ng MCP ang mga kaso para sa paulit-ulit na target, di-wastong URL, paglabas sa path,
pahintulot, at timeout.

Hindi patunay ang mga pagsubok na ito ng aktuwal na pag-clone mula sa GitHub o ng desktop GUI. Isagawa lamang ang mga ganitong
pagsusuri nang may hiwalay na pahintulot sa isang nakalaang direktoryo. Tingnan ang
[hangganan para sa production](../README.md#connect-and-deploy-safely) bago mag-deploy ng
anumang serbisyong naglulunsad ng proseso.

## Suriin at lutasin ang mga problema

Bakit hindi sapat na pahintulot ang halimbawang prompt? Maaaring humiling ng
tool ang modelo, pero ipinapatupad ng server ang workspace, allowlist ng URL, at
paglipat ng editor; kailangan din ng production host ng kumpirmasyong partikular sa user. Kung tinanggihan ang isang tawag
matapos itong aprubahan, tingnan ang eksaktong URL, umiiral na workspace, at
relatibong folder gamit ang [mga tagubilin sa halimbawa](code/github_mcp_server/README.md#troubleshooting).

## Mga kinalabasan ng workshop

Nakapagsanay ka sa pagpili ng modelo, pagtuklas ng mga makabagong tool, pag-automate ng browser,
mga naka-type na kakayahan sa lagay ng panahon, at mga tool ng workflow na isinasaalang-alang ang pahintulot.
Nakaraan: [Lab 3: Bumuo at mag-debug ng weather server](../lab3/README.md).
Magpatuloy sa
[Module 11](../../11-MCPServerHandsOnLabs/README.md), o balikan ang
[pangkalahatang-ideya ng Module 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->