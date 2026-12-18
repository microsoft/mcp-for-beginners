# Ebidensiya ng pagpapatunay para sa Module 07

**Sinuri:** 2026-12-03. **Saklaw:** English na source at bagong lokal na Python
sample sa ilalim ng `07-LessonsfromEarlyAdoption` lamang. Hindi pinatutunayan ng rekord na ito ang
iba pang module, mga isinaling kopya, panlabas na server, o mga deployment sa production.

## Resulta

Gumagana ang kapalit na Python server at client gamit ang opisyal na
`mcp==2.3.0` package. **Pumasa ang siyam na integration test** matapos ibalik ang
mga naka-pin na direktang dependency sa isang bagong environment. Sinusubok ng mga ito ang aktuwal na
stdio subprocess at mga raw na modernong request, hindi isang ginayang SDK.

Mga halimbawang ilustrasyon lamang ang tatlong senaryo sa negosyo. Inalis ang mga dating ipinahayag na resulta para sa mga customer
at mga katiyakan sa pagsunod dahil walang sumusuportang ebidensiya ang mga ito sa
mga artikulo. Nananatiling **HINDI NAPATUNAYAN**.

## Ebidensiya para sa mga natuklasan at kapalit

Naka-pin ang mga link sa orihinal na source sa sinuring baseline,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`hindi sa branch na patuloy na nagbabago.

| Natuklasan | Orihinal na ebidensiya | Resolusyon at ebidensiya |
| --- | --- | --- |
| 07-01: Mga gumagamit at numerikal na resulta na walang sanggunian | [Resulta ng suporta](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) sinasabing 30% ang nabawas sa gastos at 45% ang itinaas ng pagkakapare-pareho; [resulta sa pananalapi](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) sinasabing 40% na mas mabilis ang mga deployment. Walang kalakip na pag-aaral, pagtukoy sa customer, dataset, o paraan ng pagsukat sa mga bilang na iyon. | **HINDI NAPATUNAYAN**, hindi mga resultang sinukat. [README.md](README.md) tinutukoy na inimbento ang mga senaryo, pinananatili ang mga aral mula sa kani-kanilang larangan, at tinutukoy kung paano masusukat ang mga resulta. Walang ipinahayag na kapalit na bilang ng performance. |
| 07-02: Hindi maipapatakbo ang Python snippet bilang halimbawa ng opisyal na SDK | [Gumagamit ang mga orihinal na import at handler](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ng `modelcontextprotocol.create_server`, `ServerConfig`, at mga handler ng application na hindi tinukoy. Sa malinis na environment ng opisyal na SDK, `find_spec("modelcontextprotocol")` matagumpay na `None`; `mcp.server.mcpserver.MCPServer` na-import. | Pinalitan ng [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) at [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), na batay sa [opisyal na halimbawa ng pagpaparehistro](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), kasama ang mga aktuwal na stdio test. |
| 07-03: Walang naipapatakbong batayan ang healthcare snippet at katiyakan sa pagsunod | [Gumagamit ang orihinal na C# snippet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ng `MCPHostClient`, `EncryptionLevel.Medical`, at `HIPAACompliantAuthProvider` nang walang pagpapatupad sa proyekto ng package/, saka inaangking ganap na sumusunod ito sa HIPAA. | Pinalitan ng pinatakbong sintetikong tool para sa mga sangguniang pangkalusugan. Nananatiling **HINDI NAPATUNAYAN**; ang klinikal na pagiging kapaki-pakinabang at pagsunod; walang isinagawang klinikal o legal na pagsusuri. Walang pahayag na na-compile ang inalis na snippet. |
| 07-04: Walang maipapatakbong implementasyon ang finance snippet | [Tinutukoy ng orihinal na Java snippet ang](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) at `org.mcp`, `SOCCompliantAccessControl`mga provider na partikular sa application nang walang source o build manifest. | Pinalitan ng limitadong decimal arithmetic sa MCP. Sinusubok ng mga test ang kilalang resulta, sero/na kabuuan ng mga probabilidad at pagbawi, pinakamataas na exposure, pag-round sa kalahating sentimo, at di-wastong input. Nananatiling **HINDI NAPATUNAYAN**; ang pag-compile ng Java dahil walang kumpletong Java project sa module na ito. |
| 07-05: Hindi naipapatupad ang mga muling binuong halimbawa ng Playwright at Azure bilang mga implementasyon ng publisher | [Gumagamit ang orihinal na browser code ng](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) mula sa `createServer` at ipinapakita ng seksiyon tungkol sa `modelcontextprotocol`; [ang managed hosting at isang](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) custom resource na walang implementasyon. `mcp.microsoft.com/v1` Pinalitan ng mga link sa source ng publisher at kongkretong hangganan ng eksperimento. Tinutukoy ng | source ng Playwright [ang aktuwal nitong package. Tinutukoy naman ng](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) source ng Azure [ang pagkakaiba ng mga tool ng serbisyo at remote hosting. Hindi pinatakbo ang alinman sa dalawang panlabas na implementasyon.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: May mga hindi tugmang package at lumang gabay sa host sa mga tagubilin sa pag-setup |
| Itinuturo ng orihinal na gabay ng vendor ang configuration ng VS Code sa | [; may mga lumang pangalan ng package ng MarkItDown, Playwright, at Dev Box sa mga linya 278, 319, at 338.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) Naglalaman ang binagong gabay ng `settings.json`mga link sa kasalukuyang gabay para sa host at naka-pin na ebidensiya mula sa publisher. Ang mga tamang pangalang nakadokumento ay Python | [, npm](microsoft-mcp-servers.md) , at ang nakalista sa direktoryo na `markitdown-mcp`. Nananatiling `@playwright/mcp`HINDI NAPATUNAYAN `@microsoft/devbox-mcp`ang pag-install; inalis ang mga hindi naka-pin na one-click na command sa halip na palitan nang hindi ipinapaalam. **07-07: Hindi na gabay para sa kasalukuyang serbisyo ang lumang command ng Foundry**; Ini-install ng orihinal na setup ng Foundry |
| ang eksperimental na implementasyong nakabatay sa Git. | [Tahasan](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) na sinasabi sa abiso ng publisher | na lipas na ang impormasyong iyon at itinuturo nito ang mga mambabasa sa isang remote preview. Pinananatili na ngayon ng gabay ang pagkakaibang iyon. Nananatiling [HINDI NAPATUNAYAN](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ang availability ng preview at suporta sa protocol. **07-08: Pinalalabis ng mga paglalarawan sa panlabas na server ang compatibility at mga resulta**. |
| Ipinapahayag ng orihinal na pangkalahatang-ideya ang | [epekto sa totoong mundo nang walang mga sukat;](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) inaangkin ng anekdota tungkol sa browser [na pumasa sa unang pagsubok ang nabuong test nang walang naipapatakbong artifact.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) May tahasang | hangganan sa pagpapatupad ng protocol na **HINDI NAPATUNAYAN** na ngayon ang bawat panlabas na integration. Hindi katumbas ng mga resulta ng discovery, sertipikasyon sa seguridad, o nasukat na ebidensiya ng pagiging produktibo ang mga paglalarawan sa source. Inalis ang hindi makuhang pagtukoy sa SQL blog at ang mga anekdotang walang suporta./Mga natuklasan ito tungkol sa dokumentasyon at reproducibility ng mga sample. Hindi inilalathala ng rekord na ito ang pribadong impormasyon tungkol sa mga kahinaan o nag-aangking isa itong kumpletong |

pagsusuri sa seguridad.
Mga source at pagsusuri ng bersyon
Ang

## URL ng pinakabagong specification

ay nag-redirect sa [sa panahon ng pagsusuring ito. Tinutukoy ng](https://modelcontextprotocol.io/specification/latest)
changelog na may bersyon `2026-07-28.md` ang mga stateless request, discovery, metadata ng resulta, mga field ng cache, at mga pagbabagong ginawa sa mga error code na ginamit ng mga test.
[Ang opisyal na tag ng Python SDK](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ay nalutas sa pamamagitan ng Git reference API ng GitHub
patungo sa commit

Iniulat ng naka-install na package ang bersyon `v2.3.0` . Nasa
sample README `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ang mga link sa source tungkol sa pagpaparehistro, prompt, `2.3.0`discovery, at paggamit. Orihinal na code para sa pagtuturo ang mga fixture ng larangan at formula.
Sinuri ang mga paglalarawan sa mga panlabas na kakayahan batay sa mga source ng publisher na ito: [Repository ng publisher](samples/python/README.md).
Sinuring rebisyon

