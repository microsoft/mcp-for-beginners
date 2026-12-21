# Apsaugokite pažangią MCP programą

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python pavyzdžiuose naudojamos **3.13.17** ir `mcp` **2.3.0**. Apsaugotame Java pavyzdyje
naudojama Java **25.0.5.1+2**, Spring AI **2.1.0**, ir MCP Java SDK **2.2.0**.
Žr. [Python versijų fiksavimo informaciją](../../../../05-AdvancedTopics/requirements.txt) ir
[OAuth pavyzdį](../mcp-oauth2-demo/README.md) kur rasite visą sąranką.

**5 etapas · Pažengusiesiems · Numatoma trukmė: 60–120 min.**, neįskaitant sąrankos, atsisiuntimų
ir debesijos parengimo. Pirmiausia užbaikite [02 modulio saugos](../../02-Security/README.md),
[paprasto autentifikavimo](../../03-GettingStarted/11-simple-auth/README.md),
ir [OAuth](../mcp-oauth2-demo/README.md) bei
[Entra ID](../mcp-security-entra/README.md) pamokas 3 etape.

Autorizacijos sprendimu klausiama, ar autentifikuotas iškvietėjas gali atlikti
operaciją. Sutikimas patvirtina asmens suteiktą leidimą; jis nepakeičia
serverio atliekamo autorizacijos patikrinimo. Serverio užklausų klastojimas (SSRF) įvyksta
kai užpuolikas priverčia serverį pasiekti nenumatytą tinklo adresą.
Tarpusavio svetainių užklausų klastojimas (CSRF) apgauna naršyklę ir priverčia ją siųsti nepageidaujamą
užklausą, naudojant jau turimus naudotojo kredencialus.
Kelių užklausų–atsakymų ciklų užklausa (MRTR) leidžia serveriui paprašyti įvesties, o tada klientas
pakartoja operaciją su atsakymu.

## Mokymosi tikslai

- Atskirkite autentifikavimą, autorizaciją, sutikimą ir modelio saugą.
- Taikykite naujausius OAuth aptikimo ir ištekliui skirtų žetonų reikalavimus.
- Užkirskite kelią supainioto tarpininko veikimui, žetonų persiuntimui, SSRF ir netinkamam identifikatorių naudojimui.
- Apribokite įrankių vykdymą, o gautas instrukcijas laikykite nepatikimais duomenimis.
- Planuokite veiklos stebėseną ir tiekimo grandinės kontrolę, nepervertindami jų aprėpties.

## Nustatykite pasitikėjimo ribas

MCP pagrindinėje programoje yra kliento komponentų, kurie palaiko ryšį su serveriais. Modelis gali
pasiūlyti iškviesti įrankį, tačiau už politikos laikymąsi vis tiek atsako pagrindinė programa ir serveris.
Įrankių aprašai, raginimai ir išvesties anotacijos nesuteikia autorizacijos.
Autentifikuokite iškvietėją, patikrinkite operacijai reikalingus leidimus, patvirtinkite jos
argumentus, gaukite reikiamą sutikimą ir tik tada ją vykdykite.

Naudojant stdio, pagrindinė programa paleidžia vietinį procesą ir perduoda jam kredencialus per
aplinką arba paslapčių valdymo mechanizmą. HTTP OAuth srautai nėra stdio
autentifikavimo mechanizmas. Vietiniam procesui vis tiek reikia failų sistemos izoliavimo,
mažiausių privilegijų ir patikrintos paleidimo konfigūracijos.

## HTTP autorizacijos kontrolinis sąrašas

