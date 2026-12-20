# JavaScript ir TypeScript protokolo patikros

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ko išmoksite

Naudokite šią pasirenkamą tarpinio lygio nuorodą kartu su
[Testavimu ir derinimu](../../08-testing/README.md).
Tai įskaičiuota į tos pamokos 45–90 minučių trukmės įvertį, neįskaitant parengimo.
Paleisite pavyzdžių testus ir patikrinsite, ar serveriai tinkamai atsako
tikram MCP klientui.

## Būtinosios sąlygos

Užbaikite [pirmojo TypeScript serverio](../../01-first-server/solution/typescript/README.md).
Jei norite atnaujinti žinias apie įrankius, išteklius ir raginimus, žr.
[Pagrindinės sąvokos](../../../01-CoreConcepts/README.md).
Naudokite Node.js 26.14.0 LTS ir npm. Toliau pateiktos komandos skirtos Bash ((„Git Bash“ sistemoje
Windows) ), jas vykdykite iš saugyklos šakninio katalogo. Prieš pradėdami darbą su autentifikavimo pavyzdžiais, perskaitykite [02 modulį](../../../02-Security/README.md)
. Testams nereikia tikrų kredencialų.

## Kaip veikia patikros

Kiekvienas pavyzdys turi savo priklausomybes. Bendroji vykdyklė importuoja SDK 2.4.0
iš pirmojo serverio pavyzdžio, užuot įdiegusi dar vieną kopiją. Node
adapterio versija yra 2.1.2; pavyzdžiuose, kuriuose naudojamas MCP Apps plėtinys, nurodyta 2.0.4 versija.

## 1 veiksmas: įdiekite ir sukurkite

Prieš kurdami, įdiekite tiksliai tuos paketus, kurie nurodyti kiekviename užrakinimo faile. Aukštesnio lygio
[MCP Apps](../../15-mcp-apps/README.md) paleidimo priemonė taip pat kuriama, `my-app` todėl abiem
pirmiausia reikia įdiegti paketus. Paleiskite šį bloką Bash aplinkoje:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 2 veiksmas: išbandykite atskirus pavyzdžius

Paleiskite pačių pavyzdžių testus iš saugyklos šakninio katalogo:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 3 veiksmas: išbandykite serverius kartu

Paleiskite bendrąjį protokolo testų rinkinį vieną kartą iš saugyklos šakninio katalogo:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Galutinėje Node testų suvestinėje neturėtų būti nesėkmių. Jei vykdyklė praneša
apie trūkstamą SDK paketą arba `build/index.js`, patikrinkite, kurio pavyzdžio pavadinimas nurodytas klaidos pranešime.
Prieš iš naujo paleisdami 3 veiksmo testus, užbaikite abu 1 veiksmo ciklus.

Vykdyklė paleidžia devynis serverius, kurie naudoja standartinę įvestį ir išvestį ((stdio),),
tris HTTP paskirties vietas ir MCP Apps testavimo pagrindinę programą. Jų klientai naudoja
`2026-07-28` protokolo versiją ir negrįžta prie senesnės versijos. Jie aptinka
funkcijas, pateikia įrankių sąrašą ir iškviečia įrankius, taip pat nuskaito išteklius, šablonus ir raginimus,
jei jie pasiekiami. Atliekant kitas patikras, pranešimai nagrinėjami tiesiogiai: pavyzdžiui,
pateikus nepalaikomą versiją grąžinamas `-32022` o neradus ištekliaus grąžinamas `-32602`.

Tas pats testų rinkinys transpiliuoja ir vykdo tikrą atskirą
`02-client/client_example_typescript.ts`, taip pat paleidžia sukompiliuotą pagrindinį
klientą.

Atliekant HTTP patikras tikrinamos maršrutizavimo antraštės, vietinės Host ir Origin patikros,
autentifikavimo nesėkmės ir prieigos rakto patikros, aprašytos dalyje
[Paprastas autentifikavimas](../../11-simple-auth/README.md):
apimtis, naudotojas, išdavėjas, auditorija ir galiojimo pabaiga. Taip pat tikrinama, ar nėra
protokolo seanso antraščių, ir patvirtinama, kad nėra atskiro
GET srauto.
JWT pratime naudojami aiškiai nurodyti failų vardai, o ne ryšio būsena.
Atskira JWT laboratorinė užduotis skirta pasirašyti prieigos raktus, o ne kurti MCP serverį.

Modelio kliento testai imituoja teikėją, o tikrasis MCP
serveris veikia. Nereikia debesijos kredencialų, diegimo ar mokamų paslaugų.
Naršyklės atvaizdavimui, tiesioginiams teikėjo iškvietimams, išorinėms redaktoriaus integracijoms ir
konteinerių// debesijos diegimui reikia atskiro patikrinimo.

## Inspector

Naudokite Inspector 2.18.0 su `--protocol-era modern`. Jei registras grąžina 404
šiai versijai, sukompiliuokite
[oficialų leidimą](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
užuot pakeitę jį senesniu paketu. SDK testai nėra Inspector paleidimai.

Inspector supaprastina rodomą išvestį. Bendrieji testai taip pat tikrina
pradiniuose protokolo pranešimuose esančius laukus.

## Pasitikrinkite, ar supratote

Ar sėkmingai praėjęs modelio kliento testas reiškia, kad jūsų tiesioginis teikėjas sukonfigūruotas?
Ne. Modelio atsakymas imituojamas; klientas vis tiek kreipiasi į tikrą vietinį
MCP serverį.

## Santrauka ir tolesni veiksmai

Tiksliniai testai tikrina atskirus pavyzdžius. Bendrasis testų rinkinys tikrina
pranešimus, kuriais apsikeičia klientai ir serveriai. Grįžkite į
[Testavimą ir derinimą](../../08-testing/README.md) , kad suplanuotumėte savo testą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->