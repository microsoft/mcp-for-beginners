# Saugumas ir kelių nuomininkų palaikymas

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirinktinį Inspector **2.18.0**.
Perskaitykite dabartinius [autorizacijos reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [saugumo geriausią praktiką](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
kartu su [paleidžiama programa](../solution/README.md).
Skirkite 45–90 minučių, neįskaitant sąrankos ir atsisiuntimų. Pirmiausia perskaitykite
[architektūros laboratorinį darbą](../01-Architecture/README.md) ; tiesioginiam izoliavimo
patikrinimui taip pat reikia specialios duomenų bazės iš [04 laboratorinio darbo](../04-Database/README.md).

## Mokymosi tikslai

- Įdiekite ir patikrinkite RLS, kad būtų užtikrintas kelių nuomininkų duomenų izoliavimas.
- Sukurkite autentifikavimą ir autorizavimą naudodami Microsoft Entra ID.
- Konfigūruokite audito registravimą tinkamai apsaugodami duomenis.
- Taikykite apsaugą keliais lygmenimis visoje programoje ir duomenų bazėje.
- Patvirtinkite valdiklius atlikdami sistemingus bandymus.
- Stebėkite saugumo įvykius ir nustatykite reagavimo procedūrą.

## Nustatykite pasitikėjimo ribą

Pateikta programa yra **tik stdio**. Patikimas vietinis operatorius pateikia
`DATABASE_URL` ir `ALLOWED_STORES`. Įrankių argumentai, elicitavimo atsakymai,
kliento metaduomenys ir gautas produktų tekstas yra nepatikimi. Nė vienas iš jų negali įtraukti parduotuvės
į pagrindinio subjekto leidžiamų sąrašą. Kiekvienai vietinei saugumo ribai naudokite atskirą procesą ir ribotų teisių duomenų bazės
prisijungimo duomenis.

`Principal.authorize` vykdoma prieš kiekvieną įrankio operaciją, prieš pasiekiant duomenų bazės/teikėją
. MRTR tik gauna trūkstamą parduotuvės pasirinkimą; jis nesuteikia prieigos.
Skambinantysis gali pateikti bet kokį elicitavimo atsakymą, todėl po pasirinkimo autorizavimas atliekamas
dar kartą. Ankstesnis įrankio iškvietimas, aptikimo atsakymas, ryšys
arba nepermatoma tęsinio būsena nėra tapatybės įrodymas.

## Duomenų bazės valdikliai keliais lygmenimis

Peržiūrėkite [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ir
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Naudokite vykdymo aplinkos prisijungimo paskyrą, kuri nėra savininko ar supernaudotojo paskyra ir paveldi `mcp_reader`,
   neturi `BYPASSRLS`, taip pat neturi rašymo ar schemų kūrimo privilegijų.
1. Įjunkite ir priverskite taikyti RLS visoms nuomininkams priklausančioms lentelėms, įskaitant įdėtuosius vektorius
   ir eilučių elementus. Sudėtiniuose išoriniuose raktuose turi būti nuomininko raktas.
1. Naudokite SELECT politikas su uždaru atsisakymo principu, jei trūksta/arba tuščias parduotuvės nustatymas.
1. Prieš nustatydami kontekstą pradėkite tik skaitymui skirtą operaciją su
   `set_config('app.store_id', $1, true)`.
1. Susiekite kiekvieną užklausos reikšmę. Pateikite įvardytas operacijas, o ne skambinančiojo SQL ar savavališkus
   lentelių/stulpelių identifikatorius.
1. Apribokite datų intervalą, rezultatų skaičių, telkinio dydį ir vykdymo laiką.

Pasirinktinis PostgreSQL nustatymas **nėra autentifikavimo mechanizmas**. Kiekvienas, turintis
duomenų bazės prisijungimo duomenis, gali jį nustatyti. Programa privalo saugoti savo
duomenų bazės prisijungimo duomenis, atmesti neautorizuotas parduotuves ir neatskleisti savavališko
SQL maršruto. Norėdami geriau apsisaugoti nuo pažeistos programos, naudokite
atskirus nuomininkų prisijungimo duomenis,/duomenų bazes arba duomenų bazėje užtikrinamą tapatybės susiejimą.

`FORCE ROW LEVEL SECURITY` neapriboja supernaudotojų ar `BYPASSRLS` vaidmenų.
Aprūpinimui ir duomenų įkėlimui naudojami atskiri operatoriaus įgaliojimai. Niekada nedėkite šių
prisijungimo duomenų į MCP prieglobos konfigūraciją. Pavyzdyje skaitomi tik sintetiniai klientų
vardai; norint įtraukti asmens duomenis, reikia peržiūrėti duomenų klasifikavimą ir saugojimo terminus.

## Sukurkite nuotolinės HTTP autorizacijos ribą

Vietinio subjekto nepakanka Azure Container Apps ar bendrinamam HTTP
serveriui. OAuth suteikia prieigą naudojant žetonus; **išdavėjas** sukuria žetoną, o
jo **auditorija** nurodo numatytą gavėją. Proof Key for Code
Exchange (PKCE) susieja autorizacijos kodą su jo paprašiusiu klientu.
Tarp svetainių vykdoma užklausa (CSRF) apgauna naršyklę, kad ši atliktų nepageidaujamą užklausą;
serverio pusėje vykdoma užklausa (SSRF) apgauna serverį, kad šis gautų nepageidaujamą
paskirties vietą. DNS perrišimas pakeičia vardų skyros rezultatus, kad būtų nukreipta
užklausa į nenumatytą adresą. Transport Layer Security (TLS) apsaugo
tinklo srautą. Prieš atskleisdami galinį punktą, įdiekite šiuos valdiklius:

| Sritis | Privalomas projektinis sprendimas |
| --- | --- |
| Apsaugoto ištekliaus aptikimas | Paskelbkite RFC 9728 metaduomenis ir naudingą `WWW-Authenticate` iššūkį; klientai aptinka patikimo autorizacijos serverio metaduomenis per RFC 8414 arba OpenID Connect aptikimą. |
| Autorizacijos kodo srautas | Naudokite OAuth 2.1, PKCE su S256, tikslų peradresavimo URI atitikimą, apsaugą nuo CSRF ir trumpalaikę vienkartinio naudojimo būseną. |
| Išteklių indikatoriai | Įtraukite RFC 8707 `resource` į autorizacijos ir žetono užklausas, nurodydami kanoninį MCP serverio URI. |
| Žetono tikrinimas | Kiekvienos užklausos metu patikrinkite parašą,/algoritmą, patikimą išdavėją, MCP serverio auditoriją, galiojimo pabaigą,/galiojimo pradžios laiką ir konkrečiai operacijai skirtas apimtis; patikrintą tapatybę susiekite su parduotuvėmis serverio pusėje. |
| Išdavėjo atsakymo tikrinimas | Kartu su PKCE užklausa įrašykite patvirtintą numatomą išdavėją. Jei pateiktas `iss` išdavėjas, tiksliai jį palyginkite, įskaitant klaidų atsakymus, prieš siųsdami kodą į žetonų galinį punktą. Atmeskite trūkstamą `iss` išdavėją, `authorization_response_iss_parameter_supported=true`jei jis nurodytas metaduomenyse; jei nenurodytas ir jo nėra, specifikacija leidžia tęsti. Nenormalizuokite išdavėjo eilutės. |
| Kliento registracija | Pirmenybę teikite Client ID Metadata Documents (CIMD) arba išankstinei registracijai, jei tai palaikoma. Dinaminė kliento registracija yra nebenaudotina, o ne naujo pavyzdžio numatytoji parinktis. Gautus metaduomenis laikykite nepatikimais ir apsisaugokite nuo SSRF bei DNS perrišimo. |
| Tolesnių sistemų prisijungimo duomenys | Niekada neperduokite kliento MCP prieigos žetono PostgreSQL ar Foundry. Gaukite atskirą, tinkamos apimties tolesnės sistemos žetoną/ar prisijungimo duomenis. |
| Tinklo riba | Naudokite TLS, tikrinkite Host ir Origin pagal aiškius leidžiamų reikšmių sąrašus, atmeskite netinkamas Origin reikšmes, apsaugokite DNS skyros procesą ir palikite vietinius klausytojus susietus su loopback sąsaja. Trūkstama Origin reikšmė nėra autentifikavimas. |
| Sutikimas ir apimtis | Prašykite mažiausių privilegijų ir padidinkite jas tik dabartinei operacijai. Tarpiniam serveriui prieš trečiosios šalies autorizavimą reikia kiekvieno kliento naudotojo sutikimo. |

Naudokite dabartinį SDK palaikymą būsenos neturinčiam Streamable HTTP ir dabartinio protokolo
klientams. Neapdorotoms HTTP užklausoms reikia atitinkančių maršrutizavimo antraščių, (`Mcp-Method`,
taip pat `Mcp-Name` įvardytoms operacijoms reikalingų), versijos metaduomenų ir Authorization antraštės
kiekvienoje užklausoje. Neįdiekite iš naujo rankos paspaudimo, seanso ID, seno SSE galinio punkto
arba nuolatinio `logging/setLevel` nustatymo.

Šioje pamokoje aprašoma nuotolinė riba; programoje nėra žetonų
tikrintuvo ar debesijos galinio punkto. Tikrinkite autorizacijos serverio, šliuzo ir Entra
sąveiką realiame diegime, įskaitant neigiamus bandymus.

## Atlikite auditą ir patikrinimą

Saugokite operatoriaus audito įvykius, kuriuose fiksuojami autorizavimo atsisakymai, įrankio rezultatas, trukmė
ir neskelbtinas koreliacijos identifikatorius. Apribokite prieigą ir saugojimo trukmę.
Neregistruokite nešėjo žetonų, prisijungimo eilučių, išsamių argumentų, produktų
įterptųjų vektorių ar klientų duomenų. Žurnalo pranešimas yra tyrimo įrodymas,
o ne įrodymas, kad PostgreSQL neleido prieigos.

Paleiskite [neprisijungus vykdomus bandymus](../solution/README.md#run-without-external-services)
parduotuvių atsisakymo ir MRTR atšaukimo atvejais. Paleiskite
[tiesioginį duomenų bazės bandymą](../solution/README.md#verify-real-postgresql-isolation)
tikram RLS, telkinio pakartotiniam naudojimui, atšaukimui ir tik skaitymo teisėms patikrinti. Imitacijos tikrina tik
programos sutartį, o SQL analizės bandymai – tik sintaksę.

## Išnagrinėkite

Sukurkite grėsmių lentelę, kurioje būtų nepatikimas įrankio naudotojas, pažeistas prieglobos kompiuteris, kenkėjiškas
produkto aprašas, nutekėję duomenų bazės prisijungimo duomenys ir klaidingai priskirtas operatoriaus vaidmuo.
Kiekvienai grėsmei nurodykite prevenciją, aptikimą, likutinę riziką ir atsakingą asmenį.

Nuotolinei autorizacijai parenkite neigiamų bandymų planus, skirtus netinkamai auditorijai, pasibaigusiam
žetono galiojimo laikui, netinkamam išdavėjui, pateiktai, bet neatitinkančiai `iss`reikšmei, trūkstamam skelbiamam `iss`,
nepatikimam Origin, atšauktai prieigai prie parduotuvės ir pakartotinai panaudotam kelių nuomininkų identifikatoriui. Užrašykite
numatomą HTTP/protokolo klaidą ir patvirtinkite, kad tolesnis iškvietimas neįvyko.

Patikrinkite grėsmių lentelę: nutekėję vykdymo aplinkos duomenų bazės prisijungimo duomenys yra likutinė
rizika, nes vien duomenų bazės nustatymas neautentifikuoja parduotuvės. Atmestas
įrankio iškvietimas neturėtų pasiekti saugyklos ar teikėjo.

Įvykus incidentui, apribokite prieigą, išsaugokite nuasmenintus įrodymus ir atšaukite paveiktus
prisijungimo duomenis/bei identifikatorius pagal patvirtintą procedūrą, patikrinkite nuomininkų ribas,
ir laikykitės saugyklos [saugumo politikos](../../SECURITY.md). Neviesinkite
neatskleistų pažeidžiamumų informacijos.

## Ką išmokote

Autentifikavimas nustato, kas skambina; autorizavimas apriboja operacijas;
RLS suteikia papildomą duomenų bazės valdiklį.
[Ankstesnė: architektūra](../01-Architecture/README.md) |
[Kita: aplinkos sąranka](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->