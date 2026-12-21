# Atvejo analizė: publikavimas socialiniuose tinkluose naudojant agentą su nuotoliniu MCP serveriu

> **Atsakomybės apribojimas:** Socialiniuose tinkluose gali publikuoti įvairios paslaugos ir atvirojo kodo projektai, o komanda taip pat galėtų tiesiogiai integruoti kiekvieno tinklo API. Toliau pateiktas scenarijus – išsamus pavyzdys, kaip galima suprojektuoti ir naudoti **nuotolinį MCP serverį, galintį atlikti įrašymo veiksmus** . Publora yra komercinė paslauga, turinti nemokamą planą; čia aprašyti principai tinka bet kuriam MCP serveriui, kuris naudotojo vardu atlieka negrįžtamus veiksmus.

## Apžvalga

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Trukmė:** 20–40 minučių, neįskaitant paskyros nustatymo.
Užbaikite [dokumentacijos atvejo analizę](./docs-mcp/README.md) ir peržiūrėkite
[saugumo](../02-Security/README.md)aspektus. Tai teorinė užduotis; jai
nereikia Publora paskyros ar prieigos prie socialinio tinklo.

Įrankis, galintis *atlikti įrašymo veiksmus,* keičia duomenis arba atlieka išorinį veiksmą. Juodraštis
nėra tas pats, kas serverio užtikrinamas patvirtinimo barjeras. *Idempotentiškumas* reiškia, kad pakartojus
tą pačią užklausą, pagal dokumentuotą sutartį numatytas poveikis pasireiškia tik vieną kartą.
OAuth – tai būdas naudotojui suteikti programai ribotą prieigą, ne
atskleidžiant slaptažodžio. PKCE („Proof Key for Code Exchange“) padeda apsaugoti OAuth
autorizacijos kodą nuo perėmimo.

## Mokymosi tikslai

- Atskirti juodraštį nuo serverio užtikrinamo patvirtinimo barjero.
- Nustatyti, koks elgesys yra saugus, kai publikavimo užklausos rezultatas neaiškus.

