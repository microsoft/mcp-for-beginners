# Nizkonivojski upravljalniki orodij

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik s tipiziranim registrom orodij in nizkonivojskimi upravljalniki zahtev.

## Kaj se boste naučili

Naštejte orodja in preverite njihove argumente, preden pokličete upravljalnik.

## Predpogoji

Uporabite Node.js 26.14.0 LTS in modularni SDK 2.4.0. Ta primer ohranja tipiziran
register orodij in namesti nizkonivojske upravljalnike za metode nizov za `tools/list`
in `tools/call` skozi `McpServer.server`. Zod preveri argumente, preden se izvedejo povratni klici; SDK doda sodobno ovojnico za zahteve in odgovore.
povratni klici se izvedejo; SDK doda sodobno ovojnico za zahteve in odgovore.
Najprej si oglejte [napredno lekcijo o strežniku](../../README.md) .

## Namestitev, gradnja in zagon

V tem imeniku zaženite:

```sh
npm ci
npm run build
npm start
```

Strežnik zapisuje diagnostična sporočila ob zagonu v stderr in čaka na JSON-RPC prek
stdin. Tišina na stdout ne pomeni napake. Ustavite ga z **Ctrl+C**.

## Testiranje

```sh
npm test
```

Test zgradi primer, preveri aritmetične povratne klice in sheme JSON
ter pokliče obe orodji prek uradnega odjemalca SDK, pripetega na `2026-07-28`.

Z Inspectorjem 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Seznam vsebuje `add` in `subtract`, za vsako pa so potrebni številski `a` in `b`.
Klic vrne besedilni rezultat, ki vsebuje odgovor povratnega klica `3`.
Rezultat orodja vključuje tudi posredovane argumente; pri preizkušanju primera uporabite neobčutljive
vrednosti.

Uporabite `--tool-name add2` za preizkus neznanega orodja ali `--tool-arg a=1 c=2`
za izpust obveznega `b`. Inspector lahko neznana imena zavrne pred posredovanjem;
neposreden klic doseže strežnikov `isError: true` rezultat. Neveljavni
argumenti vrnejo napako orodja z diagnostičnim sporočilom Zod, ne pa uspešnega
aritmetičnega rezultata.

Za [skupni nabor testov protokola](../../../tests/javascript/README.md) si oglejte
preverjanja surovega prometa in nadomestno možnost z Inspectorjem iz uradnega vira, kadar register
ne vsebuje pripete izdaje.

## Odpravljanje težav

Če ukaz ne najde zgrajene datoteke ali paketa, v tem imeniku zaženite `npm ci` in
`npm run build` pred ponovnim poskusom.

## Preverite svoje razumevanje

Kaj se zgodi, če klicatelj izpusti obvezni argument? Preverjevalnik sporoči
napako orodja, namesto da bi vrnil aritmetični rezultat.

## Povzetek

Register opisuje orodja in preveri njihove argumente pred posredovanjem.

## Kaj sledi

Vrnite se na [napredno lekcijo o strežniku](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->