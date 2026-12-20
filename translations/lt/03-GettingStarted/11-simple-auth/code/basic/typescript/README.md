# Vietinis nešiklio autentifikavimas

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį serverį, apsaugotą nešiklio žetonu.

## Ko išmoksite

Siųskite mokomąjį žetoną su užklausa ir stebėkite, kaip atmetamas netinkamas žetonas.

## Būtinosios sąlygos

Naudokite Node.js 26.14.0 LTS. Tai vietinis mokomasis kredencialas, o ne OAuth
autorizavimo serveris ar gamybinė autentifikavimo schema. Nuotolinėms diegimo aplinkoms
būtinas HTTPS ir specifikacijoje aprašytas autorizavimo srautas.
Peržiūrėkite [autentifikavimo pamoką](../../../README.md) pirmiausia.

## Paruošimas ir paleidimas

Šiame kataloge įdiekite priklausomybes ir sukurkite pavyzdį:

```sh
npm ci
npm run build
```

PowerShell aplinkoje sugeneruokite atsitiktinį mokomąjį žetoną ir paleiskite serverį:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Nukopijuokite rodomą žetoną privačiai; neįtraukite jo į versijų valdymą ir nesidalykite terminalo išvestimi.
Antrame PowerShell terminale šiame kataloge nustatykite
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` ir paleiskite
`npm run client`.
Prisegta kliento versija aptinka serverį ir iškviečia `get-current-time`.
Išvestyje pateikiamas tas įrankis ir dabartinis UTC laikas; laikas kinta.
Serveris klausosi tik adresu `127.0.0.1:8000`, tikrina Host ir Origin bei patikrina
nešiklio kredencialą kiekvienoje užklausoje. Jis nesukuria MCP seanso.

Pakeiskite kliento aplinkos kintamojo reikšmę, kad patikrintumėte `401 Unauthorized`. Trūkstami
kredencialai ir kredencialai be `Bearer` priešdėlio taip pat atmetami.

## Sąvokos

Nešiklio kredencialas suteikia prieigą kiekvienam, kas jį pateikia. Laikykite jį paslaptyje.
Šiame pavyzdyje lyginamas vietinis žetonas; jame neišduodami ir netikrinami OAuth žetonai.

## Trikčių šalinimas

Jei klientui nepavyksta prisijungti, patikrinkite, ar serveris vis dar veikia, ar abu
terminalai naudoja tą patį žetoną ir ar 8000 prievado nenaudoja kitas procesas.

## Pasitikrinkite, ką išmokote

Ar mokomasis žetonas yra gamybinis OAuth įgyvendinimas? Ne. Šiame pavyzdyje
naudojamas vietinis nešiklio kredencialas ir neįgyvendinamas autorizavimo serveris.

## Santrauka

Klientas su kiekviena užklausa siunčia serveriui vietinį mokomąjį žetoną.

## Kas toliau

Tęskite mokydamiesi apie [autentifikavimo sprendimą](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->