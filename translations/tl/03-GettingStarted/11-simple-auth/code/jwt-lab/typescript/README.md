# Matutuhan ang mga nilagdaang claim ng JWT sa TypeScript

Nakaayon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nilalagdaan at bine-verify ng lokal na pagsasanay na ito ang isang JSON Web Token (JWT) gamit ang nakapirming
lihim para sa pagtuturo. Hindi ito nagpapatakbo ng MCP server o nagpapatupad ng OAuth. Huwag gamitin
ang lihim o mga nabuong token para sa tunay na pagpapatotoo.

## Mga matututuhan mo

Lumagda sa isang JWT at suriin ang mga claim na ibinabalik ng pag-verify.

## Mga paunang kailangan

Gamitin ang Node.js 26.14.0 LTS at basahin muna ang
[aralin tungkol sa pagpapatotoo](../../../README.md) muna. Mula sa direktoryong ito,
i-install ang mga naka-lock na dependency:

```sh
npm ci
```

## Patakbuhin ang code

```sh
npm run build
```

```sh
npm start
```

May nabuong token at mga na-decode na claim sa output. Nag-iiba ang mga oras ng pag-isyu at pag-expire.
Nag-iiba ang mga oras. Kung mabigo ang pag-verify, tingnan ang error na inililimbag ng programa; huwag
magbahagi ng totoong kredensyal o mga token kapag humihingi ng tulong.

## Mga konsepto

Naglalaman ang JWT ng mga claim, gaya ng subject at expiry. Nakakatulong ang lagda nito na matukoy ang mga pagbabago sa mga claim na iyon; hindi
nagpapatupad ng pag-login sa OAuth ang paglagda sa isang token.

## Suriin ang iyong pagkaunawa

Dapat mo bang gamitin ang nakapirming lihim ng lab na ito para sa tunay na pagpapatotoo? Hindi. Isa lamang itong
halaga para sa pagtuturo.

## Buod

Nilalagdaan at bine-verify ng halimbawa ang isang token para sa pagtuturo gamit ang iisang lihim.

## Ano ang susunod

Tuklasin ang [lokal na solusyon sa awtorisasyon gamit ang JWT](../../../solution/typescript/README.md),
na gumagamit ng nabuong lihim at sumusuri sa saklaw ng awtorisasyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->