Toliau nurodytos produkto galimybės aprašytos tiekėjo
[README faile, versijoje baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Šaltinio momentinė kopija ir priglobta paslauga skiriasi. Čia nepatikrinta priglobto protokolo, publikavimo,
pakartotinių bandymų ir testavimo elgsena; taip pat nepatvirtinta, kad kuri nors
versija atitinka MCP 2026-07-28 specifikaciją.

Agentas gali parengti įrašą keliems tinklams, kurių kiekvienas turi savo API ir
medijos taisykles. Publikavimo įrankis gali atlikti kitą veiksmą, tačiau neteisingas iškvietimas
gali paviešinti turinį. Šioje atvejo analizėje dėmesys skiriamas šio įrašymo veiksmo apsaugos priemonėms.

## Scenarijus

Nedidelė ryšių su kūrėjais komanda rengia įrašus agento aplinkoje („Claude“, „VS Code“, „Cursor“ – klientas nesvarbus). Komanda nori, kad agentas galėtų:

- matyti, kurias socialinių tinklų paskyras komanda yra prijungusi,
- parengti įrašą ir palikti jį kaip juodraštį, kad žmogus jį patvirtintų,
- pridėti vaizdą,
- suplanuoti jo publikavimą keliuose tinkluose pasirinktu laiku
- ir vėliau pateikti jo veiksmingumo ataskaitą.

Svarbiausia, kad komanda nori, jog agentas *negalėtų* netyčia publikuoti, kol dar vyksta bandymai.

## Naudojami įrankiai

- [„Publora MCP Server“](https://github.com/publora/mcp-server) — tiekėjas
  dokumentuoja priglobtą „Streamable HTTP“ paslaugą su publikavimo, planavimo,
  medijos ir paskyrų įrankiais. Dabartiniame README nurodoma, kad „LinkedIn“ analitika
  pasiekiama per jo REST API, **o ne** per priglobtą MCP. Registro įrašai ir
  įrankių pavadinimai neįrodo atitikties protokolui ar saugios autorizacijos.

## Konceptuali darbo eiga

Toliau pateikta seka aprašo numatytą darbo eigą, o ne patikrintą priglobtos paslaugos
vykdymą. Prieš pasikliaudami bet kuria operacija patikrinkite dabartines įrankių schemas ir leidimus.
Šios pamokos metu neprijunkite paskyros ir nepublikuokite įrašo.

1. **Prijunkite serverį.** Tiekėjas dokumentuoja naršyklėje atliekamą prisijungimą palaikomiems
   OAuth klientams, o kitoms aplinkoms – API raktus. Darbas be grafinės aplinkos savaime
   nereiškia, kad OAuth nepalaikomas. Patikrinkite faktines kliento ir
   serverio galimybes; nelaikykite prisijungimo duomenų įrašytoje konfigūracijoje.
2. **Išvardykite prijungtas paskyras.** Agentas iškviečia `list_connections` ir gauna prijungtas paskyras su jų identifikatoriais.
3. **Parenkite juodraštį.** Agentas iškviečia `create_post` *nenurodydamas* suplanuoto laiko. Įrašas išsaugomas kaip juodraštis – niekas nepaskelbiama.
4. **Pridėkite mediją.** To paties iškvietimo metu pateikiami vieši vaizdų URL; serveris juos atsisiunčia ir patikrina.
5. **Suplanuokite.** Žmogui patvirtinus, `update_post` nustatoma būsena „suplanuota“ ir ISO 8601 formato laikas.
6. **Įvertinkite.** Išsiaiškinkite, kokie statistikos įrankiai pasiekiami jūsų tinklui.
   Tiekėjas dokumentuoja `post_stats` palaikomoms „Mastodon“ ir „Bluesky“ paskyroms;
   „LinkedIn“ analitikai naudokite jo REST API dokumentaciją, o ne manykite,
   kad senesnis `linkedin_post_stats` MCP įrankis vis dar veikia priglobtoje paslaugoje.

## Užklausos pavyzdys

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## „Mermaid“ srautų diagrama

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Techninis įgyvendinimas

Toliau pateiktos pamokos – projektavimo reikalavimai, kuriuos reikia įvertinti integruojant, galinčioje
atlikti įrašymo veiksmus; tai nėra teiginiai, kad neįvykdyta tiekėjo elgsena buvo patikrinta.

### Atviras galimybių aptikimas, autentifikuotas vykdymas

Įgyvendinant schemas galima pateikti viešai, o vykdymui reikalauti autorizacijos,
arba apsaugoti ir schemas, ir vykdymą. Nemanykite, kad Publora leidžia
anoniminę prieigą prie `tools/list`: paskelbtoje šaltinio momentinėje kopijoje prieš apdorojant
MCP užklausas
([šaltinį](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Dabartinį protokolą atitinkančiame įgyvendinime naudokite kiekvienos užklausos metaduomenis ir
`server/discover`, o ne `initialize` rankos paspaudimą. OAuth apsaugotoms operacijoms vadovaukitės dabartinės specifikacijos
reikalavimais dėl `401` iššūkio, apsaugoto ištekliaus metaduomenų
ir autorizacijos serverio aptikimo. Atviras galimybių aptikimas yra diegimo
pasirinkimas, o ne leidimas iškviesti įrankį.

### Registracija: dinaminė kliento registracija ir kuo ji pakeičiama

Tiekėjas dokumentuoja prisijungimą per naršyklę naudojant OAuth, tačiau čia nepatikrinti priglobtos paslaugos metaduomenys, PKCE,
atnaujinimo žetonų elgsena ir registracijos mechanizmai.
Prieš pasirinkdami registracijos eigą patikrinkite faktinius apsaugoto ištekliaus metaduomenis ir susijusį
autorizacijos serverį.

Dinaminė kliento registracija (DCR) leidžia klientui užsiregistruoti autorizacijos
serveryje. MCP 2026-07-28 specifikacijoje ją laikykite pasenusiu suderinamumo mechanizmu.
Rekomenduojama alternatyva – kliento ID metaduomenų dokumentas (CIMD): klientas
pateikia savo metaduomenis HTTPS URL adresu, kuris naudojamas kaip jo `client_id`. Taip pat palaikoma išankstinė registracija.
Klientai tikrina autorizacijos atsakymo išdavėją, naudoja PKCE
ir prašo žetonų numatytam ištekliui. Prieš manydami, kad serveris palaiko CIMD,
patikrinkite patį serverį.

### Įrankių anotacijos – ne puošmena

Savo įgyvendinime įrankiams nurodykite prasmingus pavadinimus ir taikytinas užuominas:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, ir `openWorldHint`.

klientai, pateikdami patvirtinimo pasirinkimus, gali atsižvelgti į šias užuominas. Jos yra
nepatikimos užuominos, o ne autorizacija ar patvirtinimo užtikrinimas; serveris privalo užtikrinti
savo taisyklių laikymąsi. Patikrinkite kiekvieno jungčių katalogo dabartinius peržiūros reikalavimus,
o ne manykite, kad visur taikoma viena politika.

### Pasirūpinkite, kad identifikatorių nebūtų galima išgalvoti

Kopijuokite platformos identifikatorius iš `list_connections` , o ne spėliokite.
Savo serveryje prieš keičiant ar publikuojant įrašą patikrinkite šių identifikatorių galiojimą ir nuosavybę.
Tiekėjo atliekamo atmetimo elgsena čia nebuvo patikrinta.

Atmeskite nežinomus ar neautorizuotus identifikatorius, užuot veikę pagal spėjamą reikšmę.

### Nutraukite veiksmą prieš publikavimą ir pateikite aiškų pranešimą

Kai kuriems tinklams reikalinga medija. Prieš planuodami patikrinkite konkrečios platformos reikalavimus
ir pateikite klaidą, kurioje nurodytas trūkstamas reikalavimas.

Pavyzdžiui, „Instagram“ reikia medijos – pridėkite vaizdą arba vaizdo įrašą“ yra aiškiau
nei bendro pobūdžio `400` klaidos pranešimas.

### Užtikrinkite saugų pakartotinį bandymą

Nemanykite, kad `create_post` arba `update_post` priima ar užtikrina
idempotentiškumo rakto naudojimą: jų elgsena priglobtoje paslaugoje nebuvo patikrinta. Išsiaiškinkite dabartines
schemas ir perskaitykite teikėjo pakartotinių bandymų sutartį. Jei dėl skirtajam laikui pasibaigusio laukimo neaišku, ar įrašas buvo publikuotas,
prieš kartodami užklausą patikrinkite esamą įrašą, užuot kūrę
dar vieną.

Jei valdote serverį, priimkite idempotentiškumo raktą, susiekite jį su iškvietėju ir
užklausa, atmeskite prieštaringą pakartotinį naudojimą ir identiškų
pakartotinių užklausų atveju grąžinkite įrašytą rezultatą. Prieš pasikliaudami šia garantija, išbandykite pasikartojančias ir lygiagrečias užklausas naudodami įterptą publikavimo
teikėją.

### Suteikite galimybę testuoti nieko nepublikuojant

Testuodami įrašymo veiksmus naudokite tiekėjo dokumentuotą smėliadėžę arba įterptą publikavimo
komponentą. Sugalvota paskirties vietos eilutė nėra saugumo riba; nemanykite, kad ji
neleidžia publikuoti.

Jei valdote serverį, testavimo prisijungimo duomenis ir paskirties vietas atskirkite nuo
gamybinės aplinkos, patikrinkite patvirtinimo ir pasikartojančių užklausų tvarkymą bei patvirtinkite, kad
publikavimo komponentas negavo užklausos, skirtos tikrai paskyrai. Nevykdykite keitimų veiksmų bandymų vien tam,
kad išsiaiškintumėte, ar egzistuoja nedokumentuota neveikimo funkcija.

## Praktika ir patikra

Remdamiesi pirmiau pateiktu scenarijumi, parenkite trijų žingsnių pasiūlymą: parodyti juodraštį ir
paskirties vietą žmogui, užfiksuoti patvirtinimą, o tada suplanuoti patvirtinto turinio publikavimą.
Tarkime, kad planavimo iškvietimas baigiasi dėl skirtojo laiko. Aklai nesiųskite antros užklausos:
pirmiausia patikrinkite esamą įrašą ir teikėjo pakartotinių bandymų sutartį. Vien užklausa
neužtikrina patvirtinimo; jį privalo užtikrinti politikos sluoksnis arba atskiri prisijungimo duomenys.
—

Jei nepavyksta tik skaitymo galimybių aptikimo užklausa, patikrinkite teikėjo autentifikavimo ir
protokolo dokumentaciją. Netikrinkite leidimų bandydami publikuoti tikroje
paskyroje. Jei nėra dokumentuotos smėliadėžės, atlikite šią užduotį tik teoriškai.

## Santrauka

- Publikavimo veiksmas buvo perkeltas iš naršyklės į tą patį pokalbį, kuriame kuriamas turinys, o įprotis pirmiausia parengti juodraštį leidžia žmogui dalyvauti procese. Svarbu tiksliai įvardyti, ką tai reiškia: juodraštis yra susitarimas, o ne saugumo barjeras. Tie patys prisijungimo duomenys gali būti naudojami planuoti ar publikuoti, todėl norintiems tikro patvirtinimo barjero reikia jį užtikrinti už įrankių sąsajos ribų – naudojant atskirus prisijungimo duomenis arba prieš serverį įterptą politikos sluoksnį.
- Skirtingų tinklų ypatumai – medijos reikalavimai, gijos, atsakymų valdikliai – apdorojami vieną kartą serveryje, o ne kiekviename su juo sąveikaujančiame agente.
- Tiekėjas dokumentuoja integracijas su keliais klientais. Ar konkreti
  integracija palaiko dabartinio protokolo galimybių aptikimą arba CIMD, reikia
  patikrinti atskirai; nė vienas iš šių dalykų čia nebuvo patikrintas.

## Nuorodos

- [„Publora MCP Server“ (šaltinio kodas)](https://github.com/publora/mcp-server)
- [„Publora“ API ir MCP dokumentacija](https://docs.publora.com)
- [MCP registro įrašas: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP specifikacija – autorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP specifikacija – įrankiai ir anotacijos](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Kas toliau

- Ankstesnė pasirenkama atvejo analizė: [API valdymas](./apimsample.md)
- Grįžti į: [Atvejų analizės](./README.md)
- Po atvejų analizės: [Išplėstinės temos](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->