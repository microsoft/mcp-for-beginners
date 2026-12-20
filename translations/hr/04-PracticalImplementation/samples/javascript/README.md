# Praktični poslužitelj u JavaScriptu

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite Node.js `26.14.0`, `@modelcontextprotocol/server` i testni klijent `2.4.0`,
i Zod `4.6.7`. Ovo je jedna od mogućnosti u
[lekciji o praktičnoj implementaciji](../../README.md), procijenjenog trajanja 60–120
minuta, ne računajući postavljanje i preuzimanja. Poznajte osnove JavaScripta i alata MCP.
Pokrenut ćete poslužitelj, isprobati alat i resurs te utvrditi koji su
odgovori simulirani.
SDK je biblioteka koja se koristi za izradu poslužitelja. Predložak resursa definira
adrese s promjenjivim dijelom; provjera valjanosti sheme provjerava imaju li argumenti alata očekivani oblik.
Događaj nadzora poruka je koju program emitira
kako bi zabilježio što se dogodilo.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstrira alat za dovršavanje, predložak
`search://{query}` resurs, provjeru valjanosti sheme i lokalne događaje nadzora.
Identifikator modela je `demo-model`: odgovori, broj tokena i kašnjenja su
simulirani. Ne kontaktira se nijedan pružatelj usluga umjetne inteligencije ni pretraživanja, a ovo nije primjer generiranja
u obliku toka. Tokeni su dijelovi teksta koje model koristi; broj tokena u ovom primjeru
simuliran je, a ne predstavlja mjerenje upotrebe modela.

## Instalacija i pokretanje

Iz ovog direktorija:

```powershell
npm ci
npm start
```

Poslužitelj čeka klijenta preko standardnog ulaza/i izlaza ((stdio)). Nemojte unositi
naredbe ljuske u njega. Zapisnici se šalju na standardni izlaz za pogreške ((stderr)); standardni izlaz
((stdout)) rezerviran je za MCP poruke.
Pritisnite Ctrl+C da biste zaustavili poslužitelj. Da biste ga isprobali bez Inspectora, zaustavite ga
i pokrenite donji zajednički paket testova; paket pokreće vlastiti poslužitelj.

Implementacija se služi SDK-ovim `registerTool` i `registerResource`
metodama. `serveStdio` započinje komunikaciju trenutačnim protokolom i
odbacuje starija otvaranja veze. Sam popis podržanih verzija
ne određuje način slanja poruka.

## Pokrenite zajedničke testove protokola

Paket pokreće ovaj poslužitelj i izgrađenu varijantu u TypeScriptu:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Otkrivanje omogućuje klijentu da sazna što poslužitelj podržava. Četiri testa
provjeravaju stvarno otkrivanje, alat za dovršavanje, nevaljani unos
modela, predloške resursa i čitanja, dosljedan popis alata, zahtjev i
metapodatke predmemorije, nepodržane verzije te izostanak starijih rukovanja uspostavom veze. Metapodaci predmemorije
opisuju može li se rezultat pohraniti i ponovno upotrijebiti.
Koriste službeni SDK i sirove stdio poruke, a ne imitaciju protokola.
Očekujte četiri uspješna testa i nijednu pogrešku. Ako `npm ci` ne uspije, provjerite verziju Nodea i vezu s registrom paketa. Ako paket
ne može pronaći
izgrađenu verziju TypeScripta, ponovite njegove korake instalacije i izrade prije pokretanja `npm test`.

## Provjerite poslužitelj

Najprije slijedite upute za [postavljanje Inspector CLI-ja](../../README.md#inspector-cli-setup) .
Iz ovog direktorija:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ad hoc naredbe Inspectora inače prema zadanim postavkama koriste naslijeđenu verziju protokola.
Ovaj primjer nema udaljeni poslužitelj ni implementaciju OAutha. OAuth je
okvir za dodjelu pristupa uslugama; ovdje je granica povjerenja
lokalni proces koji pokreće poslužitelj.

## Provjerite i nastavite

Pronađite `completion` registraciju u [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Što ona
vraća bez kontaktiranja modela?

Poslužitelj provjerava valjanost unosa alata i pruža predložak resursa; i njegovi
odgovori za dovršavanje i pretraživanje simulirani su. Vratite se na
[vježbu iz lekcije](../../README.md#exercise) ili isprobajte
[straničenje.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->