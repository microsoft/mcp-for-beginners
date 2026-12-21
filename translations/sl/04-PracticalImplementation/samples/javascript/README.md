# Praktični strežnik JavaScript

Ta lekcija je namenjena [specifikaciji MCP z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite Node.js `26.14.0`, `@modelcontextprotocol/server` in preskusnega odjemalca `2.4.0`,
ter Zod `4.6.7`. To je ena od možnosti v
[lekciji o praktični implementaciji](../../README.md), za katero je predvidenih 60–120
minut, brez časa za namestitev in prenose. Poznati morate osnove JavaScripta in orodij MCP.
Zagnali boste strežnik, preizkusili orodje in vir ter ugotovili, kateri
odgovori so simulirani.
SDK je knjižnica za izdelavo strežnika. Predloga vira določa
naslove s spremenljivim delom; preverjanje sheme preveri, ali imajo argumenti orodja
pričakovano obliko. Dogodek spremljanja je sporočilo, ki ga program odda
za beleženje dogajanja.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) prikazuje orodje za dopolnjevanje, predlogo
`search://{query}` vira, preverjanje sheme in lokalne dogodke spremljanja.
Identifikator modela je `demo-model`: odgovori, število žetonov in zakasnitve so
simulirani. Ne vzpostavi se povezava z nobenim ponudnikom umetne inteligence ali iskanja in to ni primer pretočnega
generiranja. Žetoni so deli besedila, ki jih uporablja model; število žetonov v tem primeru je
simulirano in ne predstavlja meritev uporabe modela.

## Namestitev in zagon

V tem imeniku:

```powershell
npm ci
npm start
```

Strežnik čaka na odjemalca prek standardnega vhodnega/toka (stdio). Ne vnašajte
ukazov lupine vanj. Dnevniki se zapisujejo v standardni izhod napak (stderr); standardni izhod
(stdout) je rezerviran za sporočila MCP.
Pritisnite Ctrl+C, da ustavite strežnik. Če ga želite preizkusiti brez Inspectorja, ga ustavite
in zaženite spodnji skupni nabor preskusov; ta zažene svoj strežnik.

Implementacija uporablja metode SDK-ja `registerTool` in `registerResource`
metodi. `serveStdio` začne komunikacijo z uporabo trenutnega protokola in
zavrne starejše začetke povezave. Zgolj seznam podprtih različic
ne določa, kako se pošiljajo sporočila.

## Zagon skupnih preskusov protokola

Nabor preskusov zažene ta strežnik in prevedeno različico TypeScript:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Odkrivanje odjemalcu omogoča, da spozna zmogljivosti strežnika. Štirje preskusi
preverjajo dejansko odkrivanje, orodje za dopolnjevanje, neveljaven
vhodni podatek za model, predloge virov in branje virov, doslednost seznama orodij, zahteve in
metapodatke predpomnilnika, nepodprte različice ter odsotnost starejših rokovanj. Metapodatki predpomnilnika
opisujejo, ali je rezultat mogoče shraniti in znova uporabiti.
Uporabljajo pravi uradni SDK in surova sporočila stdio, ne pa ponarejenega protokola.
Pričakujte štiri uspešne preskuse in nobene napake. Če `npm ci` ne uspe, preverite različico Node.js
in povezavo z registrom paketov. Če nabor preskusov ne najde
zgradbe TypeScript, ponovite korake namestitve in gradnje, preden zaženete `npm test`.

## Pregled strežnika

Najprej upoštevajte navodila za [nastavitev CLI-ja Inspector](../../README.md#inspector-cli-setup) .
V tem imeniku:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ukazi Inspectorja, izvedeni ad hoc, sicer privzeto uporabljajo starejšo generacijo protokola.
Ta vzorec nima oddaljenega poslušalnika ali implementacije OAuth. OAuth je
ogrodje za dodeljevanje dostopa do storitev; tukaj mejo zaupanja predstavlja
lokalni proces, ki zažene strežnik.

## Preverjanje in nadaljevanje

Poiščite `completion` registracijo v datoteki [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Kaj
vrne, ne da bi vzpostavil povezavo z modelom?

Strežnik preverja vhode orodja in ponuja predlogo vira; tako odgovori orodja za
dopolnjevanje kot iskanja so simulirani. Vrnite se k
[vaji v lekciji](../../README.md#exercise) ali poskusite
[razčlenjevanje na strani](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->