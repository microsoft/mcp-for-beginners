# Pagpapatakbo ng halimbawang ito

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ginagamit ng halimbawang ito ang opisyal na Rust SDK `rmcp` 3.12.1.

Magpatakbo ng client na nag-uugnay sa isang modelo at lokal na calculator server.

## Mga matututuhan mo

Hayaang pumili ang isang modelo ng tool at ibalik ang resulta ng tool para sa panghuling sagot.

## Mga paunang kailangan

Gumamit ng Rust 1.100.1 (edition 2024); tingnan ang [opisyal na gabay sa pag-install](https://www.rust-lang.org/tools/install).
Gumamit ng buong clone ng repository na may kasamang katabing Rust server at Microsoft
Foundry model deployment. Patakbuhin ang mga command mula sa direktoryong ito. Maaaring magkaroon ng mga singil ang mga kahilingan sa provider.
Maaaring magkaroon ng mga singil.
Ipinapadala sa provider ang nakapirming arithmetic prompt at mga depinisyon ng tool,
gayundin ang resulta ng tool kapag pumili ng tool ang modelo. Gumamit ng mga halimbawang hindi sensitibo
kung babaguhin mo ang prompt.

Tinatawag ng client ang naka-deploy na Microsoft Foundry model sa pamamagitan ng Azure OpenAI
v1 endpoint.

> [!NOTE]
> Ang halagang ipinapasa bilang `model` ay pangalan ng iyong Foundry deployment, at hindi ito kinakailangang
> ang pangalan ng mismong modelo.

## -0- I-configure ang Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Buuin ang halimbawa

```bash
cargo build --locked
```

## -2- Patakbuhin ang halimbawa

```bash
cargo run --locked
```

Sinisimulan ng client ang calculator MCP server mula sa `01-first-server/solution/rust`
mismo (gamit ang `cargo run`), kinukuha ang listahan ng mga tool nito, at hinihiling sa naka-deploy na modelo na
magdagdag ng dalawang numero. Kung pipili ang modelo ng `add`, ipapakita ng client ang iminungkahing
pangalan at mga argumento para sa pag-apruba. Ilagay ang `y` para patakbuhin
ito; tatanggihan ang tawag kung iba ang sagot o kung patatakbuhin ito nang walang interactive na terminal.
Hindi garantiya ng kaligtasan ng isang tool ang pag-apruba. Kung maaaprubahan,
ipapadala ng client ang resulta pabalik sa modelo at ipi-print ang panghuling sagot. Maaaring mag-iba ang pananalita at asal ng modelo.
Maaaring ganito ang hitsura ng output:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Gumagamit ang koneksyon ng MCP ng `server/discover` nang walang handshake ng pagsisimula.
Isinasama ng SDK sa bawat kahilingan ang bersyon at mga kakayahan ng client.

## -3- Subukan nang walang mga kredensyal sa cloud

```bash
cargo test --locked
```

Gumagamit ang pagsubok ng lokal na mock ng endpoint ng modelo at ng totoong Rust MCP server.
Sinusuri nito kung tatanggihan ang tool na pinili ng modelo kapag hindi interactive ang input.
Sinusubukan din ang helper para sa pag-apruba gamit ang mga sagot na inaprubahan, tinanggihan, at walang laman.
Hindi ito tumatawag sa Azure o nangangailangan ng key. Ang live na Foundry
run ay nangangailangan ng sarili mong deployment at mga kredensyal.

## Mga natutuhan mo

I-convert ang mga MCP tool schema sa mga depinisyon ng function ng modelo at ibalik sa modelo ang mga resulta ng tool.

## Pag-troubleshoot

Kung hindi magsimula ang server, tiyaking kasama sa buong clone ang katabing Rust
server. Kung may mga error mula sa provider, tingnan ang endpoint, deployment, at key sa
parehong terminal nang hindi ibinabahagi ang key.

## Suriin ang iyong pagkaunawa

Nakikipag-ugnayan ba ang `cargo test` sa cloud model? Hindi. Gumagamit ito ng lokal na mock ng modelo.

## Buod

Pinapatakbo ng client ang tool na pinili ng modelo at ibinabalik sa modelo ang resulta.

## Ano ang susunod

Magpatuloy sa [paggamit ng server sa VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->