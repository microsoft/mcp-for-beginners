# Lokal na bearer authentication

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na server na protektado ng bearer credential.

## Mga matututuhan mo

Magpadala ng token na pang-edukasyon kasama ng isang request at obserbahan ang pagtanggi sa isang hindi wastong token.

## Mga kinakailangan

Gumamit ng Node.js 26.14.0 LTS. Isa itong lokal na kredensyal na pang-edukasyon, hindi isang OAuth
authorization server o disenyo ng production authentication. Kailangan ng mga remote na deployment ang
HTTPS at ang authorization flow na tinutukoy ng specification.
Suriin muna ang [aralin tungkol sa authentication](../../../README.md) bago magpatuloy.

## Mag-set up at magpatakbo

Mula sa direktoryong ito, i-install ang mga dependency at buuin ang sample:

```sh
npm ci
npm run build
```

Sa PowerShell, bumuo ng random na token na pang-edukasyon at simulan ang server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopyahin nang pribado ang ipinapakitang token; huwag itong i-commit o ibahagi ang output ng terminal.
Sa pangalawang PowerShell terminal sa direktoryong ito, itakda ang
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` at patakbuhin
`npm run client`.
Tinutuklas ng naka-pin na client ang server at tinatawag ang `get-current-time`.
Inililista ng output ang tool na iyon at kasama rito ang kasalukuyang oras sa UTC; nag-iiba ang oras.
Nagbi-bind lang ang server sa `127.0.0.1:8000`, sinusuri ang Host at Origin, at bineberipika ang
bearer credential sa bawat request. Hindi ito gumagawa ng MCP session.

Palitan ang value ng environment ng client upang matiyak na `401 Unauthorized`. Tinatanggihan din ang mga nawawalang
kredensyal at mga kredensyal na walang `Bearer` prefix.

## Mga konsepto

Nagbibigay ng access ang bearer credential sa sinumang magharap nito. Panatilihin itong pribado.
Inihahambing ng sample na ito ang isang lokal na token; hindi ito nag-iisyu o nagbeberipika ng mga OAuth token.

## Pag-troubleshoot

Kung hindi makakonekta ang client, tiyaking tumatakbo pa rin ang server, iisang token ang
ginagamit ng dalawang terminal, at walang ibang prosesong gumagamit sa port 8000.

## Suriin ang iyong pagkaunawa

Isa ba itong production OAuth implementation? Hindi. Gumagamit ang halimbawang ito
ng lokal na bearer credential at hindi nagpapatupad ng authorization server.

## Buod

Nagpapadala ang client ng lokal na token na pang-edukasyon sa server kasama ng bawat request.

## Ano ang susunod

Magpatuloy sa [solusyon sa authentication](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->