# Naloga za aplikacijo Kamen, papir, škarje

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To je začetni projekt za stdio, ne pa zbirka datotek, ki bi jih kopirali v drug projekt.

## Kaj se boste naučili

Razširite predstavitev rezultata orodja v aplikaciji MCP.

## Predpogoji

Preglejte [lekcijo MCP Apps](../../README.md) in uporabite Node.js 26.14.0 LTS
s popolnim klonom repozitorija.

## Zgradite in zaženite

Iz tega imenika:

```sh
cd my-app
npm ci
npm run build
```

Iz `my-app`, konfigurirajte sodoben gostitelj, združljiv z MCP Apps, da zaženete strežnik
z `node --import tsx main.ts`, ali pa ga zaženite in pokličite z orodjem Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Rezultat sporoča zmago, poraz ali neodločen izid; izbira strežnika je naključna.
Gostitelj ali Inspector zažene strežnik prek standardnega vhoda in izhoda
(stdio), zato za to povezavo ne zaženite ločenega `npm start` .

## Razširite aplikacijo

Orodje `play-rps` se poveže z vključenim `ui://get-time/mcp-app.html` virom.
Razširite prikaz rezultatov v `src/mcp-app.ts`, nato znova zgradite. Uporabite
[celoten primer HTTP](../../code/typescript/README.md) za povezavo z
vključenim gostiteljem brskalnika namesto konfiguriranja namiznega gostitelja stdio.

## Odpravljanje težav

Če vira uporabniškega vmesnika ni mogoče naložiti, ga znova zgradite iz `my-app` za ustvarjanje njegove kode HTML.
Če Inspectorja ni mogoče namestiti iz vašega registra, glejte
[alternativo z gradnjo iz izvorne kode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Preverite svoje razumevanje

Ali ta začetni komplet stdio vključuje gostitelja brskalnika? Ne. Za testiranje v brskalniku uporabite povezani HTTP
primer in njegovega gostitelja.

## Povzetek

Gostitelj upodobi vir aplikacije, povezan z `play-rps` orodjem.

## Kaj sledi

Primerjajte svoje spremembe s [celotnim primerom HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->