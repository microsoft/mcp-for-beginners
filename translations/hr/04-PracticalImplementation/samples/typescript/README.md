# Praktični poslužitelj u TypeScriptu

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, i Zod
`4.6.7`. Ovo je jedna mogućnost u
[praktičnoj lekciji implementacije](../../README.md), procijenjenoj na 60–120
minuta, ne uključujući postavljanje i preuzimanja. Poznajte osnove TypeScripta i alata MCP-a.
Izradit ćete i pokrenuti poslužitelj, isprobati njegov tipizirani alat i resurs te
utvrditi koji su odgovori simulirani.
SDK je biblioteka koja se koristi za izradu poslužitelja. Predložak resursa definira
adrese s promjenjivim dijelom, a validacija provjerava vrste argumenata alata.
Događaji nadzora poruke su koje program emitira kako bi zabilježio što se dogodilo.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) prikazuje tipiziranu registraciju alata, validaciju,
događaje nadzora i `test://{query}` predložak resursa. Njegovi `demo-model`
rezultati dovršavanja i pretraživanja simulirani su; vjerodajnice davatelja usluge nisu
potrebne. Opcije dovršavanja ne predstavljaju stvarnu implementaciju strujanja ili generiranja
modela.

## Instalirajte, izgradite i pokrenite

Iz ovog direktorija:

```powershell
npm ci
npm run build
npm start
```

Poslužitelj čeka klijenta putem standardnog ulaza/izlaza (stdio). Koristi
`serveStdio` za pokretanje trenutačnog protokola i odbacivanje starijih veza
otvaranja. Zapisnici se šalju na standardni izlaz za pogreške (stderr), a ne na standardni izlaz (stdout),
koji prenosi poruke protokola.
Pritisnite Ctrl+C da biste ga zaustavili. Da biste ga isprobali bez Inspectora, zaustavite ga i pokrenite
zajedničke testove u nastavku; oni pokreću vlastiti poslužitelj.

## Testirajte obje implementacije Node.js

Zajednički paket testova nalazi se u
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instalirajte i njegovu klijentsku ovisnost:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Otkrivanje omogućuje klijentu da sazna što poslužitelj podržava. Četiri provjere pokreću
oba poslužitelja i obuhvaćaju otkrivanje, operacije alata i resursa, nevažeće modele
i nepodržane verzije. Također provjeravaju
metapodatke rezultata i predmemorije: metapodaci predmemorije opisuju može li se rezultat
pohraniti i ponovno upotrijebiti.
Očekujte četiri uspješna testa i nijedan neuspjeh. Ako nedostaje ovisnost, provjerite
da je `npm ci` uspješno u oba direktorija. Ako nedostaje izgradnja, ponovno pokrenite
`npm run build` u ovom direktoriju.

## Pregledajte kompilirani poslužitelj

Najprije slijedite upute za [postavljanje sučelja Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Primjer nema HTTP slušatelj ni implementaciju OAuth-a. OAuth je
okvir za dodjelu pristupa uslugama. Nemojte izložiti ovaj transport podprocesa kao udaljenu uslugu bez autentifikacije.
Nemojte izložiti ovaj transport podprocesa kao udaljenu uslugu bez autentifikacije.

## Provjerite i nastavite

Pronađite tipiziranu `completion` registraciju u [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Što vraća bez kontaktiranja modela?

Poslužitelj koristi tipiziranu registraciju alata i provjerava ulaze. Njegovi rezultati dovršavanja
i resursi simulirani su; nijedan davatelj usluge nije kontaktiran. Vratite se na
[vježbu lekcije](../../README.md#exercise) ili isprobajte
[straničenje](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->