Vadovaukitės normine
[autorizacijos specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
kartu su
[saugos geriausios praktikos gairėmis](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Riba | Privalomas įgyvendinimo elgesys |
| --- | --- |
| Išteklių aptikimas | RFC 9728 metaduomenys ir viešas 401 iššūkis |
| Išdavėjo aptikimas | Patikrinkite RFC 8414/OpenID Connect išdavėjo metaduomenis |
| Naršyklės srautas | PKCE S256, state ir tiksliai užregistruoti peradresavimo URI |
| Žetono paskirtis | RFC 8707 `resource` kanoniniam MCP ištekliui |
| Autorizacijos atsakas | Susiekite su tikėtinu išdavėju; patikrinkite, jei yra `iss` |
| Paskelbtą `iss` palaikymą | Atmeskite, jei nėra `iss` kai apie palaikymą paskelbta |
| Žetono tikrinimas | Parašas, išdavėjas, auditorija, galiojimo pabaiga, apimtys arba vaidmenys |
| Kredencialų saugykla | Atskirkite kredencialus pagal autorizacijos serverio išdavėją |
| Kliento registracija | CIMD arba išankstinė registracija; DCR nebenaudojama |

Interaktyviems klientams naudokite autorizacijos kodo srautą su PKCE S256. Siųskite
RFC 8707 `resource` ir autorizacijos, ir žetono užklausose. Užfiksuokite
tikėtiną išdavėją kartu su PKCE operacija ir prieš išpirkdami kodą palyginkite bet kokį pateiktą atsakymą
`iss` tiksliai, kaip eilutę. Jei metaduomenyse nustatyta
`authorization_response_iss_parameter_supported: true`, taip pat atmeskite, jei nėra
`iss` . Tikrinkite žetoną ir konkrečiai operacijai reikalingus leidimus kiekvienoje
ištekliaus užklausoje, ne tik aptikimo metu.

Jei įmanoma, rinkitės kliento ID metaduomenų dokumentus (CIMD) arba
išankstinę registraciją. Pakeitus išdavėją, pakartotinai nenaudokite kliento kredencialų.

CIMD savaime neužtikrina, kad savavališki HTTPS metaduomenys yra saugūs. Apribokite atsisiunčiamų duomenų dydį ir trukmę,
tikrinkite peradresavimus, išspręskite paskirties adresus ir patikrinkite juos dar kartą, blokuokite
privačius, grįžtamojo ryšio, vietinio tinklo ir debesijos metaduomenų adresus, nebent tai aiškiai
leidžiama pagal atskirą vietinio kūrimo politiką. Taikykite tas pačias SSRF
kontroles išteklių metaduomenims, išdavėjo metaduomenims ir įrankių inicijuojamoms URL užklausoms.

Viešieji klientai negali saugoti kliento paslapties. Konfidencialūs klientai privalo apsaugoti
savo kredencialus, pageidautina naudodami valdomąją tapatybę arba saugią kredencialų
saugyklą. Nelaikykite modelio gebėjimo pakartoti paslaptį autentifikavimu.

## Jokių žetonų persiuntimų

MCP serveris privalo atmesti žetonus, kurie nebuvo išduoti jo paties ištekliaus auditorijai.
Nepriimkite Microsoft Graph arba Foundry skirtų žetonų ir nepersiųskite jų
nepakeistų. Gaukite atskirą žemesnės grandies kredencialą per aiškiai
autorizuotą apsikeitimą, deleguotą srautą arba darbo krūvio tapatybę. Užtikrinkite ir
MCP operacijos, ir žemesnės grandies API autorizaciją.

Veikdami kaip OAuth tarpinis serveris, gaukite **kiekvieno kliento sutikimą prieš** inicijuodami
aukštesnės grandies srautą. Susiekite sutikimą su naudotoju, kliento ID, apimtimis ir tiksliu
peradresavimo URI. Esamas aukštesnės grandies teikėjo sutikimo slapukas nesuteikia leidimo
naujai užregistruotam MCP klientui. Naršyklės sutikimui naudokite CSRF apsaugą, vienkartinę būseną, saugius
slapukus ir apsaugą nuo įterpimo į rėmelius.

## Būsenos nebuvimas nereiškia leidimų nebuvimo

Dabartiniame pagrindiniame protokole nėra sesijos ar inicializavimo rankos paspaudimo.
Kiekvienoje užklausoje versija ir galimybės pateikiamos `_meta`; HTTP maršrutizavimui, kai reikia, naudojami
`Mcp-Method` ir `Mcp-Name` . Šie laukai yra nepatikimi metaduomenys,
o ne tapatybė. Niekada nesuteikite leidimų pagal kliento pavadinimą, ryšio ID ar įsimintą
sesiją.

Pavyzdyje [su kontekstu](../../../../05-AdvancedTopics/samples/advanced_server.py) parodomi aiškūs
serverio sukurti identifikatoriai su galiojimo pabaiga, atšaukimu ir savininko patikromis. Susiejimas su OS naudotoju
taikomas tik vietiniam stdio. Nuotolinis serveris turi susieti identifikatorius su
patvirtintu subjektu ir kiekvieną jų naudojimą iš naujo autorizuoti pagal bendrinamą saugyklą. Spėjimo
apsunkinimas savaime nėra autorizacija.

MRTR `requestState` klientui jį grąžinus, gali kontroliuoti užpuolikas.
Apsaugokite verslo logikai svarbią būseną, susiedami ją su vientisumu, subjektu, operacija,
parametrais ir galiojimo pabaiga. Vienkartiniams veiksmams pridėkite serverio pusėje atliekamą naudojimo vieną kartą užtikrinimą.
Formos duomenų išgavimas nėra
autentifikavimo ar šalutinio poveikio patvirtinimo pakaitalas.

## Vietinio transporto kontrolės priemonės

Pavyzdinis [HTTP serveris](../../../../05-AdvancedTopics/samples/http_server.py) susiejamas su `127.0.0.1`
ir įjungia aiškius Host bei Origin leidžiamų reikšmių sąrašus. Jis pateikia tik aritmetikos funkcijas
ir **nėra** apsaugotas gamybinis galinis punktas. Grįžtamojo ryšio ir Origin patikros
mažina DNS susiejimo iš naujo riziką, tačiau nepakeičia autentifikavimo.

Naudokite [OAuth pasisveikinimo pavyzdį](../mcp-oauth2-demo/README.md) apsaugotam vietiniam
įrenginių tarpusavio srautui. Jo testai tikrina tikrą žetonų išdavimą, netinkamo
ištekliaus atmetimą, išdavėjo ir auditorijos patikras bei oficialių SDK įrankių iškvietimus.
Tai nėra gamybinis autorizacijos serveris ar naršyklės prisijungimo įgyvendinimas.

## Modelio ir įrankių sauga

Paieškos ištraukas, dokumentus, įrankių išvestį ir agento argumentus laikykite
nepatikimais duomenimis. Atskirkite instrukcijas, išsaugokite kilmės informaciją, sudarykite leidžiamų
įrankių ir paskirties vietų sąrašus, o jautriems veiksmams reikalaukite aiškaus patvirtinimo.
Apribokite įvesties ir išvesties dydį, lygiagretumą, vykdymo laiką ir teikėjo išlaidas.
Procesams naudokite/vykdomų darbo krūvių izoliavimą konteineriuose; nepateikite
neribotos prieigos prie apvalkalo ar failų rašymo įrankio kaip pradedančiųjų pavyzdžio.

Microsoft Prompt Shields ir Azure AI Content Safety gali pateikti papildomų aptikimo
signalų; jie nėra apsauga nuo raginimų injekcijos ar autorizacijos
ribos įrodymas. Prieš įjungdami patikrinkite klaidingai teigiamus ir neigiamus rezultatus, sutrikimus ir duomenų saugojimo
reikalavimus. Čia neteigiama, kad integracija su Content Safety veikia realiuoju laiku.
Tai neteigiamas.

## Stebėsena ir tiekimo grandinė

stdio žurnalus rašykite į stderr, o diegimams naudokite OpenTelemetry arba patvirtintą telemetrijos
kanalą. Užmaskuokite žetonus, API raktus užklausos eilutėse, asmens
duomenis ir neapdorotas teikėjo išimtis. Registruokite operacijų pavadinimus, saugius būsenos
kodus, trukmę, koreliacijos identifikatorius ir politikos sprendimus. Apribokite
prieigą prie telemetrijos ir apgalvotai nustatykite saugojimo trukmę.

Fiksuokite priklausomybių versijas, peržiūrėkite ankstesnių grandžių leidimus, vykdykite vietines priklausomybių patikras,
o jei ekosistemoje naudojami užrakinimo failai, išsaugokite patikrintus jų variantus. Sėkmingas vienetų testas
neįrodo priklausomybių patikros aprėpties. Peržiūrėkite nustatytus
saugos pažeidžiamumus pagal privačią saugos procedūrą saugykloje.

## Patikra ir įrodymai

Iš `05-AdvancedTopics`, paleiskite:

```powershell
python -m pytest tests -q
```

Peržiūrėkite tikslinius testus, skirtus netinkamam savininkui,/pasibaigusio galiojimo identifikatoriams, netinkamoms Host ir
Origin reikšmėms, protokolo versijos klaidoms, teikėjų sutrikimams ir aiškiam Foundry
patvirtinimui. Atskirai paleiskite Java pavyzdžio testus iš jo katalogo, kaip nurodyta dokumentacijoje.
Tai elgesio patikros, o ne įsilaužimo testas ar saugumo sertifikatas.
Šiomis patikromis netikrinama tiesioginė Entra, išorinis OAuth, Azure diegimas ar
saugos paslaugų iškvietimai; tam reikia sukonfigūruotų išteklių ir kredencialų.

## Patikrinkite ir apibendrinkite

Ar kitos API skirtas OAuth žetonas leidžia iškviesti šį MCP išteklių? Ne.
Patikrinkite numatytą žetono auditoriją ir kiekvienai operacijai reikalingą leidimą.
Aptikimo metaduomenys ir kliento pateiktas identifikatorius neįrodo tapatybės.

## Kas toliau

**Ankstesnė:** [mastelio didinimas](../mcp-scaling/README.md) ·
**Kita:** [paieška žiniatinklyje](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->