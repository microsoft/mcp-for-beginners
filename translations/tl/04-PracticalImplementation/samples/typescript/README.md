# Praktikal na server gamit ang TypeScript

Para sa araling ito, kailangan ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, at Zod
`4.6.7`. Isa ito sa mga opsyon sa
[aralin sa praktikal na implementasyon](../../README.md), na tinatayang aabot ng 60–120
minuto, hindi kasama ang pagse-set up at pag-download. Dapat ay alam mo ang mga pangunahing kaalaman sa TypeScript at mga tool ng MCP.
Bubuuin at patatakbuhin mo ang server, susubukan ang naka-type nitong tool at resource, at
tutukuyin kung aling mga tugon ang ginagaya lamang.
Ang SDK ay ang library na ginagamit sa pagbuo ng server. Tinutukoy ng template ng resource ang
mga address na may bahaging nagbabago, at sinusuri ng validation ang mga uri ng argumento ng tool.
Ang mga monitoring event ay mga mensaheng inilalabas ng program para itala ang mga nangyari.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) ay nagpapakita ng pagpaparehistro ng naka-type na tool, validation,
mga monitoring event, at ang `test://{query}` template ng resource. Ang `demo-model`
mga resulta ng completion at paghahanap nito ay ginagaya lamang; hindi kailangan ng mga kredensyal ng provider.
Hindi nangangahulugan ang mga opsyon sa completion na may tunay na implementasyon ng streaming o
pagbuo ng modelo.

## Mag-install, mag-build, at magpatakbo

Mula sa direktoryong ito:

```powershell
npm ci
npm run build
npm start
```

Naghihintay ang server ng client sa pamamagitan ng karaniwang input/output (stdio). Ginagamit nito ang
`serveStdio` upang simulan ang kasalukuyang protocol at tanggihan ang mas lumang mga
pagsisimula ng koneksyon. Napupunta ang mga log sa karaniwang error (stderr), hindi sa karaniwang output (stdout),
na nagdadala ng mga mensahe ng protocol.
Pindutin ang Ctrl+C upang ihinto ito. Para subukan ito nang walang Inspector, ihinto ito at patakbuhin
ang mga nakabahaging test sa ibaba; sarili nilang server ang inilulunsad ng mga ito.

## Subukan ang dalawang implementasyon ng Node

Matatagpuan ang nakabahaging test suite sa
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
I-install din ang dependency ng client nito:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Sa pamamagitan ng discovery, malalaman ng client kung ano ang sinusuportahan ng server. Sinisimulan ng apat na pagsusuri
ang dalawang server at sinasaklaw ang discovery, mga operasyon ng tool at resource, mga di-wastong modelo,
at mga hindi sinusuportahang bersyon. Sinusuri rin ng mga ito ang
metadata ng resulta at cache: inilalarawan ng metadata ng cache kung maaaring
imbakin at gamitin muli ang isang resulta.
Asahan ang apat na test na papasa at walang mabibigo. Kung may nawawalang dependency, tiyaking
na `npm ci` matagumpay itong naisagawa sa parehong direktoryo. Kung nawawala ang build, patakbuhing muli ang
`npm run build` sa direktoryong ito.

## Suriin ang na-compile na server

Sundin muna ang [pagse-set up ng Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Walang HTTP listener o implementasyon ng OAuth ang halimbawang ito. Ang OAuth ay isang
framework para magbigay ng access sa mga serbisyo. Huwag ilantad ang transport na subprocess na ito
bilang remote service na walang authentication.

## Suriin at magpatuloy

Hanapin ang naka-type na `completion` pagpaparehistro sa [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Ano ang ibinabalik nito nang hindi kumokontak ng modelo?

Gumagamit ang server ng pagpaparehistro ng naka-type na tool at sinusuri nito ang mga input. Ginagaya lamang ang mga resulta ng completion
at resource; walang kinokontak na provider. Bumalik sa
[pagsasanay ng aralin](../../README.md#exercise) o subukan ang
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->