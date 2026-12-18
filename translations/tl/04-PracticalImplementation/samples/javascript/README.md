# Praktikal na server sa JavaScript

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang Node.js `26.14.0`, `@modelcontextprotocol/server` at test client `2.4.0`,
at Zod `4.6.7`. Isa ito sa mga opsyon sa
[praktikal na aralin sa implementasyon](../../README.md), na tinatayang aabot ng 60–120
minuto, hindi kasama ang pagse-set up at pag-download. Alamin ang mga pangunahing kaalaman sa JavaScript at MCP tools.
Patatakbuhin mo ang server, susubukan ang isang tool at resource, at tutukuyin kung aling mga
tugon ang ginagaya lamang.
Ang SDK ay ang library na ginagamit sa pagbuo ng server. Tinutukoy ng resource template ang
mga address na may bahaging nagbabago; tinitiyak ng schema validation na nasa inaasahang anyo ang mga argumento ng tool.
Ang monitoring event ay mensaheng inilalabas ng programa
para itala ang nangyari.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) ay nagpapakita ng completion tool, isang naka-template na
`search://{query}` resource, schema validation, at mga lokal na monitoring event.
Ang identifier ng modelo ay `demo-model`: ginagaya lamang ang mga tugon, bilang ng token, at pagkaantala
. Walang kinokontak na AI o search provider, at hindi ito halimbawa ng streaming
na pagbuo. Mga piraso ng teksto ang mga token na ginagamit ng modelo; ginagaya lamang ang bilang ng token sa halimbawang ito,
hindi ito mga sukat ng paggamit ng modelo.

## Mag-install at magpatakbo

Mula sa direktoryong ito:

```powershell
npm ci
npm start
```

Naghihintay ang server ng client sa pamamagitan ng karaniwang input/at output (stdio). Huwag mag-type ng
mga shell command dito. Napupunta ang mga log sa karaniwang error (stderr); nakalaan ang karaniwang output
(stdout) para sa mga mensahe ng MCP.
Pindutin ang Ctrl+C para ihinto ang server. Para subukan ito nang walang Inspector, ihinto ito
at patakbuhin ang pinagsasaluhang test suite sa ibaba; sarili nitong server ang inilulunsad ng suite.

Ginagamit ng implementasyon ang mga `registerTool` at `registerResource`
method ng SDK. `serveStdio` sinisimulan ang komunikasyon gamit ang kasalukuyang protocol at
tinatanggihan ang mga mas lumang pagbubukas ng koneksyon. Hindi pinipili ng listahan lamang ng mga sinusuportahang bersyon
kung paano ipinapadala ang mga mensahe.

## Patakbuhin ang mga pinagsasaluhang protocol test

Inilulunsad ng suite ang server na ito at ang ginawang TypeScript variant:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Nagbibigay-daan ang discovery sa client na malaman kung ano ang sinusuportahan ng server. Sinusubukan ng apat na test ang
aktuwal na discovery, ang completion tool, di-wastong input ng modelo,
mga resource template at pagbasa sa mga ito, pare-parehong paglilista ng tool, kahilingan at
metadata ng cache, mga hindi sinusuportahang bersyon, at kawalan ng mga lumang handshake. Inilalarawan ng metadata ng cache
kung maaaring iimbak at gamitin muli ang isang resulta.
Ginagamit ng mga ito ang tunay na opisyal na SDK at mga raw stdio message, hindi isang ginayang protocol.
Asahan ang apat na test na papasa at walang mabibigo. Kung `npm ci` bumagsak ang
test, tingnan ang bersyon ng Node at ang koneksiyon sa package registry. Kung hindi mahanap ng suite ang
TypeScript build, ulitin ang mga hakbang sa pag-install at pagbuo nito bago patakbuhin ang `npm test`.

## Siyasatin ang server

Sundin muna ang [pagse-set up ng Inspector CLI](../../README.md#inspector-cli-setup) .
Mula sa direktoryong ito:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Kung hindi, bilang default ay gumagamit ang mga ad-hoc na Inspector command ng panahong legacy protocol.
Walang remote listener o implementasyon ng OAuth ang halimbawang ito. Ang OAuth ay isang
framework para magbigay ng access sa mga serbisyo; dito, ang hangganan ng tiwala ay ang
lokal na prosesong naglulunsad sa server.

## Suriin at magpatuloy

Hanapin ang `completion` pagpaparehistro sa [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Ano ang
ibinabalik nito nang hindi kumokontak ng modelo?

Sinusuri ng server ang mga input ng tool at nagbibigay ng resource template; ginagaya lamang ang mga tugon nito sa
completion at search. Bumalik sa
[ehersisyo ng aralin](../../README.md#exercise) o subukan ang
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->