# MCP žodynėlis

Jei terminas nepažįstamas, pasinaudokite šiuo žodynėliu, tada grįžkite į
[mokymosi vadovą](../study_guide.md) arba [įvadą](./README.md).
Apibrėžimai apibūdina MCP, o ne kurios nors konkrečios pagrindinės programos sąsają.
Paskutiniai trys įrašai apibūdina „Microsoft Foundry“ produktus ir kurso šabloną.

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Toliau pateiktos protokolo nuorodos patikrintos 2026 m. gruodžio 3 d.

## Rasti terminą

[MCP](#model-context-protocol-mcp), [Pagrindinė programa](#host), [Klientas](#client),
[Serveris](#server), [LLM](#large-language-model-llm), [Agentas](#agent),
[Įrankis](#tool), [Išteklius](#resource), [Raginimas](#prompt),
[Kontekstas](#context), [Transportas](#transport), [stdio](#stdio),
[Srautinį HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Aptikimas](#discovery), [Galimybė](#capability),
[Užklausos metaduomenys](#request-metadata), [Rezultato tipas](#result-type),
[Be būsenos](#stateless), [Informacijos prašymas](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Plėtinys](#extension),
[Užduotis](#task), [Autentifikavimas](#authentication),
[Autorizavimas](#authorization), [OAuth](#oauth), [Prieigos raktas](#access-token),
[Apimtis](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Raginimo injekcija](#prompt-injection), [Įrankio anotacija](#tool-annotation),
[Puslapiavimas](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Įterpinys](#embedding), [Šaknys](#roots), [Atranka](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP tiltas](#mcp-bridge)

## Modelio konteksto protokolas (MCP)

Atviras protokolas, skirtas kontekstui keistis ir galimybėms iškviesti tarp
programų ir serverių. MCP standartizuoja kliento/ir serverio ribą, o ne
API, naudojamą modeliui iškviesti. Pradėkite nuo [įvado](./README.md).

## Pagrindinė programa

Programa, kuri koordinuoja naudotojo sąsają, prieigą prie modelio, leidimus
ir MCP klientus. Pavyzdžiui, redaktorius gali būti pagrindinė programa. Ji nusprendžia, ar
siųsti modelio pasiūlytą įrankio iškvietimą; pats modelis nėra MCP klientas.

## Klientas

Protokolo komponentas, kurį pagrindinė programa sukuria ryšiui su vienu MCP serveriu palaikyti.
Pagrindinė programa gali valdyti kelis klientus, kurių kiekvienas susietas su kitu serveriu.
Sužinokite, kuo jie skiriasi, skiltyje [pagrindinės sąvokos](../01-CoreConcepts/README.md).

## Serveris

Vietinis procesas arba nuotolinė paslauga, teikianti MCP galimybes, pavyzdžiui, įrankius,
išteklius ir raginimus. Skaičiuotuvo serveris gali pasiūlyti `add` įrankį be
LLM paleidimo. Išbandykite [pirmąjį serverį](../03-GettingStarted/01-first-server/README.md).

## Didysis kalbos modelis (LLM)

Modelis, apdorojantis ir generuojantis kalbą. Programa gali pateikti LLM
įrankių aprašus ir paprašyti pasiūlyti iškvietimus. Programa vis tiek valdo
vykdymą ir tai, kokiais rezultatais dalijamasi su modeliu.

## Agentas

Programos darbo eiga, kurioje modelis padeda pasirinkti veiksmus tikslui pasiekti.
Agentas gali naudoti MCP įrankius, tačiau MCP neapibrėžia jo planavimo ciklo ir
automatiškai nesuteikia jam leidimo veikti.

## Įrankis

Pavadinta operacija, kurią klientas gali iškviesti su struktūrizuotais argumentais, pavyzdžiui,
`add(a, b)` arba dokumentų paieška. Įrankiai gali turėti šalutinį poveikį. Įvesties schema
aprašo leistinus argumentus, bet nesuteikia leidimo juos naudoti.

## Išteklius

Serverio per URI teikiami duomenys, pavyzdžiui, dokumentas arba duomenų bazės schema.
Ištekliaus šablonas aprašo URI grupę su parametrais. Žinant
ištekliaus URI, prieiga prie jo turinio nesuteikiama.

## Raginimas

Įprastai naudojant DI, modeliui pateikiama įvestis arba instrukcijos. MCP **raginimas**
yra serverio pateiktas pakartotinai naudojamas pranešimo šablonas, kurį klientas gali gauti,
pasirinktinai nurodydamas argumentus. Raginimo gavimas pats savaime modelio neiškviečia.
Palyginkite [įrankius, išteklius ir raginimus](../04-PracticalImplementation/README.md).

## Kontekstas

Informacija, pateikiama siekiant padėti modeliui arba programai atlikti užduotį, pavyzdžiui,
dokumento ištrauka arba įrankio rezultatas. Kontekstas nėra automatiškai patikimas ir
nepakeičia leidimų. Panagrinėkite
[aiškiai pateikiamą kontekstą](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transportas

Mechanizmas, perduodantis protokolo pranešimus. MCP apibrėžia stdio ir srautinio
HTTP sąsajas; abi perduoda tą pačią pagrindinių pranešimų semantiką. Žr. oficialią
[transporto apžvalgą](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standartinė įvestis ir standartinė išvestis, naudojamos pranešimams keistis su
kliento paleistu antriniu procesu. Diagnostikos žurnalus siųskite į standartinį klaidų srautą, (`stderr`),
o ne į protokolo standartinę išvestį (`stdout`). Išbandykite
[stdio pamoką](../03-GettingStarted/05-stdio-server/README.md).

## Srautinis HTTP

Standartinis HTTP transportas, skirtas MCP. Kiekvienas pranešimas yra HTTP POST į MCP
galinį tašką; atsakymas gali būti JSON arba su užklausa susietas SSE srautas. MCP protokolo seansas
nebūtinas. Išbandykite
[HTTP srautinį perdavimą](../03-GettingStarted/06-http-streaming/README.md).

## Serverio siunčiami įvykiai (SSE)

HTTP atsakymo formatas, skirtas įvykiams iš serverio perduoti srautu. Srautinis HTTP
gali naudoti SSE įrėminimą; tai nėra tas pats, kas nebenaudojamas HTTP+SSE transportas.
SSE atsakymas neįrodo, kad modelis generuoja tekstą srautu.

## JSON-RPC

Struktūrizuotas pranešimų formatas, skirtas užklausoms, atsakymams, klaidoms ir pranešimams.
MCP naudoja JSON-RPC 2.0. Užklausa turi ID, pagal kurį galima susieti atsakymą;
pranešimui atsakymo nereikia.

## Schema

Mašininiu būdu nuskaitomas duomenų struktūros aprašas. Įrankio įvesties schemose naudojama
JSON Schema argumentams aprašyti, pavyzdžiui, privalomoms savybėms ir skaičių tipams.
Tikrinama struktūra, o ne tai, ar operacija yra autorizuota.

## Programinės įrangos kūrimo rinkinys (SDK)

Biblioteka ir pagalbiniai įrankiai, skirti klientui arba serveriui įgyvendinti tam tikra
programavimo kalba. SDK paketų versijos ir MCP specifikacijos redakcijos
yra skirtingi identifikatoriai. Atskirai patikrinkite pavyzdžio priklausomybes ir palaikomą
protokolo redakciją skiltyje [Darbo pradžia](../03-GettingStarted/README.md).

## Aptikimas

Serverio skelbiamų versijų ir galimybių nustatymas per
`server/discover`. Aptikimas nėra autentifikavimas, o skelbiama palaikymo informacija nesuteikia
leidimo iškviesti įrankį. Žr.
[serverio aptikimą](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Galimybė

Deklaracija, kad klientas arba serveris palaiko funkciją. Klientai savo
galimybes įtraukia į kiekvieną užklausą; serveriai jas paskelbia aptikimo metu.
Pasirinktinei funkcijai reikalingas atitinkamas palaikymas abiejose pusėse.
Žr. oficialią [architektūrą](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Užklausos metaduomenys

Protokolo informacija, perduodama užklausos `_meta` laukuose, įskaitant jo
versiją ir kliento galimybes. Srautinis HTTP taip pat atspindi pasirinktus laukus
antraštėse. Metaduomenys neįrodo skambinančiojo tapatybės.

## Rezultato tipas

Laukas `resultType` nurodo sėkmingo protokolo rezultato tipą,
pavyzdžiui, `complete` arba `input_required`. JSON-RPC klaida yra atskiras klaidos
atsakymas, o ne sėkmingas rezultatas. Sužinokite daugiau pamokoje
[protokolo funkcijos](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Be būsenos

Kiekviena protokolo užklausa yra savarankiška ir nepriklauso nuo ankstesnio
inicializavimo rankos paspaudimo ar protokolo seanso. Programos vis tiek gali aiškiai valdyti
būseną, pavyzdžiui, naudodamos autorizuotas nuorodas. Būsenos nebuvimas
nereiškia, kad kiekvieną operaciją galima kartoti arba saugu bandyti iš naujo.

## Papildomos informacijos prašymas

Būdas serveriui, teikiant atsakymą, paprašyti papildomos naudotojo įvesties.
Pagrindinė programa parodo užklausą ir surenka patvirtintą įvestį. Dabartiniame
protokole tam taikomas MRTR šablonas, o ne nepaprašytas serverio atgalinis iškvietimas.

## Kelių užklausų ciklų prašymai (MRTR)

Šablonas, pagal kurį serveris grąžina `input_required`, klientas gauna
prašomą įvestį, o tada pakartoja operaciją, pateikdamas įvesties atsakymus
ir nepermatomą užklausos būseną. Nauja užklausa vis tiek turi būti autorizuota.
Žr. oficialų [MRTR apibrėžimą](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Plėtinys

Pasirenkamas MCP papildymas, kuriam reikia aiškaus galimybių palaikymo.
Plėtiniai nėra automatiškai prieinami kiekvienoje pagrindinėje programoje ar serveryje.
Pavyzdžiai: „Tasks“ ir „MCP Apps“; žr.
[specifikacijos apžvalgą](https://modelcontextprotocol.io/specification/2026-07-28).

## Užduotis

Pasirinktiniame „Tasks“ plėtinyje ilgai vykdoma operacija pateikiama kaip
deskriptorius, kurį klientas gali naudoti eigai patikrinti ir rezultatui gauti.
Tai nėra tas pats, kas įprastas įrankio iškvietimas ar mokymo užduotis.
Prieš naudodami plėtinį, perskaitykite [pagrindines sąvokas](../01-CoreConcepts/README.md) .

## Autentifikavimas

Nustatymas, kas arba kas nors teikia užklausą. Pavyzdžiui, patvirtinus kredencialą,
galima nustatyti skambinančiojo tapatybę. Tai skiriasi nuo sprendimo, kokią
konkrečią operaciją ta tapatybė gali atlikti.

## Autorizavimas

Sprendimas, ką autentifikuotas skambinantysis gali pasiekti arba atlikti. Taikykite jį kiekvienai
operacijai ir prašomam ištekliui, o ne tik prisijungimo metu.
Pradėkite nuo [MCP saugumo](../02-Security/README.md).

## OAuth

Deleguotosios prieigos sistema, naudojanti prieigos žetonus. MCP HTTP
autorizavimo sraute MCP serveris yra apsaugotų išteklių serveris, o MCP
klientas gauna žetonus iš autorizavimo serverio. Vien OAuth nėra naudotojo
prisijungimo protokolas; „OpenID Connect“ prideda tapatybės sluoksnį.
Žr. [MCP autorizavimą](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [OAuth užduotį](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Prieigos žetonas

Kredencialas, pateikiamas apsaugotai paslaugai. Serveris privalo patikrinti
žetoną, įskaitant jo išdavėją, numatytą auditoriją, galiojimo pabaigą ir taikomas
teises. Niekada nerašykite žetonų į žurnalus ir neperduokite vienai paslaugai skirto žetono
kitai paslaugai kaip greito sprendimo.

## Apimtis

Įvardytas leidimas, prašomas arba suteikiamas per autorizavimo procesą.
Apimtis apriboja prieigą, bet nepakeičia konkrečių duomenų ar
operacijos patikrinimų. Prašykite tik būtinų teisių.

## Įrodymo raktas kodo mainams (PKCE)

OAuth apsauga, susiejanti autorizavimo kodo mainus su
kliento sugeneruota paslaptimi, vadinama kodo tikrintuvu. Autorizavimo užklausoje siunčiamas
išvestinis iššūkis; žetono užklausa įrodo, kad tikrintuvas žinomas.
MCP autorizavime naudojamas S256 iššūkio metodas.

## JSON žiniatinklio žetonas (JWT)

Teiginių pateikimo formatas, dažnai naudojamas prieigos žetonams. Pasirašytas JWT
nėra patikimas vien dėl to, kad jį galima iškoduoti: prieš priimdami patikrinkite jo parašą, išdavėją,
auditoriją, galiojimo pabaigą ir taikomas teises.
Žr. [paprastą autentifikavimą](../03-GettingStarted/11-simple-auth/README.md).

## Kliento ID metaduomenų dokumentas (CIMD)

OAuth kliento metaduomenų dokumentas, gaunamas naudojant HTTPS URL kaip kliento ID.
Autorizavimo serveris patikrina dokumentą ir jame nurodytas registruotas peradresavimo
vietas. Dokumente aprašomas klientas, bet nesuteikiama prieiga prie duomenų.
Žr. [MCP autorizavimą](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dinaminė kliento registracija (DCR)

OAuth mechanizmas, leidžiantis registruoti klientą programiškai. DCR nebenaudojamas
MCP 2026-07-28; naujoms integracijoms reikėtų naudoti kliento ID metaduomenų dokumentus
arba, kai tinka, išankstinę registraciją. Palyginimo
[pavyzdyje](../02-Security/samples/cimd-dcr-auth/README.md)
paliktas senasis kelias mokymosi tikslais, o ne kaip numatytasis pasirinkimas naujiems darbams.

## Raginimo injekcija

Nepatikimas turinys, kuriuo mėginama nukreipti modelį arba programą nuo
numatytų instrukcijų. Gautame puslapyje arba įrankio rezultate gali būti tokio
turinio. Išorinį tekstą laikykite duomenimis, o leidimus užtikrinkite ne modelio lygmeniu.
Panagrinėkite [saugumo priemones](../02-Security/mcp-security-controls.md).

## Įrankio anotacija

Metaduomenų užuominos apie įrankį, pavyzdžiui, `readOnlyHint`, `destructiveHint`, arba
`idempotentHint`. Užuominos padeda klientui paaiškinti iškvietimus arba juos apdoroti; jos nėra
saugumo užtikrinimo priemonė ir neįrodo, kad įrankis yra saugus.

## Puslapiavimas

Ribotos sąrašo dalies grąžinimas kartu su žymekliu, skirtu kitam puslapiui gauti.
Taip apribojamas atsakymo dydis, o klientai gali likusią dalį gauti sąmoningai.
Išbandykite [puslapiavimą](../04-PracticalImplementation/pagination/README.md).

## Informacijos gavimu papildytas generavimas (RAG)

Programos šablonas, pagal kurį gaunama aktuali informacija ir ji pateikiama
modeliui prieš generuojant atsakymą. MCP gali pateikti informacijos gavimo įrankius arba duomenis,
tačiau neapibrėžia ir negarantuoja RAG proceso kokybės.
Išbandykite [duomenų bazių ir RAG laboratorijas](../11-MCPServerHandsOnLabs/README.md).

## Įterpinys

Skaitinė turinio reprezentacija, naudojama, pavyzdžiui, panašumo
paieškai. Panašumas neįrodo, kad rezultatas teisingas ar kad turite teisę jį pasiekti.
Išbandykite [semantinę paiešką](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Šaknys

Nebenaudojama MCP funkcija, skirta aprašyti susijusias failų sistemos vietas.
Šaknys buvo informacinės, o ne prieigos kontrolės riba. Kurdami naujus sprendimus, perduokite
patvirtintus kelius per įrankių argumentus, išteklių URI arba serverio konfigūraciją
ir prieigą užtikrinkite atskirai.

## Mėginių ėmimas

Nebenaudojama MCP funkcija, kuri leido serveriui prašyti kliento sugeneruoti
modelio atsakymą. Tai nereiškia, kad įprastas modelio generavimas nebenaudojamas.
Kurdami naujas serverio integracijas, naudokite aiškiai įgaliotą modelio teikėjo
API; žr. [tiesioginį generavimą per teikėją](../05-AdvancedTopics/mcp-sampling/README.md).
Oficialus [nebenaudojamų funkcijų registras](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
atskiria nebenaudojamas funkcijas nuo pašalintų.

## Foundry Toolkit

„Microsoft Foundry Toolkit for Visual Studio Code“: plėtinys, skirtas agentams,
modeliams ir MCP serveriams kurti bei testuoti redaktoriuje. Tai
kūrimo įrankis, o ne MCP galinis punktas, nors jis gali sugeneruoti pradinį kodą
skirtą [Foundry Toolbox](#foundry-toolbox). Tai nėra [MCP tiltas](#mcp-bridge).
Išbandykite [Foundry Toolkit pamoką](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
arba perskaitykite [apžvalgą „Learn“ svetainėje](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Valdomas MCP galinis punktas „Microsoft Foundry“ projekte. Jis suteikia agentams vieną
galinį punktą, skirtą daugeliui įrankių, pavyzdžiui, MCP serveriams, OpenAPI, A2A ir žiniatinklio paieškai,
ir jam reikia mokamų (Azure išteklių). Įrankis, pažymėtas `require_approval=always`
neblokuoja `tools/call`; agento kodas pirmiausia turi paprašyti naudotojo leidimo.
Suderinamumas su MCP 2026-07-28 nebuvo išbandytas
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Palyginkite [Foundry Toolkit](#foundry-toolkit) ir [MCP tiltą](#mcp-bridge), arba
perskaitykite [Toolbox apžvalgą](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP tiltas

Šiame kurse pagrindinio kompiuterio kodas pateikia MCP serverio įrankius Foundry agentui
kaip funkcijų įrankius. Pagrindinis kompiuteris patikrina leidžiamų įrankių sąrašą, paprašo patvirtinti kiekvieną
iškvietimą, jį įvykdo naudodamas MCP klientą ir grąžina rezultatą. Tai kurso
šablonas, o ne „Microsoft“ produktas, ir jis skiriasi nuo
[Foundry Toolbox](#foundry-toolbox) ir [Foundry Toolkit](#foundry-toolkit).
Žr. [5.13 pamoką](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ir [Foundry funkcijų iškvietimą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Mokykitės toliau

Grįžkite į [penkių etapų mokymosi kelią](../study_guide.md#five-stage-learning-path)
arba [pagrindines sąvokas](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->