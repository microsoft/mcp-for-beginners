# JavaScripti ja TypeScripti protokollikontrollid

See õppetund käsitleb [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mida õpid

Kasuta seda valikulist kesktaseme juhendmaterjali koos
[Testimine ja silumine](../../08-testing/README.md).
See kuulub selle õppetunni 45–90-minutilise ajakulu sisse, seadistamist arvestamata.
Käivitad näidistestid ja kontrollid seejärel, kas serverid vastavad õigesti
päris MCP-kliendile.

## Eeldused

Läbi [TypeScripti esimene server](../../01-first-server/solution/typescript/README.md).
Tööriistade, ressursside ja viipade kordamiseks vaata
[Põhimõisted](../../../01-CoreConcepts/README.md).
Kasuta Node.js 26.14.0 LTS-i ja npm-i. Alltoodud käsud kasutavad Bashi (Git Bashi
Windowsis) hoidla juurkaustast. Loe [Moodul 02](../../../02-Security/README.md)
enne autentimisnäidistega töötamist. Testid ei vaja päris mandaate.

## Kuidas kontrollid toimivad

Igal näidisel on oma sõltuvused. Ühine käivitaja impordib SDK 2.4.0
esimese serveri näidisest, selle asemel et paigaldada teine koopia. Node'i
adapter on 2.1.2; MCP Appsi laiendust kasutavad näidised fikseerivad versiooni 2.0.4.

## Samm 1: paigalda ja koosta

Paigalda iga lockfile'is määratud täpsed paketid enne koostamist. Ülemkausta
[MCP Apps](../../15-mcp-apps/README.md) käivitaja koostab `my-app` samuti, seega mõlemad
vajavad kõigepealt oma pakette. Käivita see plokk Bashis:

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

## Samm 2: testi üksikuid näidiseid

Käivita näidiste enda testid hoidla juurkaustast:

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

## Samm 3: testi servereid koos

Käivita ühine protokollikomplekt üks kord hoidla juurkaustast:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Otsi Node'i lõplikust testikokkuvõttest nulli ebaõnnestumist. Kui käivitaja teatab
puuduva SDK-paketi või `build/index.js`kontrolli, millise näidise nime
veateade nimetab. Enne 3. sammu uuesti käivitamist vii mõlemad 1. sammu tsüklid lõpuni.

Käivitaja käivitab üheksa standardset sisendit ja väljundit kasutavat serverit (stdio),
kolm HTTP-sihtmärki ja MCP Appsi testhosti. Selle kliendid kasutavad
`2026-07-28` versiooni, proovimata vanemale versioonile tagasi langeda. Need avastavad
funktsioone, loetlevad ja kutsuvad tööriistu ning loevad ressursse, malle ja viipasid
seal, kus need saadaval on. Muud kontrollid uurivad sõnumeid otse: näiteks
toetamata versioon tagastab `-32022` ja puuduv ressurss tagastab `-32602`.

Sama komplekt transpileerib ja käivitab tegeliku eraldiseisva
`02-client/client_example_typescript.ts`ning käivitab ka koostatud lihtsa
kliendi.

HTTP-kontrollid hõlmavad marsruutimise päiseid, kohalikke Host- ja Origin-kontrolle,
autentimise tõrkeid ning märgikontrolle, mida kirjeldatakse jaotises
[Lihtne autentimine](../../11-simple-auth/README.md):
ulatust, kasutajat, väljastajat, sihtrühma ja aegumist. Samuti kontrollitakse
protokolli seansipäiste puudumist ja veendutakse, et eraldiseisvat
GET-voogu pole.
JWT-harjutus kasutab selgesõnaliselt etteantud failinimesid, mitte ühenduse olekut.
Eraldiseisev JWT-labor on märgi allkirjastamise harjutus, mitte MCP-server.

Mudelikliendi testid simuleerivad teenusepakkujat, käivitades samal ajal päris MCP-
serverit. Pilvemandaate, juurutamist ega tasulisi teenuseid pole vaja.
Brauseris renderdamine, reaalajas teenusepakkuja päringud, välised redaktorite integratsioonid ja
konteineri/pilve juurutamine vajavad eraldi kontrollimist.

## Inspector

Kasuta Inspector 2.18.0 koos `--protocol-era modern`. Kui registri vastuseks on selle versiooni puhul 404,
koosta
[ametlik väljalase](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
selle asemel, et asendada see vanema paketiga. SDK testid ei ole Inspectoriga tehtavad käivitused.

Inspector lihtsustab kuvatavat väljundit. Ühised testid kontrollivad ka
algsete protokollisõnumite välju.

## Kontrolli oma arusaamist

Kas edukalt läbitud mudelikliendi test tähendab, et su reaalajas teenusepakkuja on seadistatud?
Ei. Mudeli vastust simuleeritakse; klient kutsub endiselt päris kohalikku
MCP-serverit.

## Kokkuvõte ja järgmine samm

Suunatud testid kontrollivad üksikuid näidiseid. Ühine komplekt kontrollib
sõnumeid, mida kliendid ja serverid vahetavad. Naase jaotisse
[Testimine ja silumine](../../08-testing/README.md) oma testi kavandamiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->