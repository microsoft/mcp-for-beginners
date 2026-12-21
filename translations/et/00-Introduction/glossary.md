# MCP sõnastik

Kasuta seda sõnastikku, kui mõni termin on sulle võõras, ja naase seejärel
[õppematerjali juurde](../study_guide.md) või [sissejuhatuse juurde](./README.md).
Mõisted kirjeldavad MCP-d, mitte ühegi konkreetse hostrakenduse liidest.
Kolm viimast kirjet tähistavad Microsoft Foundry tooteid ja kursuse mustrit.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Allpool toodud protokolliviited kontrolliti 3. detsembril 2026.

## Leia termin

[MCP](#model-context-protocol-mcp), [Host](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Tööriist](#tool), [Ressurss](#resource), [Viip](#prompt),
[Kontekst](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Skeem](#schema), [SDK](#software-development-kit-sdk),
[Avastamine](#discovery), [Võimekus](#capability),
[Päringu metaandmed](#request-metadata), [Tulemuse tüüp](#result-type),
[Olekuta](#stateless), [Lisateabe küsimine](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Laiendus](#extension),
[Ülesanne](#task), [Autentimine](#authentication),
[Autoriseerimine](#authorization), [OAuth](#oauth), [Märk](#access-token),
[Õigusulatus](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Viiba süstimine](#prompt-injection), [Tööriista annotatsioon](#tool-annotation),
[Lehekülgede kaupa laadimine](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Manustusvektor](#embedding), [Juured](#roots), [Diskreetimine](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP sild](#mcp-bridge)

## Model Context Protocol (MCP)

Avatud protokoll konteksti vahetamiseks ja võimekuste kasutamiseks
rakenduste ja serverite vahel. MCP standardib kliendi/ja serveri vahelise piiri, mitte
API-t, mida kasutatakse mudeli kutsumiseks. Alusta [sissejuhatusest](./README.md).

## Host

Rakendus, mis koordineerib kasutajaliidest, mudelile juurdepääsu, õigusi
ja MCP kliente. Näiteks võib host olla redaktor. Host otsustab, kas
saata edasi mudeli pakutud tööriistakutse; mudel ise ei ole MCP klient.

## Klient

Protokolli komponent, mille host loob ühe MCP serveriga suhtlemiseks.
Host võib hallata mitut klienti, millest igaüks on seotud eri serveriga.
Vaata nende erinevust [põhimõistetest](../01-CoreConcepts/README.md).

## Server

Kohalik protsess või kaugteenus, mis pakub MCP võimekusi, näiteks tööriistu,
ressursse ja viipasid. Kalkulaatoriserver võib pakkuda `add` tööriista ilma
LLM-i käivitamata. Proovi [esimest serverit](../03-GettingStarted/01-first-server/README.md).

## Suur keelemudel (LLM)

Mudel, mis töötleb ja genereerib keelt. Rakendus võib anda LLM-ile
tööriistade kirjeldused ja paluda sellel pakkuda kutseid. Rakendus juhib endiselt
täitmist ja seda, milliseid tulemusi mudeliga jagatakse.

## Agent

Rakenduse töövoog, mis kasutab mudelit eesmärgi saavutamiseks toimingute valimisel.
Agent võib kasutada MCP tööriistu, kuid MCP ei määra selle kavandamistsüklit ega
anna talle automaatselt tegutsemiseks luba.

## Tööriist

Nimega toiming, mida klient saab kutsuda struktureeritud argumentidega, näiteks
`add(a, b)` või dokumendiotsing. Tööriistadel võib olla kõrvalmõjusid. Sisendskeem
kirjeldab kehtivaid argumente; see ei anna õigust neid täita.

## Ressurss

Andmed, mida server pakub URI kaudu, näiteks dokument või andmebaasi skeem.
Ressursimall kirjeldab parameetritega URI-de rühma. Ressursi URI teadmine
ei anna juurdepääsu selle sisule.

## Viip

Tavapärases tehisintellekti kasutuses mudelile antav sisend või juhised. MCP **viip**
on serveri pakutav korduskasutatav sõnumimall, mille klient saab hankida,
soovi korral koos argumentidega. Viiba hankimine ei kutsu iseenesest mudelit.
Võrdle [tööriistu, ressursse ja viipasid](../04-PracticalImplementation/README.md).

## Kontekst

Teave, mida antakse mudelile või rakendusele ülesande täitmiseks, näiteks
dokumendi väljavõte või tööriista tulemus. Kontekst ei ole automaatselt usaldusväärne
ega tühista õigusi. Tutvu
[selgesõnalise kontekstiga](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Protokollisõnumite edastamise mehhanism. MCP määratleb stdio ja Streamable
HTTP sidumised; mõlemad kannavad edasi samu põhisõnumite tähendusi. Vaata ametlikku
[transpordi ülevaadet](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardne sisend ja standardne väljund, mida kasutatakse sõnumite vahetamiseks
kliendi käivitatud alamprotsessiga. Saada diagnostikalogid standardveaväljundisse, (`stderr`),
mitte protokolli standardväljundisse (`stdout`). Proovi
[stdio õppetundi](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP standardne HTTP-transport. Iga sõnum on HTTP POST MCP
lõpp-punktile; vastus võib olla JSON või päringupõhine SSE voog. See ei
nõua MCP protokolliseanssi. Proovi
[HTTP voogedastust](../03-GettingStarted/06-http-streaming/README.md).

## Serveri saadetud sündmused (SSE)

HTTP vastusevorming sündmuste voogedastuseks serverist. Streamable HTTP
võib kasutada SSE vormingut; see pole sama mis aegunud HTTP+SSE transport.
SSE vastus ei tõesta, et mudel voogedastab genereeritud teksti.

## JSON-RPC

Struktureeritud sõnumivorming päringute, vastuste, vigade ja teavituste jaoks.
MCP kasutab JSON-RPC 2.0-t. Päringul on ID, mille abil saab sellega vastuse siduda;
teavitus ei eelda vastust.

## Skeem

Andmestruktuuri masinloetav kirjeldus. Tööriista sisendskeemides kasutatakse
JSON Schemati argumentide (nt nõutavad atribuudid ja arvutüübid) kirjeldamiseks.
Valideerimine kontrollib struktuuri, mitte seda, kas toiming on autoriseeritud.

## Tarkvaraarenduskomplekt (SDK)

Teek ja selle juurde kuuluvad tööriistad kliendi või serveri rakendamiseks
programmeerimiskeeles. SDK pakettide versioonid ja MCP spetsifikatsiooni redaktsioonid
on eri tähistega. Kontrolli näite sõltuvusi ja toetatavat
protokolli redaktsiooni eraldi jaotisest [Alustamine](../03-GettingStarted/README.md).

## Avastamine

Serveri reklaamitud versioonide ja võimekuste leidmine
`server/discover`. Avastamine ei ole autentimine ning reklaamitud tugi ei tähenda
õigust tööriista kutsuda. Vaata
[serveri avastamist](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Võimekus

Deklaratsioon selle kohta, et klient või server toetab mingit funktsiooni. Kliendid lisavad oma
võimekused igale päringule; serverid reklaamivad enda omi avastamise kaudu.
Valikulise funktsiooni kasutamiseks peab vastav tugi olema olemas mõlemal poolel.
Vaata ametlikku [arhitektuurikirjeldust](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Päringu metaandmed

Päringuga kaasas olev protokolliteave, mis sisaldub päringu `_meta` väljal, sealhulgas selle
versioon ja kliendi võimekused. Streamable HTTP kordab valitud välju ka päistes.
Metaandmed ei tõenda päringu esitaja isikut.

## Tulemuse tüüp

Väli `resultType` mis määrab eduka protokollitulemuse liigi,
näiteks `complete` või `input_required`. JSON-RPC viga on eraldi veateade,
mitte edukas tulemus. Lisateavet leiad
[protokolli funktsioonide õppetunnist](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Olekuta

Iga protokollipäring on iseseisev ega sõltu varasemast
lähtestuskäepigistusest või protokolliseansist. Rakendused võivad siiski olekut
selgesõnaliselt hallata, näiteks volitatud käepidemete abil. Olekuta ei tähenda,
et iga toimingut saab korrata või et selle korduskatse on ohutu.

## Lisateabe küsimine

Võimalus, et server palub vastuse osana kasutajalt lisateavet.
Host kuvab päringu ja kogub heakskiidetud sisendi. Praeguses
protokollis kasutatakse selleks MRTR mustrit, mitte serveri algatatud tagasihelistust.

## Mitme edasi-tagasi päringuga taotlused (MRTR)

Muster, mille korral server tagastab `input_required`, klient hangib
soovitud sisendi ja klient proovib toimingut uuesti sisule vastustega
ning läbipaistmatu päringuolekuga. Uus päring peab siiski olema autoriseeritud.
Vaata ametlikku [MRTR määratlust](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Laiendus

MCP valikuline lisand, mis eeldab selgesõnalist võimekuse tuge.
Laiendused pole automaatselt saadaval kõigis hostides ega serverites.
Näiteks Tasks ja MCP Apps; vaata
[spetsifikatsiooni ülevaadet](https://modelcontextprotocol.io/specification/2026-07-28).

## Ülesanne

Valikulises Tasks laienduses on see pikaajaline toiming, mida tähistab
käepide; klient saab selle abil edenemist kontrollida ja tulemuse hankida.
See pole sama mis tavaline tööriistakutse või õppekava harjutus.
Loe enne laienduse kasutamist [põhimõisteid](../01-CoreConcepts/README.md) .

## Autentimine

Päringu tegija tuvastamine. Näiteks saab mandaadi kontrollimisega kindlaks teha
päringu esitaja isiku. See erineb otsustamisest, milliseid konkreetseid
toiminguid see isik võib teha.

## Autoriseerimine

Otsustamine, millele autentitud päringu esitaja ligi pääseb või mida teha võib. Rakenda seda igale
toimingule ja taotletud ressursile, mitte ainult ühenduse loomisel.
Alusta [MCP turvalisusest](../02-Security/README.md).

## OAuth

Raamistik delegeeritud juurdepääsuks pääsumärkide abil. MCP HTTP
autoriseerimisvoos on MCP server kaitstud ressursiserver ning MCP
klient hangib märgid autoriseerimisserverist. OAuth üksi ei ole kasutaja
sisselogimisprotokoll; OpenID Connect lisab identiteedikihi.
Vaata [MCP autoriseerimist](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [OAuthi harjutust](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Pääsumärk

Mandaat, mis esitatakse kaitstud teenusele. Server peab märgi valideerima,
sealhulgas kontrollima selle väljastajat, sihtauditooriumi, aegumist ja asjakohaseid
õigusi. Ära kunagi logi märke ega edasta ühele teenusele mõeldud märki
otseteena teisele teenusele.

## Õigusulatus

Autoriseerimisvoos küsitav või antav nimetatud õigus.
Õigusulatus piirab juurdepääsu; see ei asenda konkreetse andmestiku või
toimingu kontrollimist. Küsi ainult vajalikke õigusi.

## Tõestusvõti koodivahetuseks (PKCE)

OAuthi kaitsemeede, mis seob autoriseerimiskoodi vahetuse
kliendi loodud saladusega, mida nimetatakse koodikontrollijaks. Autoriseerimispäring saadab
tuletatud väljakutse; märgipäring tõendab kontrollija tundmist.
MCP autoriseerimisel kasutatakse S256 väljakutsemeetodit.

## JSON Web Token (JWT)

Vorming väidete esitamiseks, mida kasutatakse sageli pääsumärkide puhul. Allkirjastatud JWT
pole usaldusväärne pelgalt seetõttu, et seda saab dekodeerida: kontrolli enne vastuvõtmist selle allkirja, väljastajat,
sihtauditooriumi, aegumist ja asjakohaseid õigusi.
Vaata [lihtsat autentimist](../03-GettingStarted/11-simple-auth/README.md).

## Kliendi ID metaandmete dokument (CIMD)

OAuthi kliendi metaandmete dokument, mis hangitakse HTTPS URL-i kaudu, mida kasutatakse kliendi ID-na.
Autoriseerimisserver valideerib dokumendi ja sinna registreeritud ümbersuunamiskohad.
Dokument kirjeldab klienti; see ei anna juurdepääsu andmetele.
Vaata [MCP autoriseerimist](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dünaamiline kliendi registreerimine (DCR)

OAuthi mehhanism kliendi programmiliseks registreerimiseks. DCR on
MCP 2026-07-28 versioonis aegunud; uued integratsioonid peaksid kasutama sobivuse korral kliendi ID metaandmete dokumente
või eelregistreerimist. Näidis
[võrdluseks](../02-Security/samples/cimd-dcr-auth/README.md)
säilitab pärandlahenduse õppimise eesmärgil, mitte uue töö vaikimisi valikuna.

## Viiba süstimine

Usaldamata sisu, mis püüab suunata mudeli või rakenduse kõrvale
sellele mõeldud juhistest. Hangi­tud leht või tööriista tulemus võib sellist
sisu sisaldada. Käsitle välist teksti andmetena ja jõusta õigusi väljaspool mudelit.
Tutvu [turvakontrollidega](../02-Security/mcp-security-controls.md).

## Tööriista annotatsioon

Tööriista metaandmete vihjed, näiteks `readOnlyHint`, `destructiveHint`, või
`idempotentHint`. Vihjed aitavad kliendil kutseid selgitada või käsitleda; need ei ole
turvakontroll ega tõend selle kohta, et tööriist on ohutu.

## Lehekülgede kaupa laadimine

Loendi piiratud osa tagastamine koos kursoriga, mille abil saab pärida järgmise lehe.
See piirab vastuse mahtu ja võimaldab klientidel ülejäänud andmed sihipäraselt hankida.
Proovi [lehekülgjaotust](../04-PracticalImplementation/pagination/README.md).

## Otsinguga täiendatud genereerimine (RAG)

Rakendusmuster, mis otsib asjakohast teavet ja edastab selle
mudelile enne vastuse genereerimist. MCP saab pakkuda otsingutööriistu või andmeid,
kuid see ei määra ega taga RAG-torustiku kvaliteeti.
Tutvu [andmebaasi- ja RAG-laboritega](../11-MCPServerHandsOnLabs/README.md).

## Manustusvektor

Sisu arvuline esitus, mida kasutatakse näiteks sarnasuse
otsinguks. Sarnasus ei tõenda tulemuse õigsust ega sellele juurdepääsu õigust.
Proovi [semantilist otsingut](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Juured

Aegunud MCP-funktsioon asjakohaste failisüsteemi asukohtade kirjeldamiseks.
Juured olid informatiivsed, mitte juurdepääsukontrolli piir. Uue töö puhul edasta
lubatud teed tööriista argumentide, ressursi URI-de või serveri konfiguratsiooni kaudu
ning jõusta juurdepääsukontrolli eraldi.

## Valimivõtt

Aegunud MCP-funktsioon, mille kaudu server sai taotleda kliendilt mudeli
väljundi genereerimist. See ei tähenda, et tavaline mudeli genereerimine oleks aegunud.
Uute serveripoolsete integratsioonide puhul kasuta selgesõnaliselt volitatud mudelipakkuja
API-t; vaata [otse genereerimine teenusepakkuja kaudu](../05-AdvancedTopics/mcp-sampling/README.md).
Ametlik [aegunud funktsioonide register](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
eristab aegunud funktsioone eemaldatud funktsioonidest.

## Foundry tööriistakomplekt

Microsoft Foundry Toolkit Visual Studio Code'i jaoks: laiendus agentide, mudelite
ja MCP-serverite loomiseks
ning testimiseks redaktoris. See on arendustööriist, mitte MCP lõpp-punkt, kuigi see saab luua lähtekoodi põhja
jaoks [Foundry Toolbox](#foundry-toolbox). See ei ole [MCP-sild](#mcp-bridge).
Proovi [Foundry Toolkiti õppetundi](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
või loe [Learn ülevaadet](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Hallatav MCP lõpp-punkt Microsoft Foundry projektis. See annab agentidele ühe
lõpp-punkti paljude tööriistade jaoks, näiteks MCP-serverid, OpenAPI, A2A ja veebiotsing,
ning vajab Azure'i (tasulisi ressursse). Tööriist, millele on märgitud `require_approval=always`
ei blokeeri `tools/call`; agendi kood peab kõigepealt kasutajalt küsima.
Ühilduvust MCP versiooniga 2026-07-28 pole testitud
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Võrdle [Foundry tööriistakomplekti](#foundry-toolkit) ja [MCP-silda](#mcp-bridge), või
loe [Toolboxi ülevaadet](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-sild

Sellel kursusel pakub hosti kood Foundry agendile MCP-serveri tööriistu
funktsioonitööriistadena. Host kontrollib lubatud loendit, küsib iga
väljakutse jaoks sinu heakskiitu, käivitab selle MCP-kliendiga ja tagastab tulemuse. See on kursusel kasutatav
lahendusmuster, mitte Microsofti toode, ning erineb
[Foundry Toolboxist](#foundry-toolbox) ja [Foundry Toolkitist](#foundry-toolkit).
Vaata [õppetundi 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ja [Foundry funktsioonide väljakutsumist](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Jätka õppimist

Naase [viieetapilise õpitee juurde](../study_guide.md#five-stage-learning-path)
või [põhimõistete juurde](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->