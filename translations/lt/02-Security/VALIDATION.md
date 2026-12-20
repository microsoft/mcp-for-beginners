# 02 modulio perkėlimo įrodymai

Stebėta **2026 m. gruodžio 3 d. (UTC)**. Ši ataskaita apima anglų kalba parengtas
02 modulio pamokas ir `samples/cimd-dcr-auth`, o ne visą mokymo programą.
Perkėlimas grindžiamas atskiru priklausomybių atnaujinimu, pateiktu
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Šis pakeitimas nesujungiamas su tuo ištraukimo prašymu, jo nekeičia ir nepakeičia.

## Tikslas ir kilmė

- Protokolas: [MCP `2026-07-28`][spec], naujausia oficiali stabili versija
  stebėta patvirtinimo dieną.
- Vykdymo aplinka: Node.js **26.14.0**, npm **11.21.3**.
- Oficialus TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, sukurtas iš oficialaus leidimo šaltinio kodo, kurio commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Sukurto CLI `--version` grąžina `2.17.0`.

Pavyzdys parengtas pagal patikrintas SDK deklaracijas ir šiuos pirminius šaltinius:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([šiuolaikinė serverio kūrimo gamykla][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitivų registravimas ir aprėpties iššūkiai][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth orkestravimas ir leidėjo susiejimas][oauth]).

Tai nuorodos į šaltinio kodą, o ne teiginys, kad kurso pavyzdys nukopijuotas
iš pirminio šaltinio pavyzdžio. Kurso testai yra originalus integravimo kodas.

## Vietinės komandos rezultatai

Vykdykite iš `02-Security/samples/cimd-dcr-auth` naudodami pirmiau nurodytą vykdymo aplinką:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Patikra | Stebėtas rezultatas |
| --- | --- |
| Švarus diegimas pagal užrakto failą | Pavyko |
| Griežtasis TypeScript kompiliavimas | Pavyko |
| Vietiniai testai | 21 sėkmingas, įskaitant 12 originalių testų |
| Tikra Inspector CLI integracija | 1 sėkmingas: įrankių sąrašo gavimas, abiejų įrankių iškvietimas |
| Ankstesnis vietinis npm auditas | Išeities kodas 0; nerasta jokių problemų |
| Galutinis audito atnaujinimas | NEPATVIRTINTA: HTTP 429; tiesioginio registro TLS klaida |

`test:inspector` reikalingas `INSPECTOR_CLI` įdiegtam arba
iš šaltinio sukurtam 2.17.0 CLI įvesties failui nurodyti. Jis paleidžia tą failą su ta pačia Node
vykdomąja programa kaip ir testų vykdyklė. Jis neįdiegia Inspector visuotinai ir
nenaudoja asmens išsaugotų OAuth kredencialų.

Inspector npm artefaktas nebuvo patikrintas: audito rengimo metu sukonfigūruotas registras
nepateikė 2.17.0 artefakto. Sėkmingas
vykdymas čia patvirtina oficialaus **šaltinio kodo sukūrimą,**, bet neįrodo,
kad `npx` visuose registruose gaunama ši laida.

Galutinis patariamųjų pranešimų atnaujinimas iš sukonfigūruoto registro grąžino HTTP
`429 Too Many Requests`. Atskira užklausa į `registry.npmjs.org` nepavyko
dėl TLS rankos paspaudimo; TLS tikrinimas nebuvo išjungtas. Ankstesnis sėkmingas
auditas nerado jokių problemų, tačiau nė vienas iš šių nepavykusių atnaujinimų nėra švarus auditas.

## Ką tikrina testai

Išteklių serveris naudoja tą pačią programos gamyklą ir JWT tikrintuvą tiek
testuose, tiek įprasto paleidimo metu. Gamybinėje aplinkoje nėra autentifikavimo apėjimo.
Izoliuotas leidėjas egzistuoja tik po `test/` ir kiekvienam fikstūros objektui sugeneruoja naujus pasirašymo
raktus.

- Tikros HTTP `server/discover`, `tools/list`, ir abi `tools/call`
  operacijos; šiuolaikiniai užklausos metaduomenys ir dubliuotos antraštės.
- `resultType: "complete"`, privatus aptikimas/sąrašo talpyklos užuominos, nepalaikomos
  versijos `-32022`, senosios inicializacijos atmetimas ir `405` skirta
  sesijos tipo GET/DELETE operacijoms.
