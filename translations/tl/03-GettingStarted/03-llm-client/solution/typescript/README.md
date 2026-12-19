# Pagpapatakbo ng sample na ito

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumagamit ang client na ito ng malaking language model (LLM) mula sa isang provider: inililista nito ang mga
tool ng MCP server, ipinapasa ang mga ito sa modelo, at tinatawag ang tool na pinili ng modelo.

## Ano ang matututuhan mo

Ipasa ang mga depinisyon ng MCP tool sa isang modelo at isagawa ang pinili nitong tool.

## Mga kinakailangan

Kailangan mo ng [Node.js](https://nodejs.org/) 26.14.0 LTS at isang model deployment sa
Microsoft Foundry (Azure OpenAI). Gumamit ng sinusuportahang release ng Node.js LTS.
Patakbuhin ang mga command sa ibaba mula sa direktoryong ito. Maaaring magkaroon ng singil ang mga kahilingan sa provider.

## -1- I-install ang mga dependency

```bash
npm ci
```

## -2- I-configure ang Microsoft Foundry

Para sa offline na pagsusuri, patakbuhin ang `npm test`. Binubuo nito ang sample, ginagaya ang model
endpoint sa localhost, at sinusubok ang pag-apruba at pagtanggi kapag hindi interactive. Hindi
nito bine-verify ang aktibong deployment sa Microsoft Foundry.

Mag-deploy ng aktibong modelo gaya ng `gpt-5.1` sa Microsoft Foundry, pagkatapos ay itakda ang:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Sa PowerShell, itakda ang parehong value gamit ang:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Palitan ang mga placeholder ng sarili mong value. `AZURE_OPENAI_DEPLOYMENT` ang pangalan ng deployment,
na maaaring iba sa pangalan ng modelo. Huwag i-commit ang mga key.
Tinatanggap ng provider ang prompt at mga paglalarawan ng tool. Gumamit ng mga hindi sensitibong
halimbawa at suriin ang mga patakaran ng provider mo sa pangangasiwa ng data.

## -3- Buuin ang sample

```bash
npm run build
```

## -4- Patakbuhin ang client

```sh
npm run client
```

Sinisimulan ng client ang server (`build/index.js`) sa pamamagitan ng karaniwang input at
output (stdio) at lalabas ito kapag tapos na. Dapat kang makakita ng resultang katulad nito:
Kung pumili ang modelo ng tool, suriin ang pangalan at mga argumento nito at ilagay ang `y` upang
aprubahan ito. Kapag tinanggihan ito o hindi interactive ang input, awtomatikong tatanggihan ito. Maaaring
sumagot ang modelo nang hindi pumipili ng tool.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Ipinapakita ng sample na ito ang resulta ng tool; hindi nito ipinapadala ang resultang iyon pabalik sa
modelo para makakuha ng pinal na sagot. Kasama sa mga log ang mga argumento at resulta ng tool, kaya gumamit ng
mga hindi sensitibong input at suriin ang mga log bago ibahagi ang mga ito.

## Pag-troubleshoot

Kung iniulat ng client na `AZURE_OPENAI_ENDPOINT` at
`AZURE_OPENAI_API_KEY` ay kinakailangan, itakda ang dalawa sa terminal kung saan mo pinapatakbo ang
client. Kung hindi mahanap ang deployment, tingnan ang endpoint at
`AZURE_OPENAI_DEPLOYMENT` sa iyong deployment sa Foundry.

## Suriin ang iyong pagkaunawa

Pinatutunayan ba ng offline na pagsubok na gumagana ang deployment mo sa Foundry? Hindi. Ginagaya nito ang
model endpoint at hindi sinusuri ang awtorisasyon sa cloud.

## Buod

Pumipili ng tool ang modelo at isinasagawa ito ng MCP client.

## Ano ang susunod

Magpatuloy sa [gamit ang server sa VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->