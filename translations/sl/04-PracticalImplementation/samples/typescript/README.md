# Praktični strežnik TypeScript

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, in Zod
`4.6.7`. To je ena od možnosti v
[lekciji o praktični implementaciji](../../README.md), ki naj bi trajala 60–120
minut brez časa za namestitev in prenose. Poznajte osnove TypeScripta in orodij MCP.
Zgradili in zagnali boste strežnik, preizkusili njegovo tipizirano orodje in vir ter
ugotovili, kateri odzivi so simulirani.
SDK je knjižnica za izdelavo strežnika. Predloga vira določa
naslove s spremenljivim delom, preverjanje veljavnosti pa preverja tipe argumentov orodja.
Dogodki spremljanja so sporočila, ki jih program oddaja za beleženje dogajanja.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) prikazuje registracijo orodja z določenimi tipi, preverjanje veljavnosti,
dogodke spremljanja in `test://{query}` predlogo vira. Njegovi `demo-model`
rezultati dokončanja in iskanja so simulirani; poverilnice ponudnika niso
potrebne. Možnosti dokončanja ne predstavljajo dejanske implementacije pretočnega delovanja ali
generiranja modela.

## Namestitev, gradnja in zagon

V tem imeniku:

```powershell
npm ci
npm run build
npm start
```

Strežnik čaka na odjemalca prek standardnega vhoda/in izhoda (stdio). Uporablja
`serveStdio` za zagon trenutnega protokola in zavračanje starejših vzpostavitev povezave
Dnevniki se izpisujejo na standardni tok napak (stderr), ne na standardni izhod (stdout),
ki prenaša sporočila protokola.
Zaustavite ga s Ctrl+C. Če ga želite preizkusiti brez orodja Inspector, ga zaustavite in zaženite
spodaj navedene skupne teste; ti zaženejo svoj strežnik.

## Preizkusite obe implementaciji Node

Skupna zbirka testov je v datoteki
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Namestite tudi njegovo odjemalsko odvisnost:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Odkrivanje omogoča odjemalcu, da ugotovi, kaj strežnik podpira. Štirje preizkusi zaženejo
oba strežnika ter preverijo odkrivanje, delovanje orodja in vira, neveljavne modele
in nepodprte različice. Preverijo tudi
metapodatke rezultata in predpomnilnika: metapodatki predpomnilnika opisujejo, ali je rezultat mogoče
shraniti in znova uporabiti.
Pričakujte štiri uspešne teste in nobenih napak. Če manjka odvisnost, preverite
ali `npm ci` je bil uspešno izveden v obeh imenikih. Če manjka gradnja, znova zaženite
`npm run build` v tem imeniku.

## Preglejte prevedeni strežnik

Najprej upoštevajte navodila za [nastavitev orodja Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Primer nima poslušalnika HTTP ali implementacije OAuth. OAuth je
ogrodje za podeljevanje dostopa do storitev. Tega podprocesnega
transporta ne izpostavljajte kot oddaljene storitve brez preverjanja pristnosti.

## Preverite in nadaljujte

Poiščite tipizirano `completion` registracijo v datoteki [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Kaj vrne, ne da bi vzpostavil stik z modelom?

Strežnik uporablja registracijo orodja z določenimi tipi in preverja veljavnost vhodnih podatkov. Njegovi rezultati dokončanja
in vira so simulirani; ponudnik ni kontaktiran. Vrnite se k
[vaji iz lekcije](../../README.md#exercise) ali preizkusite
[paginacijo](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->