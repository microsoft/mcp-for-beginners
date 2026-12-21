# Daugkartinių apėjimų įvestis naudojant TypeScript

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite, kaip naudoti tipizuotus elicitation pagalbinius metodus, pasirašytą būseną, aiškią naudotojo įvestį ir pakartotinį bandymą
su nauju ID. Perskaitykite [tapatybės ir pakartotinio atkūrimo ribas](../../README.md#protect-continuation-state).

## Būtinosios sąlygos ir sąranka

Standartinės bibliotekos testų vykdyklei naudokite Node.js 26.14.0 ir Python 3.13.17.
Šiame kataloge:

```powershell
npm ci
npm run build
```

Modulinio kliento/serverio/branduolio paketų versija nustatyta į 2.4.0, Node adapterio – į
2.1.2, Zod – į 4.6.7, o TypeScript – į 6.0.3. Minimaliai palaikoma modulinio SDK versija
yra 2.0.0; šiame pavyzdyje naudojama naujesnė saugyklos versija.

Laukas `cross-spawn` nustato ankstesnės versijos 7.1.1 leidimo patvirtinimo komitą
`f408280b07671b1c24d22c7282259016da80403a`, laikantis saugyklos konvencijos
dėl pataisytos „Windows“ procesų paleidimo priklausomybės. npm patikrina
užrakto failo archyvo vientisumą; TLS apėjimo nereikia.

## Paleidimas

```powershell
npm run client
```

Turėtų būti rodoma `input_required: original request has ended`. Įveskite `brief` kai
būsite paraginti. Rezultato `complete:` turinio masyve yra `brief note about MCP`.
Pakartokite su `decline` arba `cancel`; turėtų būti pateiktas klaidos rezultatas be pastabos.

Naudodami HTTP, palikite šį serverį veikiantį:

```powershell
npm start -- --http
```

Kitame terminale:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Sąveika tokia pati. Sustabdykite serverį paspausdami Ctrl+C.

## Patikrinimas

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Turėtų būti sėkmingai atlikti penki testai ir `preview_note` įrankį. Testai paleidžia ir sustabdo
savo serverius. Inspector patikrina aptikimą; SDK kliento testai aprėpia
visą sąveiką. Žr. [API šaltinius ir įrodymus](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->