Source

| README.md | pabilog na kabuuan ng mga probabilidad | Tingnan ang README.md |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [Mga limitasyon sa eksperimento](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Direktoryo](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) at [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Abiso sa paghinto sa suporta](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Iniuugnay ang mga paglalarawan ng Dev Box, SQL, at Microsoft 365 Agents Toolkit sa
direktoryo ng Microsoft, hindi sa pagsusuri sa mga implementasyon ng mga ito.
Walang pahayag na pinatakbo ang alinman sa sampung panlabas na integrasyon.

## Ulitin ang mga lokal na pagsusuri

Mula sa root ng repository sa PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Sa naitalang pagpapatakbo, inilagay ang virtual environment sa imbakan ng artifact ng session
sa halip na i-commit sa repository. Ginamit ng mga command ang ganap na path ng Python executable ng
kapaligirang iyon; ang bersyon na may relatibong path sa itaas ang
katumbas na daloy ng trabaho ng contributor.

| Pagsusuri | Naobserbahang resulta |
| --- | --- |
| Runtime | Windows x64, CPython `3.13.17` |
| Bagong pag-restore ng mga dependency | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Pag-compile ng Python | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| Nakadokumentong client | Exit 0; ang mga naobserbahang field ay nasa ibaba |
| Lint ng Markdown | Exit 0; CLI `0.24.2`, engine `0.42.2` |

Mga naobserbahang field ng client (sipi, hindi ang buong output):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Ang [mga integration test](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ay nagpapatunay na:

- Aktuwal na pagtuklas mula sa server nang walang caching, na sinundan ng mga naka-type na
  pagsusuri sa mga kakayahan, tool, resource, at prompt.
- Ang parehong paksa ng suporta at mga marker ng pagsusuri ng tao, ang nakapirming fixture sa pangangalagang pangkalusugan,
  at ang `"12.00"` resulta ng inaasahang pagkalugi.
- Limang kaso ng mga hangganang pinansyal, kabilang ang zero/na buong hangganan ng pagkalugi, pinakamataas na
  exposure, at pag-round up sa pinakamalapit na kalahati sa halagang kalahating sentimo.
- Mga tahasang error para sa hindi kilalang/nawawalang argumento ng fixture at labing-apat na di-wastong
  halagang pinansyal, kabilang ang mga hindi finite, negatibo, lampas sa saklaw,
  sobrang precision, maling uri, scientific notation, at mga input na may newline sa hulihan.
- JSON-RPC para sa nawawalang resource `-32602`.
- Ang buong nakadokumentong client bilang hiwalay na proseso.
- Mga raw na pagtuklas at listahan sa stdio **nang walang initialization**, kinakailangang resulta
  at mga field ng cache, metadata ng pagkakakilanlan ng server, at bersyong hindi sinusuportahan `-32022`.

Hindi nakadepende ang mga raw na request sa serialization ng high-level client.
Hindi ito lubusang pagsubok sa pagsunod sa protocol.

## Independiyenteng pagsusuri gamit ang Inspector CLI

Noong 2026-12-03, iniulat ng opisyal na Inspector CLI ang bersyon `2.17.0` at
matagumpay na inilista at tinawag ang mga tool ng bagong server sa **modernong** mode.
Na-verify ang read-only na source checkout sa
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Iniulat ng Node.js ang `v26.14.0`. Katibayan ito para sa **CLI na binuo mula sa source**,
hindi sa inilathalang npm package, browser UI, o pag-audit sa puno ng Inspector.

Parehong nagtapos nang may exit code zero ang mga pagpapatakbo. `tools/list` nagbalik ng tatlong tool:
`lookup_support_article`, `get_training_case`, at `estimate_demo_expected_loss`.
Ang pagtawag sa `estimate_demo_expected_loss` ay nagbalik ng `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, at `formula_version="demo-el-v1"`.

Ginagamit ng mga command sa ibaba ang parehong kapaligiran ng Python gaya sa itaas. Itakda ang `$node` sa
Node executable, `$inspector` sa
`clients\cli\build\index.js`, at `$artifacts` sa isang umiiral na pribadong pansamantalang
direktoryong naglalaman ng `inspector-client.json` na may `{}`. Nananatili ang config at state
sa pansamantalang direktoryong iyon, hindi sa configuration ng Inspector ng ibang user.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` pinananatili ang mga decimal input bilang mga string sa halip na umasa sa
pagko-convert ng value ng/key. Naglulunsad ang bawat command ng sarili nitong proseso ng stdio server.
Na-save sa naitalang pagpapatakbo ang kumpletong mga JSON file ng resulta pati ang kaukulang
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, at
`module07-inspector-loss.stderr.log` sa imbakan ng artifact ng session. Sinuri ang mga na-parse na
resulta upang matiyak na eksaktong tatlong tool ang naroon at matagumpay ang sintetikong
resulta ng inaasahang pagkalugi na `"12.00"`.

Nagdaragdag ito ng ebidensiya mula sa iba pang client para lamang sa lokal na server. Hindi nito bineberipika ang
mga panlabas na integrasyon, HTTP, mga daloy ng trabaho sa UI, o ganap na pagsunod sa protocol.

## Mga limitasyon at patuloy na validation

**HINDI BERIPIKADO:** HTTP transport at mga header, remote na OAuth/awtorisasyon, cloud
deployment, mga daloy ng trabaho sa browser, mga integrasyon sa database ng EHR,/mga integrasyon ng database, mga tawag sa provider,
klinikal na pagiging epektibo, bisa ng risk model, pagsunod sa mga regulasyon, mga pagbabago sa panlabas na server,
pagpapatakbo sa sistemang hindi Windows, at mga bersyon ng runtime maliban sa CPython
`3.13.17`. Walang alinman sa mga ito ang kinailangan o sinubukan sa mga lokal na fixture test.

Mga direktang pin ng bersyon ang mga dependency, hindi kumpletong transitive lockfile.
Kailangan ng bagong ebidensiya para sa availability ng package sa hinaharap at sa mga bagong malinis na restore.
Hindi pinatutunayan ng pagpasa sa mga pagsusuring ito ang pagiging bago o kaligtasan sa hinaharap.

Binubuo ang kontrata ng validation ng `requirements-test.txt`, ng command na pytest
sa itaas, at ng nakadokumentong command ng client. Ibinigay ito sa
may-ari ng koordinasyon ng root-CI; hindi binabago ng pagbabagong ito na para lamang sa module ang mga root workflow
o inaangkin na pinatakbo na ang mga workflow na iyon.

Mga pagbabagong Ingles na nangangailangan ng karaniwang awtomatikong muling pagsasalin:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, at
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Walang file sa ilalim ng `translations/` o `translated_images/` ang binago.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->