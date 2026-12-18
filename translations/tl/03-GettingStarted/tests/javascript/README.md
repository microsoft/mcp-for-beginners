# Mga pagsusuri sa protocol ng JavaScript at TypeScript

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ano ang matututunan mo

Gamitin ang opsyonal na sangguniang ito para sa mga nasa intermediate na antas kasabay ng
[Pagsubok at pag-debug](../../08-testing/README.md).
Bahagi ito ng pagtatantiyang 45–90 minuto para sa araling iyon, hindi kasama ang pagse-set up.
Patatakbuhin mo ang mga sample test, at susuriin kung tumutugon nang tama ang mga server
sa isang totoong MCP client.

## Mga kinakailangan

Kumpletuhin ang [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Para magbalik-aral tungkol sa mga tool, resource at prompt, tingnan ang
[Mga pangunahing konsepto](../../../01-CoreConcepts/README.md).
Gamitin ang Node.js 26.14.0 LTS at npm. Bash ang ginagamit ng mga utos sa ibaba (Git Bash sa
Windows) mula sa root ng repository. Basahin ang [Module 02](../../../02-Security/README.md)
bago gawin ang mga sample ng authentication. Hindi kailangan ng totoong mga kredensyal para sa mga test.

## Paano gumagana ang mga pagsusuri

May sarili-sariling dependency ang bawat sample. Ini-import ng shared runner ang SDK 2.4.0
mula sa sample na first-server sa halip na mag-install ng isa pang kopya. Ang Node
adapter ay bersyong 2.1.2; naka-pin sa 2.0.4 ang mga sample na gumagamit ng MCP Apps extension.

## Hakbang 1: Mag-install at mag-build

I-install ang eksaktong mga package sa bawat lockfile bago mag-build. Binubuo rin ng parent
[MCP Apps](../../15-mcp-apps/README.md) launcher ang `my-app` kaya kailangan munang i-install ang mga package ng dalawa
bago ito patakbuhin. Patakbuhin ang block na ito sa Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Hakbang 2: Subukan ang mga indibidwal na sample

Patakbuhin ang sarili-sariling test ng mga sample mula sa root ng repository:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Hakbang 3: Subukan ang mga server nang magkakasama

Patakbuhin nang isang beses ang shared protocol suite mula sa root ng repository:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Tiyaking zero ang mga failure sa huling buod ng test ng Node. Kung mag-ulat ang runner na may nawawalang
SDK package o `build/index.js`, tingnan kung aling sample ang
binanggit sa error. Tapusin ang dalawang loop sa hakbang 1 bago ulitin ang hakbang 3.

Sinisimulan ng runner ang siyam na server na gumagamit ng standard input at output (stdio),
tatlong HTTP target, at isang test host para sa MCP Apps. Ginagamit ng mga client nito ang
`2026-07-28` revision nang hindi bumabalik sa mas lumang bersyon. Tinutuklas nila ang mga
feature, naglilista at tumatawag ng mga tool, at nagbabasa ng mga resource, template at prompt
kung mayroon. Direktang sinusuri rin ng iba pang pagsusuri ang mga mensahe: halimbawa,
ibinabalik ng hindi sinusuportahang bersyon ang `-32022` at ibinabalik ng nawawalang resource ang `-32602`.

Nagta-transpile at nagpapatakbo rin ang parehong suite ng aktuwal na standalone
`02-client/client_example_typescript.ts`, gayundin ang pagpapatakbo sa na-build na basic
client.

Saklaw ng mga HTTP check ang mga routing header, pagsusuri sa lokal na Host at Origin,
mga pagkabigo sa authentication, at mga pagsusuri ng token mula sa
[Simple authentication](../../11-simple-auth/README.md):
scope, user, issuer, audience at expiry. Sinusuri rin ng mga ito ang
kawalan ng mga protocol session header at tinitiyak na walang standalone
GET stream.
Gumagamit ang JWT exercise ng mga filename na tahasang ibinigay, hindi ng estado ng koneksyon.
Ehersisyo ito sa pagpirma ng token, hindi isang MCP server, ang standalone JWT lab.

Ginagaya ng mga test ng model-client ang provider habang pinapatakbo ang totoong MCP
server. Hindi kailangan ng mga kredensyal sa cloud, deployment, o mga serbisyong may bayad.
Nangangailangan ng hiwalay na beripikasyon ang pag-render sa browser, mga live na tawag sa provider, mga external na integrasyon sa editor, at
container/deployment sa cloud.

## Inspector

Gamitin ang Inspector 2.18.0 kasama ng `--protocol-era modern`. Kung magbalik ng 404 ang registry
para sa bersyong ito, i-build ang
[opisyal na release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
sa halip na palitan ito ng mas lumang package. Hindi mga Inspector run ang mga SDK test.

Pinapasimple ng Inspector ang ipinapakitang output. Sinusuri rin ng mga shared test ang
mga field sa orihinal na mga mensahe ng protocol.

## Suriin ang iyong pagkaunawa

Nangangahulugan ba ang pumasa na model-client test na naka-configure ang iyong live na provider?
Hindi. Ginagaya ang tugon ng modelo; tumatawag pa rin ang client sa isang totoong lokal na
MCP server.

## Buod at susunod na hakbang

Sinusuri ng mga nakatuong test ang mga indibidwal na sample. Sinusuri ng shared suite ang mga
mensahe na ipinagpapalitan ng mga client at server. Bumalik sa
[Pagsubok at pag-debug](../../08-testing/README.md) para magplano ng sarili mong test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->