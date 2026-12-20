# Vietinis JWT autorizavimas

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį serverį, kuris tikrina pasirašytą mokomąjį prieigos raktą ir jo apimtį.

## Ko išmoksite

Sukurkite prieigos raktą, iškvieskite apsaugotą įrankį ir išbandykite atmestą apimtį.

## Būtinosios sąlygos

Naudokite Node.js 26.14.0 LTS. Šis vietinis HS256 pratimas moko tikrinti prieigos raktus ir
jų apimtį, o ne naudoti OAuth gamybinėje aplinkoje. Neviešinkite šio pratimo ir pakartotinai nenaudokite jo
mokomųjų prieigos raktų.
Pirmiausia peržiūrėkite [autentifikavimo pamoką](../../README.md) .

## Paruošimas ir paleidimas

Šiame kataloge įdiekite priklausomybes ir sukurkite sąranką:

```sh
npm ci
npm run build
```

Sugeneruokite pasirašymo paslaptį naudodami PowerShell, tada sukurkite trumpai galiojantį prieigos raktą:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generatorius išsaugo prieigos raktą į ignoruojamą `.env.token` failą, jo
nespausdindamas ir nekeisdamas `.env`. Sukūrus kitą prieigos raktą, pakeičiamas `.env.token`.
Nesidalykite prieigos raktu ir neįtraukite failo į versijų valdymą. Apribokite prieigą prie failo naudodami
operacinės sistemos leidimus. Prieigos raktas nustoja galioti po vienos valandos.
POSIX sistemose generatorius prieš rašydamas nustato leidimus, suteikiančius prieigą tik savininkui,
taip pat ir pakeisdamas esamą failą. Sistemoje Windows patys sukonfigūruokite failo ACL;
POSIX režimo bitai neapsaugo Windows ACL.
Antrame terminale šiame kataloge paleiskite `npm run client`. Klientas nuskaito
šį prieigos raktą ir prisega `2026-07-28`;
serveris tikrina HS256, galiojimo pabaigą, išdavėją, auditoriją, naudotoją ir `User.Read` apimtį
su kiekviena užklausa. Iš naujo paleisdami serverį nustatykite tą pačią `JWT_SECRET` reikšmę.

Serveris susieja adresą su `127.0.0.1:8000/mcp`ir atmeta nepatikimas Host/Origin reikšmes,
taip pat nepalaiko sesijų transportų. `process-files` jam aiškiai perduodamas failų
sąrašas, o ne išsaugoma paslėpta kiekvienos sesijos būsena. Klientas
praneša `Files processed: 3`: pavyzdyje skaičiuojami pateikti pavadinimai; šie failai nėra
skaitomi. Pakeiskite `src/server.ts`būtiną apimtį iš `User.Read`
į `User.Write`ir sukurkite sąranką bei paleiskite serverį iš naujo, kad pamatytumėte `403`. Baigę atkurkite pradinę
apimtį ir iš naujo sukurkite sąranką.

## Sąvokos

JSON žiniatinklio prieigos rakte (JWT) yra tokių teiginių kaip išdavėjas ir auditorija.
HS256 pasirašo prieigos raktą naudodamas bendrinamą paslaptį; apimtis nurodo leidimą.
Šis vietinis pratimas nėra OAuth autorizavimo serveris.

## Trikčių šalinimas

Jei klientas arba prieigos rakto tikrinimo scenarijus pateikia pranešimą `Run npm run generate first`,
paleiskite `npm run generate` šiame kataloge, kad sukurtumėte `.env.token`, tada bandykite dar kartą.

Jei klientas gauna pranešimą `401`, sugeneruokite naują prieigos raktą naudodami tą pačią `JWT_SECRET`
reikšmę kaip ir veikiantis serveris. Jei ryšys
atmetamas, patikrinkite, ar serveris veikia.

## Paleiskite regresinius testus

Šiame kataloge paleiskite `npm test` prieigos raktų generavimo ir prieigos raktų failo regresiniams
atvejams patikrinti. Šie testai taip pat vykdomi bendrame JavaScript tikrinimo rinkinyje.
POSIX leidimų testas sistemoje Windows praleidžiamas ir netikrina Windows ACL.

## Pasitikrinkite, ar supratote

Ar vien galiojantis parašas suteikia prieigą? Ne. Šis serveris taip pat tikrina
prieigos rakto teiginius ir reikalaujamą apimtį.

## Santrauka

Serveris tikrina prieigos rakto parašą, teiginius ir reikalaujamą apimtį.

## Kas toliau

Tęskite mokydamiesi apie [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->