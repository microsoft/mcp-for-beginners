# Lokal na awtorisasyon ng JWT

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na server na sumusuri sa nilagdaang token para sa pagsasanay at sa saklaw nito.

## Ang matututuhan mo

Bumuo ng token, tumawag sa isang protektadong tool, at suriin ang isang tinanggihang saklaw.

## Mga kailangan

Gumamit ng Node.js 26.14.0 LTS. Itinuturo ng lokal na pagsasanay na ito sa HS256 ang pagpapatunay ng token at
pagsusuri sa saklaw, hindi ang OAuth para sa production. Huwag itong ilantad sa publiko o muling gamitin ang mga
token para sa pagsasanay.
Basahin muna ang [aralin tungkol sa pagpapatotoo](../../README.md) bago magpatuloy.

## Mag-set up at magpatakbo

Mula sa direktoryong ito, i-install ang mga dependency at buuin ang proyekto:

```sh
npm ci
npm run build
```

Bumuo ng lihim na panglagda sa PowerShell, pagkatapos ay gumawa ng token na panandalian ang bisa:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Iniimbak ng generator ang token sa hindi sinusubaybayang `.env.token` file nang hindi
ito inililimbag o binabago ang `.env`. Pinapalitan ito kapag bumuo ng panibagong token `.env.token`.
Huwag ibahagi ang token o i-commit ang file. Limitahan ang access sa file gamit ang mga pahintulot ng
iyong operating system. Mag-e-expire ang token pagkalipas ng isang oras.
Sa mga POSIX system, nagtatakda ang generator ng mga pahintulot para lamang sa may-ari bago magsulat,
pati na kapag pinapalitan ang kasalukuyang file. Sa Windows, ikaw mismo ang mag-configure ng ACL ng file;
hindi nagbibigay ng proteksiyon sa Windows ACL ang mga POSIX mode bit.
Sa pangalawang terminal sa direktoryong ito, patakbuhin ang `npm run client`. Binabasa ng client ang
token na ito at itinatakda ang `2026-07-28`;
sinusuri ng server ang HS256, pag-expire, issuer, audience, user, at `User.Read` saklaw
sa bawat kahilingan. Itakda rin ang parehong `JWT_SECRET` kapag muling sinimulan ang server.

Naka-bind ang server sa `127.0.0.1:8000/mcp`, tinatanggihan ang mga hindi pinagkakatiwalaang halaga ng Host/at Origin,
at hindi ito nagpapanatili ng mga transport ng session. `process-files` tumatanggap ng listahan ng mga file nito
nang tahasan sa halip na magpanatili ng nakatagong estado para sa bawat session. Iniuulat ng client ang
bilang: binibilang ng halimbawa ang mga ibinigay na pangalan; hindi nito `Files processed: 3`binabasa ang mga file na iyon. Sa
, palitan ang kinakailangang saklaw mula sa `src/server.ts`patungong `User.Read`
, buuin muli at simulan muli upang makita ang isang `User.Write`. Ibalik ang orihinal na `403`saklaw at buuin muli kapag tapos na.
Mga konsepto

## Ang isang JSON Web Token

JWT (ay naglalaman ng mga claim gaya ng issuer at audience nito.) Nilalagdaan ng HS256 ang token gamit ang iisang lihim; tinutukoy ng isang saklaw ang isang pahintulot.
Hindi ito isang authorization server ng OAuth; lokal na pagsasanay lamang ito.
Pag-troubleshoot

## Kung mag-ulat ang client o ang script na sumusuri sa token ng

patakbuhin ang `Run npm run generate first`,
mula sa direktoryong ito upang likhain ang `npm run generate` , pagkatapos ay subukang muli. `.env.token`Kung makatanggap ang client ng

, bumuo ng bagong token gamit ang parehong `401`na ginagamit ng tumatakbong server. Tiyaking tumatakbo ang server kung tinanggihan ang `JWT_SECRET`
koneksiyon.
Patakbuhin ang mga regression test

## Patakbuhin ang

mula sa direktoryong ito para sa mga regression test sa pagbuo ng token at sa file ng token `npm test` . Pinapatakbo rin ng pinagsasaluhang JavaScript validation suite ang mga test na ito.
Nilalaktawan sa Windows ang POSIX permission test at hindi nito sinusuri ang mga Windows ACL.
Suriin ang iyong pagkaunawa

## Sapat ba ang wastong lagda lamang upang magbigay ng access? Hindi. Sinusuri rin ng server na ito ang

mga claim ng token at ang kinakailangang saklaw nito.
Buod

## Sinusuri ng server ang lagda ng token, mga claim nito, at ang kinakailangang saklaw.

Ano ang susunod

## Magpatuloy sa

OAuth [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->