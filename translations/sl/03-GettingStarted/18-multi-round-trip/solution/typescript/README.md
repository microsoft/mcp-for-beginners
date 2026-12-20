# Vnos z več izmenjavami v TypeScriptu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spoznajte tipizirane pomočnike za elicitation, podpisano stanje, izrecni uporabniški vnos in ponovni poskus
z novim ID-jem. Preberite [meje identitete in ponovnega predvajanja](../../README.md#protect-continuation-state).

## Predpogoji in nastavitev

Za standardni izvajalnik testov iz standardne knjižnice uporabite Node.js 26.14.0 in Python 3.13.17.
V tem imeniku:

```powershell
npm ci
npm run build
```

Modularni odjemalec/strežnik/osnovni paketi so zaklenjeni na različico 2.4.0, adapter Node pa na
2.1.2, Zod na 4.6.7, TypeScript pa na 6.0.3. Najnižja podprta različica modularnega SDK-ja
je 2.0.0; ta vzorec uporablja novejšo različico, določeno v repozitoriju.

Nastavitev `cross-spawn` zaklene različico na izdajno objavo 7.1.1 izvornega projekta
`f408280b07671b1c24d22c7282259016da80403a`, skladno s konvencijo repozitorija
za popravljeno odvisnost, ki zažene procese v sistemu Windows. npm preveri
celovitost arhiva v datoteki lock; obhajanje TLS ni potrebno.

## Zaženite

```powershell
npm run client
```

Pričakujte `input_required: original request has ended`. Vnesite `brief` ko
ste pozvani. Polje `complete:` content vsebuje `brief note about MCP`.
Ponovite z `decline` ali `cancel`; pričakujte rezultat z napako brez opombe.

Za HTTP pustite ta strežnik zagnan:

```powershell
npm start -- --http
```

V drugem terminalu:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interakcija je enaka. Strežnik ustavite s Ctrl+C.

## Preverjanje

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Pričakujte pet uspešno opravljenih testov in `preview_note` orodje. Testi zaženejo in ustavijo
lastne strežnike. Inspector preverja odkrivanje; testi odjemalca SDK preizkusijo
celotno izmenjavo. Glejte [izvorno kodo API-ja in dokaze](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->