- JWT tikrinimas, trūkstama ir netinkamai suformuota autorizacija, galiojimo pabaiga, leidėjas,
  auditorija, kliento tapatybė, aprėptys, Host ir Origin veikimas.
- `403 insufficient_scope` su aptinkamu aprėpties iššūkiu prieš
  `greet` vykdymą; `registration-info` lieka prieinamas patikrintiems iškvietėjams.
- Oficialus SDK S256 autorizacijos kodo apsikeitimas su išteklių indikatoriais.
  Testų leidėjas susieja kodą su iššūkiu, klientu, peradresavimo URI
  ir ištekliumi, tada išduoda tikrą JWT, kurį priima išteklių serveris.
- RFC 9207 leidėjo patikros prieš apsikeitimą, tikslus leidėjo palyginimas ir
  registracijos susiejimas su leidėju, kai pasirenkamas kitas autorizavimo serveris.
- DCR užklausos/ir atsakymo suderinamumas, CIMD identifikatoriaus/dokumento struktūra ir
  paslaugos klaidų išsaugojimas kaip klaidų, o ne autentifikavimo
  sėkmės ar netinkamo naudotojo prieigos rakto atsarginio varianto.

Šiame pavyzdyje nedeklaruojami jokie ištekliai, raginimai, prenumeratos, programos būsenos rankenėlės ar MRTR
sąveikos. Jų saugumo reikalavimai
paaiškinti pamokose, bet nepateikiami kaip įgyvendinta testų aprėptis.

## Dokumentacija ir aprėpties ribos

Visose šešiose anglų kalba parengtose saugumo pamokose ir pavyzdžio README nurodoma tikslinė
versija ir dabartiniai autorizavimo/saugumo šaltiniai. Pateikti nuorodų
pataisymai yra įtraukti. Vertimai ir išversti vaizdai nepakeisti;
vertimo darbo eiga turi juos iš naujo sugeneruoti iš šių angliškų šaltinių.

Vertimo šaltiniai, palyginti su `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Įprastas ribotos apimties Markdown lint patikrinimas vis dar **nepraeina** dėl jau buvusio formatavimo:
659 radiniai, palyginti su 666 nepakeistoje saugumo bazinėje versijoje, per
tuos pačius septynis dokumentus. Atskirame palyginime, neįtraukiant eilučių ilgio,
rasta 272, palyginti su 278 radiniais. Perkeliant neteigta, kad lint patikrinimas
sėkmingas, ir neslopinamos viso saugyklos projekto lint taisyklės.

Ribotos apimties Markdown nuorodų auditas išsprendė visas 37 vietines failų nuorodas ir patikrino
naujus užklausos modelio inkarus. Iš 77 skirtingų išorinių URL adresų 75 atsakė
sėkmingai. ISO 27001 puslapis grąžino HTTP 403, o susietas Microsoft
Tech Community API Management straipsnis – HTTP 400; abu šie šaltiniai
**nepatvirtinti,**, bet nepatvirtinta, kad jie neveikia, ir tyliai nepriskirti prie sėkmingų.
Neapdorotos HTML nuorodos, URL adresai kodo blokuose ir nesusiję inkarai
į šią patikrą neįtraukti.

OAuth testai imituoja sutikimą ir peradresavimus naudodami ciklinio ryšio leidėją.
Tai nėra tikro tapatybės teikėjo/naršyklės testas. Viešas HTTPS CIMD
priegloba ir gavimas, tikras naudotojo sutikimas, teikėjo valdymo skydelio nustatymai,
atnaujinimo žetonų politika, debesijos diegimas ir gamybinės aplinkos SSRF/išėjimo srauto
kontrolė lieka **nepatvirtinta.**. Naudokite palaikomą autorizavimo teikėją
ir prieš diegdami vadovaukitės [dabartinėmis autorizavimo][auth] ir [saugumo gairėmis][security]
.

Priklausomybių auditas yra konkrečiu laiko momentu gautas paketų tvarkytuvės rezultatas, o ne
saugumo patvirtinimas, GitHub įspėjimų išsprendimas ar visų
įrankių veikimo auditas. Neapdoroti įspėjimų įrašai ir privatūs audito duomenys į šią
viešą ataskaitą neįtraukti.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->