# Praktinis įgyvendinimas

[![MCP programų kūrimas, testavimas ir diegimas](../../../translated_images/lt/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Kai vaizdo įraše naudojama senesnė SDK sintaksė, remkitės toliau pateiktu versijuotu šaltiniu.

Šiame skyriuje MCP sąvokos paverčiamos veikiančiais įrankiais, ištekliais, raginimais ir
klientais. Pradėkite nuo vietinio pavyzdžio, patikrinkite jo veikimą pagal protokolą, tada
apsvarstykite papildomas nuotolinio diegimo kontrolės priemones.

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Numatoma praktikos trukmė:** 60–120 minučių,
neįskaitant parengimo, atsisiuntimų ir debesijos išteklių parūpinimo.

## Prieš pradedant

Pirmiausia užbaikite [testavimo](../03-GettingStarted/08-testing/README.md) ir
[diegimo](../03-GettingStarted/09-deployment/README.md) pamokas.
Turėtumėte mokėti paleisti vietinį serverį, naudodami klientą iškviesti įrankį ir
paaiškinti, kodėl nuotolinei prieigai būtinas autentifikavimas ir autorizavimas. Pasirinkite
vieną kalbą, kurią mokate skaityti; nereikia įdiegti visų vykdymo aplinkų.

SDK **programinės įrangos kūrimo rinkinys** (programinės įrangos kūrimo rinkinys) yra bibliotekų rinkinys, skirtas programinei įrangai kurti.
Programinė įranga. **stdio** (standartinė įvestis/išvestis) leidžia klientui keistis pranešimais
su jo paleistu procesu. Talpykla **talpykla** išsaugo rezultatą, kad jį būtų galima panaudoti dar kartą;
talpyklos metaduomenys nurodo klientui, ar ir kiek laiko jis gali naudoti rezultatą pakartotinai. Tarpinis
**šliuzas** yra tarp kliento ir serverio, gali tikrinti arba nukreipti tinklo
užklausas.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Įgyvendinti MCP funkcijas naudodami oficialų SDK.
- Derinti ir testuoti tikrą kliento bei serverio sąveiką.
- Kurti pakartotinai naudojamus įrankius, išteklius ir raginimus.
- Kurti darbo eigą, kurioje derinami keli įrankiai.
- Paaiškinti puslapių skaidymą, klaidų tvarkymą ir nuotolinio diegimo ribas.

## Praktika: pasirinkite vieną pavyzdį

1. Pasirinkite vieną eilutę ir vadovaukitės joje pateiktomis parengimo bei testavimo instrukcijomis. Python yra
   gera pradžia, jei norite kartu pamatyti serverį ir klientą.
2. Raskite vieną užregistruotą įrankį ir sekite, kaip jo įvestys perduodamos per kliento iškvietimą
   ir rezultatą. Tada raskite išteklių arba raginimą, jei pavyzdyje toks yra.
3. Pavyzdžio testuose patikrinkite, kaip apdorojama netinkama įvestis. Nustatykite, ar
   tai validavimo klaida, įrankio klaida, ar ryšio problema.
4. Tada grįžkite čia ir atlikite toliau pateiktą užduotį bei žinių patikrinimą.

Pavyzdžių README failuose pateiktos PowerShell komandos; vykdykite jas nurodytuose
kataloguose. Parengimas ir priklausomybės skiriasi pagal kalbą.

| Pavyzdys | SDK paskirtis | Vykdymo aplinkos paskirtis | Dėmesio sritis |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP serveris ir vietinis Aspire orkestravimas |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring integracija ir teikėjų ribos |
| [JavaScript](samples/javascript/README.md) | Modulinis serveris/klientas `2.4.0` | Node.js `26.14.0` | Užbaigimo įrankis, ištekliaus šablonas, įvykiai |
| [TypeScript](samples/typescript/README.md) | Modulinis serveris/klientas `2.4.0` | Node.js `26.14.0` | Tipizuotas atitikmuo ir bendri protokolo testai |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Įrankiai, ištekliai, raginimai, visas klientas |
| [Puslapių skaidymas](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Riboto dydžio katalogo puslapiai ir patikrinti žymekliai |
| [Spartinimas talpykloje](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` ir `cacheScope` užuominos, talpyklos režimai, bendros saugyklos |

Tai yra tikrinimo tikslai, o ne garantija, kad kiekvienas išorinis pagrindinis kompiuteris ar
paslauga palaiko šią versiją. SDK leidimų ir protokolo versijų numeriai
skiriasi. Vadovaukitės kiekvieno pavyzdžio parengimo instrukcijomis ir įrodymais.

Node ir Python užbaigimo įrankiai naudoja `demo-model` ir imituojamus atsakymus.
Jie neskambina teikėjui ir neįrodo tikro modelio kokybės, delsos ar žetonų
sąnaudų. Kai taikoma, testuose įterpiamos teikėjo ribos; tiesioginiai debesijos iškvietimai
tikrinami atskirai.

Oficialūs šaltiniai:

- [SDK apžvalga](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Dabartinė specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/)

## Įgyvendinkite serverio pagrindines funkcijas

**Ištekliai** per URI pateikia kontekstą. Išvardykite išteklius arba išteklių šablonus,
tada perskaitykite konkretų URI. Python pavyzdyje pateikiama `models://` ir
`greeting://{name}` šablonas. Prieigai prie išteklių vis tiek reikia autorizavimo, kai
duomenys nėra vieši.

**Raginimai** pateikia pakartotinai naudojamus pranešimus, kuriuos programa gali pateikti
modeliui. Python `review_code` raginimas įterpia pateiktą kodą į peržiūros
užklausą; jis kodo nevykdo ir pačios peržiūros neatlieka.

**Įrankiai** pateikia iškviečiamas operacijas su įvesties schemomis. Modelis gali pasiūlyti
iškvietimą, tačiau vykdymą, naudotojo patvirtinimą ir prieigą kontroliuoja pagrindinė programa. Patikrinkite
argumentus, autorizuokite prašomą operaciją ir klaidos atveju pateikite aiškų pranešimą.
Vien schemos validavimas veiksmo neautorizuoja.

Skaitykite susietą šaltinio kodą, o ne kopijuokite senesnius `.tool(...)`, inicijavimo,
ar serverio iškvietimo klientui fragmentus. Node pavyzdžiuose naudojama modulinė SDK
registracija ir šiuolaikinis `serveStdio` įvesties taškas. Python klientas fiksuoja
versiją ir aiškiai siunčia aptikimo užklausą, taip išvengdamas SDK sintetinės
fiksuoto aptikimo talpyklos.

## Testuokite protokolo veikimą

Šiuolaikiniame protokole nenaudojami `initialize`,
`notifications/initialized`, arba `Mcp-Session-Id`. Kiekvienoje užklausoje pateikiami jos
versija ir kliento metaduomenys. Serveriai įgyvendina `server/discover`, grąžina
serverio metaduomenis ir atmeta nepalaikomas versijas.

Testai paleidžia tikrus klientus ir serverius. Kai kurie jų keičiasi pranešimais tarp
procesų per stdio; kiti siunčia HTTP užklausas į vietinio kompiuterio adresą, kuris
pasiekiamas tik jūsų kompiuteryje. Kai kuriuose testuose taip pat tikrinami pirminiai pranešimai,
įskaitant rezultatų tipą ir talpyklos metaduomenis, o ne vien Inspector
suformatuotą vaizdą.

Node bendrame testų rinkinyje įdiegiami abu kalbos variantai, sukuriamas TypeScript
ir paleidžiama JavaScript versija. Python testų rinkinys taip pat paleidžia puslapių skaidymo
ir spartinimo talpykloje programas. Tikslias komandas rasite jų README failuose.

stdio serverių žurnalus rašykite ne į stdout. Prieš kartodami veiksmą išsiaiškinkite klaidos priežastį;
pakartotinai įvykdžius įrašymo operaciją be programos operacijos rakto ir suderinimo, gali
pasikartoti jos šalutinis poveikis. Operacijos raktas yra identifikatorius, kurį programa
naudoja atpažinti tos pačios įrašymo operacijos pakartotinius bandymus; kad ši apsauga veiktų, serveris turi jį patikrinti ir įrašyti.
Suderinimas reiškia patikrinti, ar įrašymo operacija jau įsigaliojo,
prieš nusprendžiant, ką daryti toliau. Didesniems
sąrašams atlikite [puslapių skaidymo užduotį](pagination/README.md).

## Inspector CLI parengimas

Inspector yra pasirenkamas įrankis, skirtas siųsti užklausas MCP serveriui; pavyzdžių
testams jo nereikia. Vadovaukitės [šaltinio kūrimo instrukcijomis](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ir sukurkite Inspector `2.18.0`, tada PowerShell nustatykite CLI kelią:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Grįžkite į pasirinkto pavyzdžio katalogą ir vykdykite jame dokumentuotas CLI komandas.
Visada nurodykite `--protocol-era modern`: kitu atveju vienkartinės komandos pagal numatytuosius nustatymus naudos
senąją versiją. `--connect-timeout 15000` trunka milisekundes. Keliems
`--tool-arg` argumentams naudokite vieną kintamo argumentų skaičiaus `key=value` parinktį.

Taip sukuriamas CLI, o ne interaktyvioji žiniatinklio programa. Naudokite tik
nejautrius pavyzdinius duomenis ir prieš naudodami privačius duomenis peržiūrėkite priklausomybes.

## Apsaugokite nuotolinį diegimą

Vietiniai stdio pavyzdžiai remiasi patikimu procesų paleidimu. Vien įkėlus juos už
tinklo klausyklės, autentifikavimas ar autorizavimas savaime neatsiranda.
Naudojant Streamable HTTP, kiekvienoje užklausoje turi būti tinkamas `Mcp-Method` ir, jei
reikalaujama, `Mcp-Name` antraštės. Šliuzas turi išsaugoti turinį ir būtinuosius
metaduomenis, patikrinti arba persiųsti tinkamą autentifikavimo iššūkį ir
negrąžinti pašalinto seanso ID ar pasenusios `/sse` srauto.

Azure API Management yra vienas iš šliuzo pavyzdžių. Jis gali taikyti strategijas ir
riboti užklausų dažnį, tačiau serveris vis tiek turi patikrinti, ar prieigos raktas išduotas
jam ir ar skambinantysis gali atlikti prašomą operaciją. Nepersiųskite tiesiai į paskesnę paslaugą prieigos rakto,
skirto kitam ištekliui.
Iš žurnalų pašalinkite kredencialus ir jautrius užklausų turinius.

Vietiniam pavyzdžiui sėkmingai veikiant, atlikite šią diegimo užduotį:

1. Pasirinkite HTTP pavyzdį ir dokumentuokite tikrąjį jo prievadą, galinį punktą bei vykdymo aplinką.
2. Supakuokite dabartinį šaltinio kodą, o ne pasenusį išorinį šabloną, kurio
   suderinamumas su protokolu nepatvirtintas. Paslaptis laikykite platformos paslapčių saugykloje.
3. Prieš atverdami viešą prieigą sukonfigūruokite HTTPS ir autorizavimą. Patikrinkite, ar
   prieigos raktas skirtas šiam serveriui ir suteikia tik tas teises, kurių
   reikia skambinančiajam.
4. Sukonfigūruokite šliuzo užklausų/antraščių tvarkymą ir apribokite užklausų dydį,
   vykdymo trukmę ir dažnį.
5. Naudodami tikrą SDK klientą, per šliuzą patikrinkite aptikimą ir leidžiamą operaciją.
   Taip pat patikrinkite, ar nepavyksta užklausos be prieigos raktų, su netinkama auditorija, nepakankamomis
   teisėmis ar nesuderinamomis metodo/pavadinimo antraštėmis.
6. Išbandykite išteklių išvalymą, kredencialų keitimą ir stebėseną, neįrašydami
   prieigos raktų ar neapdoroto privataus turinio į žurnalus.

Vietiniuose pavyzdžiuose nekonfigūruojamas nuotolinis diegimas, tapatybės teikėjas
ar šliuzo strategija. Prieš atverdami paslaugą, patikrinkite kiekvieną iš jų atskirai.
Išteklių parūpinimas gali kainuoti; naudokite bandomąją prenumeratą ir išvalykite
išteklius.

Prieš diegdami peržiūrėkite [autorizavimo specifikaciją](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [saugumo pamokas](../02-Security/README.md) .

## Užduotis

Sukurkite savo srities problemos sprendimo darbo eigą:

1. Nustatykite tris ar keturias naudingas operacijas ir joms reikalingas teises.
2. Pavaizduokite pagrindinės programos, modelio teikėjo, MCP kliento ir serverio sąveiką.
3. Įgyvendinkite vieną operaciją pagal tikrą vykdomo pavyzdžio SDK šabloną.
4. Pridėkite raginimą, kuriame aprašoma, kaip naudoti operaciją nesuteikiant papildomų teisių.
5. Patikrinkite sėkmingą vykdymą, netinkamą įvestį, atsisakymą ir pakartotinę užklausą.
6. Nuspręskite, kurioms būsenoms reikia aiškaus identifikatoriaus, galiojimo pabaigos arba operacijos rakto.

## Pasitikrinkite, ką išmokote

1. Kuo skiriasi įrankis, išteklius ir raginimas?
2. Kodėl vien schemos validavimo nepakanka įrankio iškvietimui autorizuoti?
3. Ką klientas turi daryti su puslapių skaidymo žymekliu?

**Atsakymas:** Įrankis atlieka operaciją, išteklius pateikia kontekstą, o
raginimas pateikia pakartotinai naudojamus pranešimus. Autorizuojant atskirai nusprendžiama, ar
skambinantysis gali atlikti operaciją. Perduokite žymeklį atgal nepakeistą, kol
serveris nebegrąžins kito žymeklio.

## Santrauka ir tolesni veiksmai

Išbandėte vietinę MCP operaciją ir apsvarstėte, kas pasikeičia jai pasiekus tinklo
ribą. Toliau išbandykite [puslapių skaidymą](pagination/README.md) ir
[spartinimą talpykloje](caching/README.md) per pasirenkamas tikslines užduotis, o tada pritaikykite tai, ką
išmokote,
[geriausios praktikos](../08-BestPractices/README.md) ir
[atvejų analizėse](../09-CaseStudy/README.md). Pasirenkamą išsamesnę temą rasite skiltyje
[išplėstinės temos](../05-AdvancedTopics/README.md).

**Ankstesnė pamoka:** [MCP serverių diegimas](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->