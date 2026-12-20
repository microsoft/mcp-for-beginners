# Sužinokite apie pasirašytas JWT pretenzijas naudojant TypeScript

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šiame vietiniame pratime pasirašomas ir tikrinamas JSON žiniatinklio prieigos raktas ((JWT)) naudojant fiksuotą
mokymams skirtą slaptąjį raktą. Čia nepaleidžiamas MCP serveris ir neįgyvendinama OAuth. Nenaudokite
šio slaptojo rakto ar sugeneruotų prieigos raktų tikram autentifikavimui.

## Ko išmoksite

Pasirašyti JWT ir peržiūrėti patikrinus grąžinamas pretenzijas.

## Būtinosios sąlygos

Naudokite Node.js 26.14.0 LTS ir pirmiausia peržiūrėkite
[autentifikavimo pamoką](../../../README.md) pirmiausia. Iš šio katalogo
įdiekite užrakintas priklausomybes:

```sh
npm ci
```

## Vykdykite kodą

```sh
npm run build
```

```sh
npm start
```

Išvestyje pateikiamas sugeneruotas prieigos raktas ir iškoduotos pretenzijos. Išdavimo ir galiojimo pabaigos
laikas skiriasi. Jei patikrinimas nepavyksta, peržiūrėkite programos pateiktą klaidą; nepateikite
tikrų prisijungimo duomenų ar prieigos raktų prašydami pagalbos.

## Sąvokos

JWT pateikiamos pretenzijos, pavyzdžiui, subjektas ir galiojimo pabaiga. Jo parašas padeda aptikti
šių pretenzijų pakeitimus; prieigos rakto pasirašymas neįgyvendina OAuth prisijungimo.

## Pasitikrinkite, ar supratote

Ar šios praktinės užduoties fiksuotą slaptąjį raktą reikėtų naudoti tikram autentifikavimui? Ne. Tai
tik mokymams skirta reikšmė.

## Santrauka

Pavyzdyje mokymams skirtas prieigos raktas pasirašomas ir patikrinamas naudojant bendrą slaptąjį raktą.

## Kas toliau

Peržiūrėkite [vietinės JWT autorizacijos sprendimą](../../../solution/typescript/README.md),
kuriame naudojamas sugeneruotas slaptasis raktas ir tikrinama autorizacijos apimtis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->