# Pagrindinės MCP sąvokos: pagrindinės programos, klientai ir serveriai

**Ankstesnė:** [Įvadas į MCP](../00-Introduction/README.md) ·
**Kita:** [2026-07-28 pataisa](./mcp-2026-07-28.md)

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Pagrindinės MCP sąvokos](../../../translated_images/lt/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Pasirinkite pirmiau pateiktą vaizdą, kad peržiūrėtumėte pasirenkamą pamokos vaizdo įrašą. Jame gali būti rodoma
ankstesnė protokolo pataisa; ši pamoka skirta dabartiniam užklausų modeliui.

„ [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
suteikia standartinį būdą programoms prisijungti prie išorinių įrankių ir
duomenų. Didelis kalbos modelis ( (LLM) ) gali pasiūlyti naudoti įrankį, tačiau
programa nusprendžia, ar siųsti užklausą ir kokia informacija dalytis.

**Būtina perskaityti:** Perskaitykite [įvadą](../00-Introduction/README.md). Nereikia
programavimo aplinkos, paskyros ar ankstesnės MCP naudojimo patirties, kad galėtumėte atlikti
konceptualią užduotį.

**Numatoma trukmė:** 20–40 minučių, neskaičiuojant parengimo ir atsisiuntimų. Perskaitykite
architektūrą, serverio primityvus, informacijos srautą ir pagrindines išvadas, tada
atlikite užduotį. Protokolo išsami informacija ir konkrečioms kalboms skirtas kodas yra
pasirenkama informacinė medžiaga; grįžkite prie jos po pirmosios pamokos apie serverį.

## Svarbiausios sąvokos

- **Protokolas:** sutartos pranešimų mainų taisyklės.
- **Pagrindinė programa:** jūsų naudojama programa. Jos **klientas** siunčia MCP pranešimus
  **serveriui**, — programai, teikiančiai galimybes.
- **Perdavimo būdas:** kaip keliauja pranešimai. Standartinė įvestis/ir išvestis ((stdio)) sujungia
  vietinius procesus; „Streamable HTTP“ siunčia pranešimus HTTP protokolu.
- **JSON-RPC:** JSON formatu užrašytų užklausų ir atsakymų formatas. „
  **Schema** apibrėžia duomenų, pavyzdžiui, įrankio įvesties, struktūrą ir apribojimus.
- **Galimybė:** palaikoma funkcija. **Aptikimas** leidžia klientui sužinoti, ką palaiko
  serveris; **URI** yra ištekliaus identifikatorius.
- **Kelių užklausų ciklo užklausa (MRTR):** — užklausa, į kurią serveris grąžina rezultatą, kad reikia
  įvesties, o klientas gali pakartoti užklausą su prašoma įvestimi.

## Pagrindiniai mokymosi tikslai

Baigę šią pamoką galėsite:

- Suprasti MCP kliento ir serverio architektūrą.
- Nustatyti pagrindinių programų, klientų ir serverių vaidmenis bei atsakomybes.
- Išanalizuoti pagrindines funkcijas, dėl kurių MCP yra lankstus integracijos sluoksnis.
- Sužinoti, kaip MCP ekosistemoje perduodama informacija.
- Apibūdinti saugią įrankio užklausą ir pasitikrinti žinias pagal pavyzdį.

## Išsamesnė MCP architektūros apžvalga

MCP ekosistema pagrįsta kliento ir serverio modeliu. Ši modulinė struktūra leidžia DI programoms efektyviai sąveikauti su įrankiais, duomenų bazėmis, API ir kontekstiniais ištekliais. Išskaidykime šią architektūrą į pagrindinius komponentus.

MCP pagrindas – kliento ir serverio architektūra, kurioje pagrindinė programa gali prisijungti prie kelių serverių:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP pagrindinės programos**: Tokios programos kaip VSCode, Claude Desktop, IDE arba DI įrankiai, norintys pasiekti duomenis per MCP
- **MCP klientai**: Protokolo komponentai, palaikantys vieną loginį ryšį
  su serveriu; MCP `2026-07-28` užklausos nepriklauso nuo vieno nuolatinio
  ryšio ar seanso
- **MCP serveriai**: Nedidelės programos, kurių kiekviena per standartizuotą Model Context Protocol teikia konkrečias galimybes
- **Vietiniai duomenų šaltiniai**: Jūsų kompiuteryje esantys failai, duomenų bazės ir paslaugos, prie kurių MCP serveriai gali saugiai prisijungti
- **Nuotolinės paslaugos**: Išorinės sistemos, pasiekiamos internetu ir prie kurių MCP serveriai gali prisijungti per API.

MCP specifikacija yra tobulėjantis standartas, kurio versijos žymimos pagal datą
(MMMM-MM-DD formatu). Dabartinė stabili protokolo versija yra **2026-07-28**
(patikrinta 2026 m. gruodžio 3 d.). Žr.
[2026-07-28 protokolo specifikaciją](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Dabartinis leidimas:** MCP `2026-07-28` užtikrina protokolo veikimą be būsenos perdavimo
> lygmenyje, pašalindamas `initialize` rankos paspaudimą ir protokolo lygmens
> seansų ID. Jis taip pat formalizuoja „Extensions“ sistemą ir nebenaudoja
> „Roots“, „Sampling“ ir „Logging“ funkcijų, vietoj jų siūlydamas naujesnius šablonus. Žr.
> [Kas pasikeitė MCP: 2026-07-28 specifikacija](./mcp-2026-07-28.md)
> paaiškinimą ir perkėlimo gaires. Toliau pateikti pasirenkami kodo pavyzdžiai
> skirti `2026-07-28`; leidimo pamokoje istorinis palyginimas pažymėtas.

### 1. Pagrindinės programos

Model Context Protocol ((MCP)), **pagrindinės programos** yra DI programos, veikiančios kaip pagrindinė sąsaja, per kurią naudotojai sąveikauja su protokolu. Jos koordinuoja kelis MCP serverius naudodamos atskirus klientus — po vieną loginį kliento ryšį kiekvienam serveriui. Pagrindinių programų pavyzdžiai:

- **DI programos**: Claude Desktop, Visual Studio Code, Claude Code
- **Kūrimo aplinkos**: IDE ir kodo rengyklės su MCP integracija  
- **Individualios programos**: Specialiai sukurtos DI agentų ir įrankių programos

**Pagrindinės programos** yra programos, koordinuojančios DI modelių sąveiką. Jos:

- **Koordinuoja DI modelius**: Vykdo LLM arba su jais sąveikauja, kad generuotų atsakymus ir koordinuotų DI darbo eigas
- **Tvarko ryšius su klientais**: Sukuria ir tvarko po vieną MCP klientą kiekvienam MCP
  serveriui, kurį naudoja pagrindinė programa
- **Valdo naudotojo sąsają**: Tvarko pokalbio eigą, naudotojų sąveiką ir atsakymų pateikimą  
- **Užtikrina saugumą**: Valdo teises, saugos apribojimus ir autentifikavimą
- **Tvarko naudotojo sutikimą**: Tvarko naudotojo leidimą dalytis duomenimis ir vykdyti įrankius

### 2. Klientai

**Klientai** yra protokolo komponentai, kuriuos pagrindinė programa sukuria konkretiems MCP
serveriams. Tai loginis vienas su vienu ryšys, o ne reikalavimas palaikyti
nuolatinį tinklo ryšį. MCP `2026-07-28`kiekviena užklausa yra
savarankiška ir gali būti apdorojama bet kurio serverio egzemplioriaus.

**Klientai** yra jungiamieji komponentai pagrindinėje programoje. Jie:

- **Protokolo ryšys**: Siunčia JSON-RPC 2.0 užklausas, pavyzdžiui, `tools/call`, `resources/read`, ir `prompts/get`; naudotojo pokalbio pranešimas pats savaime nėra MCP užklausa
- **Galimybių aptikimas**: Naudoja `server/discover` serverio palaikomoms
  protokolo versijoms, galimybėms ir plėtiniams sužinoti
- **Įrankių vykdymas**: Siunčia pagrindinės programos patvirtintus įrankių iškvietimus ir grąžina rezultatus pagrindinei programai
- **Atnaujinimai realiuoju laiku**: Pasirenka gauti palaikomus pranešimus apie pakeitimus naudodami `subscriptions/listen`
- **Atsakymų apdorojimas**: Iškoduoja protokolo rezultatus; pagrindinė programa sprendžia, kas pasiekia modelį ir naudotojo sąsają

### 3. Serveriai

**Serveriai** yra programos, teikiančios kontekstą, įrankius ir galimybes MCP klientams. Jie gali veikti vietoje (tame pačiame kompiuteryje kaip pagrindinė programa) arba nuotoliniu būdu (išorinėse platformose), apdoroti klientų užklausas ir pateikti struktūruotus atsakymus. Serveriai teikia konkrečias funkcijas naudodami standartizuotą Model Context Protocol.

**Serveriai** yra paslaugos, teikiančios kontekstą ir galimybes. Jos:

- **Funkcijų registravimas**: Registruoja ir pateikia prieinamus primityvus (išteklius, užklausų šablonus ir įrankius) klientams
- **Užklausų apdorojimas**: Gauna ir vykdo įrankių iškvietimus, išteklių užklausas ir užklausų šablonų užklausas iš klientų
- **Konteksto teikimas**: Teikia kontekstinę informaciją ir duomenis, kurie pagerina modelių atsakymus
- **Būsenos valdymas**: Palaiko programos būseną naudodamas aiškius identifikatorius, perduodamus
  užklausose, kai to reikia; MCP `2026-07-28` protokolo lygmeniu seansų neturi
- **Pranešimai realiuoju laiku**: Siunčia pranešimus apie pakeitimus tik tiems klientams, kurie pasirinko juos gauti per `subscriptions/listen`; su užklausa susijusi eiga toliau pateikiama pradinės užklausos atsakymų sraute

Serverius gali kurti bet kas, norintis papildyti modelių galimybes specializuotomis funkcijomis; jie palaiko ir vietinio, ir nuotolinio diegimo scenarijus.

### 4. Serverių primityvai

Model Context Protocol ((MCP)) serveriai teikia tris pagrindinius **primityvus** — pamatinius elementus, skirtus turiningai klientų, pagrindinių programų ir kalbos modelių sąveikai. Šie primityvai apibrėžia, kokio tipo kontekstinė informacija ir veiksmai pasiekiami per protokolą.

MCP serveriai gali teikti bet kokį šių trijų pagrindinių primityvų derinį:

#### Ištekliai

**Ištekliai** yra duomenų šaltiniai, teikiantys DI programoms kontekstinę informaciją. Tai statinis arba dinaminis turinys, galintis padėti modeliui geriau suprasti informaciją ir priimti sprendimus:

- **Kontekstiniai duomenys**: Struktūruota informacija ir kontekstas, skirtas DI modeliui
- **Žinių bazės**: Dokumentų saugyklos, straipsniai, vadovai ir moksliniai darbai
- **Vietiniai duomenų šaltiniai**: Failai, duomenų bazės ir vietinio kompiuterio sistemos informacija  
- **Išoriniai duomenys**: API atsakymai, žiniatinklio paslaugos ir nuotolinių sistemų duomenys
- **Dinaminis turinys**: Realaus laiko duomenys, atnaujinami atsižvelgiant į išorines sąlygas

Ištekliai identifikuojami URI ir aptinkami naudojant `resources/list` bei gaunami naudojant `resources/read` metodus:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Šie URI yra iliustraciniai identifikatoriai, o ne prašymai pasiekti tas sistemas.
Parametrizuoti ištekliai pateikiami per `resources/templates/list`.
Pagrindinė programa pasirenka, kurį ištekliaus turinį įtraukti į modelio kontekstą.

#### Užklausų šablonai

**Užklausų šablonai** yra daugkartinio naudojimo šablonai, padedantys struktūruoti sąveiką su kalbos modeliais. Jie apibrėžia standartizuotus sąveikos šablonus ir paruoštas darbo eigas:

- **Šablonais pagrįsta sąveika**: Iš anksto paruošti pranešimai ir pokalbio pradžios tekstai
- **Darbo eigos šablonai**: Standartizuoti įprastų užduočių ir sąveikų veiksmų sekų šablonai
- **Kelių pavyzdžių mokymas**: Pavyzdžiais pagrįsti modelio instrukcijų šablonai
- **Pagrindinės programos parenkamos instrukcijos**: Šablonai, kuriuos pagrindinė programa gali įtraukti į modelio kontekstą; serveris jais negali pakeisti pagrindinės programos sistemos instrukcijų
- **Dinaminiai šablonai**: Parametrizuoti užklausų šablonai, pritaikomi konkrečiam kontekstui

Užklausų šablonuose palaikomas kintamųjų pakeitimas; juos galima aptikti per `prompts/list` ir gauti naudojant `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Tai iliustracinis šablono tekstas, o ne MCP perdavimo pranešimas ar privaloma
interpoliavimo sintaksė. Argumentų pakeitimą įgyvendina serveris; naudotojas
paprastai pasirenka užklausos šabloną per pagrindinę programą.

#### Įrankiai

**Įrankiai** yra vykdomosios funkcijos, kurias modelis gali pasiūlyti naudoti. Pagrindinė programa patikrina politiką ir sutikimą, tada jos MCP klientas išsiunčia iškvietimą serveriui. Įrankiai yra MCP ekosistemos „veiksmažodžiai“:

- **Vykdomosios funkcijos**: Atskiri veiksmai su konkrečiais parametrais, kuriuos gali iškviesti modeliai
- **Integracija su išorinėmis sistemomis**: API iškvietimai, duomenų bazių užklausos, failų operacijos, skaičiavimai
- **Unikalus identifikatorius**: Kiekvienas įrankis turi atskirą pavadinimą, aprašą ir parametrų schemą
- **Struktūruota įvestis //išvestis**: Įrankiai priima patvirtintus parametrus ir grąžina struktūruotus, tipizuotus atsakymus
- **Veiksmų galimybės**: Leidžia modeliams atlikti veiksmus realiame pasaulyje ir gauti naujausius duomenis

Įrankiai apibrėžiami naudojant JSON Schema, kuri patvirtina parametrus; jie aptinkami per `tools/list` ir vykdomi naudojant `tools/call`. Įrankiai taip pat gali turėti **piktogramas** kaip papildomus metaduomenis, pagerinančius pateikimą naudotojo sąsajoje.

**Įrankių anotacijos**: Įrankiai palaiko elgsenos anotacijas (pvz., `readOnlyHint`, `destructiveHint`) apibūdinančias numatomą elgseną. Tai nepatikimos užuominos, o ne leidimai ar saugumo įrodymai.

Šis konceptualus įrankio apibrėžimas yra protokolo duomenys, o ne SDK registravimo iškvietimas:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Serveris patvirtina argumentus ir, jei argumentų nėra, taiko numatytąsias reikšmes pagal savo
įgyvendinimą; JSON Schema `default` anotacija reikšmių nenustato.
Pritaikydami MCP įrankius modelio teikėjui, išsaugokite visą
`inputSchema`, įskaitant `$defs`, nuorodas ir sudėties raktažodžius. Ne
atkurkite jos vien iš `properties` ir `required`duomenų. Jei teikėjas
nepalaiko kurios nors schemos funkcijos, nurodykite šį apribojimą, o ne tyliai pašalinkite
apribojimus. Serverio pusėje tikrinkite duomenis net jei juos tikrina ir pagrindinė programa.
Žr. galutines [įrankių schemų taisykles](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Kliento primityvai

Model Context Protocol ((MCP)), **klientai** gali teikti primityvus, leidžiančius serveriams prašyti pagrindinės programos papildomų galimybių. Šie kliento pusės primityvai leidžia kurti turtingesnes, interaktyvesnes serverių realizacijas, galinčias naudotis DI modelių galimybėmis ir naudotojų sąveika.

### Atranka

> **MCP nebenaudojama funkcija `2026-07-28`:** Atranka vis dar prieinama dėl
> suderinamumo, tačiau naujose realizacijose reikėtų tiesiogiai integruotis su LLM
> teikėjo API. Ši funkcija gali būti pašalinta pirmojoje specifikacijos pataisoje,
> išleistoje 2027 m. liepos 28 d. arba vėliau. Žr.
> [Kas pasikeitė MCP: 2026-07-28 specifikacija](./mcp-2026-07-28.md).

**Atranka** leidžia serveriams prašyti kalbos modelio užbaigimų iš kliento DI programos. Šis primityvas leidžia serveriams naudotis LLM galimybėmis neįtraukiant savo modelio priklausomybių:

- **Nuo modelio nepriklausanti prieiga**: Serveriai gali prašyti užbaigimų neįtraukdami LLM SDK ir nevaldydami prieigos prie modelio
- **Su užklausa susietas DI**: Serveris gali prašyti užbaigimo apdorodamas palaikomą kliento užklausą, jei tai leidžia pagrindinės programos politika
- **Rekursinė LLM sąveika**: Palaiko sudėtingus scenarijus, kai serveriams apdorojant reikia DI pagalbos
- **Dinaminio turinio generavimas**: Leidžia serveriams kurti kontekstinius atsakymus naudojant pagrindinės programos modelį
- **Įrankių iškvietimų palaikymas**: Serveriai gali įtraukti `tools` ir `toolChoice` parametrus, kad atrankos metu kliento modelis galėtų iškviesti įrankius

Šioje pataisoje suderinamumo tikslais į atrankos užklausą įtraukiamas `sampling/createMessage` į
pranešimą `InputRequiredResult`; tai nėra nepriklausomas serverio ir kliento RPC iškvietimas.

### Šaknys

> **MCP nebenaudojama funkcija `2026-07-28`:** Šaknys vis dar prieinamos dėl
> suderinamumo, tačiau naujose realizacijose katalogus ar failus reikėtų perduoti per
> įrankių parametrų, išteklių URI ar serverio konfigūracijos. Šakniniai katalogai gali būti
> pašalinti pirmojoje specifikacijos redakcijoje, išleistoje 2027 m. liepos
> 28 d. arba vėliau. Žr.
> [Kas pasikeitė MCP: 2026-07-28 specifikacija](./mcp-2026-07-28.md).

**Šakniniai katalogai** suteikia standartizuotą būdą klientams nurodyti failų sistemos
vietas, kurios aktualios serveriams:

- **Failų sistemos nuorodos**: Nurodo su užklausa susijusius katalogus ir failus
- **Atskira autorizacija**: Nesuteikia prieigos ir nenustato saugumo ribos
- **Kiekvienos užklausos galimybė**: Klientai praneša apie šakninių katalogų palaikymą užklausos metaduomenyse
- **Identifikavimas pagal URI**: Šakniniai katalogai naudoja `file://` URI pasiekiamiems katalogams ir failams nurodyti

MCP `2026-07-28`serveris paprašo šakninių katalogų `roots/list` per
`InputRequiredResult` apdorodamas palaikomą kliento užklausą. Klientas
grąžina šakninius katalogus, kai pakartotinai pateikia pradinę užklausą.

### Informacijos užklausa

**Informacijos užklausa** leidžia serveriams per kliento sąsają paprašyti naudotojų papildomos informacijos arba patvirtinimo:

- **Naudotojo įvesties užklausos**: Prireikus serveriai gali paprašyti papildomos informacijos, kad galėtų vykdyti įrankį
- **Patvirtinimo dialogai**: Prašoma naudotojo patvirtinti jautrias arba reikšmingas operacijas
- **Interaktyvios darbo eigos**: Leidžia serveriams kurti nuoseklias naudotojo sąveikas
- **Dinaminis parametrų rinkimas**: Vykdant įrankį surenkami trūkstami arba pasirenkami parametrai

Informacijos užklausoje naudojamas metodas `elicitation/create` užklausoje
`InputRequiredResult` naudotojo įvesčiai per kliento sąsają surinkti.
Prieglobos programa turi nurodyti atitinkamą informacijos užklausos galimybę. Ji gali atsisakyti
arba atšaukti užklausą, o serveris neturi manyti, kad ji bus pakartota. Formos tipo informacijos užklausoje
negalima rinkti slaptažodžių, prieigos raktų ar kitų slaptų prisijungimo duomenų.

**Informacijos užklausa URL režimu**: Serveriai gali paprašyti atlikti žiniatinklio veiksmą už MCP ribų.
Prieglobos programa pateikia paskirties vietą naudotojui peržiūrėti; šio veiksmo užbaigimas
savaime nesuteikia leidimo atlikti nesusijusio veiksmo įrankiu. Šioje
redakcijoje klientas sužino rezultatą pakartotinai pateikęs pradinę užklausą, o ne
per `notifications/elicitation/complete`.

### Registravimas

> **MCP nebenaudojama `2026-07-28`:** Registravimas tebepalaikomas
> suderinamumo sumetimais, tačiau naujuose įgyvendinimuose reikėtų naudoti `stderr` su stdio ir
> OpenTelemetry struktūrizuotam stebimumui užtikrinti. Registravimas gali būti pašalintas
> pirmojoje specifikacijos redakcijoje, išleistoje 2027 m. liepos 28 d. arba vėliau. Žr.
> [Kas pasikeitė MCP: 2026-07-28 specifikacija](./mcp-2026-07-28.md).

**Registravimas** leidžia serveriams siųsti klientams struktūrizuotus žurnalo pranešimus, skirtus derinimui, stebėsenai ir veiklos matomumui užtikrinti:

- **Derinimo palaikymas**: Serveriai gali pateikti išsamius vykdymo žurnalus trikčių šalinimui
- **Veiklos stebėsena**: Klientams siunčiami būsenos naujiniai ir našumo metrikos
- **Klaidų ataskaitos**: Pateikiamas išsamus klaidos kontekstas ir diagnostinė informacija
- **Audito sekos**: Sudaromi išsamūs serverio veiksmų ir sprendimų žurnalai

Suderinamumo registravimui reikia `io.modelcontextprotocol/logLevel` pradinės
užklausos `_meta`; jei jo nėra, serveris neturi siųsti
`notifications/message`. `logging/setLevel` pašalintas. Niekada nerašykite diagnostinių
žurnalų į stdio serverio stdout, kuris skirtas protokolo pranešimams.

## Informacijos srautas MCP

Model Context Protocol (MCP) apibrėžia struktūrizuotą informacijos srautą tarp prieglobos programų, klientų, serverių ir modelių. Supratus šį srautą lengviau išsiaiškinti, kaip apdorojamos naudotojų užklausos ir kaip išoriniai įrankiai bei duomenys įtraukiami į modelio atsakymus.

- **Prieglobos programa sukuria klientą**
  Prieglobos programa sukuria protokolo klientą serveriui, naudodama stdio arba Streamable HTTP – du standartinius perdavimo būdus. Pasirinktinius perdavimo būdus reikia aiškiai suderinti; WebSocket nėra standartinis MCP perdavimo būdas.

- **Versijos ir galimybių aptikimas**
  Klientas gali iškviesti `server/discover` ir sužinoti serverio palaikomas versijas bei galimybes. Kiekvienoje užklausoje pateikiama jos versija ir kliento galimybės `_meta`; inicializavimo pasikeitimas nenustato seanso.

- **Naudotojo užklausa**  
  Naudotojas sąveikauja su prieglobos programa (pavyzdžiui, įveda raginimą arba komandą). Prieglobos programa koordinuoja pokalbį su modeliu; MCP klientas nepakeičia prieglobos programos ir jos vardu neiškviečia modelio.

- **Išteklių arba įrankių naudojimas**  
  - Klientas gali paprašyti serverio papildomo konteksto arba išteklių (pavyzdžiui, failų, duomenų bazės įrašų ar žinių bazės straipsnių) modelio supratimui praturtinti.
  - Jei modelis pasiūlo įrankį (pavyzdžiui, duomenims gauti arba skaičiavimui atlikti), prieglobos programa patikrina leidimus ir, jei reikia, gauna patvirtinimą, o tada jos klientas siunčia serveriui pavadinimą ir argumentus.

- **Vykdymas serveryje**  
  Serveris gauna ištekliaus arba įrankio užklausą, atlieka reikiamus veiksmus (pavyzdžiui, paleidžia funkciją, pateikia užklausą duomenų bazei arba nuskaito failą), tada struktūrizuotu formatu grąžina rezultatus klientui.

- **Atsakymo generavimas**  
  Klientas grąžina protokolo rezultatą prieglobos programai. Prieglobos programa serverio turinį laiko nepatikimais duomenimis ir nusprendžia, ką įtraukti į sąveiką su modeliu.

- **Rezultato pateikimas**  
  Prieglobos programa pateikia naudotojui modelio atsakymą ir aktualius įrankių arba išteklių rezultatus. MCP nestandartizuoja nei modelio teikėjo API, nei prieglobos programos naudotojo sąsajos.

Šis srautas leidžia MCP palaikyti pažangias, interaktyvias ir kontekstą suprantančias DI programas, sklandžiai sujungiant modelius su išoriniais įrankiais ir duomenų šaltiniais.

## Protokolo architektūra ir sluoksniai

MCP sudaro du atskiri architektūros sluoksniai, kurie kartu užtikrina visapusišką ryšio sistemą:

### Duomenų sluoksnis

Šis **duomenų sluoksnis** įgyvendina pagrindinį MCP protokolą, kurio pagrindas yra **JSON-RPC 2.0** . Šiame sluoksnyje apibrėžiama pranešimų struktūra, semantika ir sąveikos šablonai:

#### Pagrindiniai komponentai

- **JSON-RPC 2.0 protokolas**: Visam ryšiui naudojamas standartizuotas JSON-RPC 2.0 pranešimų formatas metodų iškvietimams, atsakymams ir pranešimams
- **Versijų nustatymas ir aptikimas**: Kiekvienoje užklausoje nurodoma protokolo versija ir kliento galimybės; `server/discover` nurodo serverio palaikymą
- **Serverio primityvai**: Serveriai gali teikti pagrindines funkcijas naudodami įrankius, išteklius ir raginimus
- **Kliento įvestis**: Naudojamas MRTR naudotojo informacijos užklausoms (papildomos įvesties prašymui); Sampling ir Roots tebėra nebenaudojamos suderinamumo funkcijos
- **Pranešimai**: Atskiria pasirinktinai įjungiamas pakeitimų prenumeratas nuo su užklausomis susijusios eigos

#### Pagrindinės funkcijos

- **Protokolo versijos suderinimas**: Naudojamas datomis pagrįstas versijų numeravimas (YYYY-MM-DD) suderinamumui užtikrinti
- **Galimybių aptikimas**: Klientai gali aptikti serverio galimybes ir nurodyti savo galimybes kiekvienoje užklausoje
- **Aiški programos būsena**: Būsena perduodama įprastais argumentais, pavyzdžiui, serverio išduotu krepšelio identifikatoriumi, o ne paslėptais protokolo seansais; identifikatorius niekada nepakeičia autorizacijos

### Perdavimo sluoksnis

Šis **perdavimo sluoksnis** valdo ryšio kanalus, pranešimų įrėminimą ir autentifikavimą tarp MCP dalyvių:

#### Palaikomi perdavimo būdai

1. **STDIO perdavimas**:
   - Tiesioginiam ryšiui tarp procesų naudojamas JSON-RPC, kurio pranešimus skiria naujos eilutės, per standartinę įvestį/ir išvestį
   - Tinka vietiniams procesams tame pačiame kompiuteryje, kai nereikia HTTP klausyklės
   - Dažnai naudojamas vietiniams MCP serveriams įgyvendinti

2. **Streamable HTTP perdavimas**:
   - Kliento ir serverio pranešimams naudojamas HTTP POST  
   - Grąžinamas JSON arba su užklausa susieti Server-Sent Events (SSE) atsakymas – per HTTP perduodamas įvykių srautas; HTTP klientai turi palaikyti abu variantus
   - Leidžia palaikyti nuotolinį ryšį su serveriais tinklais
   - Apsaugotiems nuotoliniams serveriams naudojama MCP OAuth autorizacijos specifikacija
   - Atskiro GET įvykių srauto nėra; pasirinktinai įjungti pakeitimai perduodami POST `subscriptions/listen` atsakymo srautu

#### Perdavimo abstrakcija

Perdavimo sluoksnis abstrahuoja ryšio detales nuo duomenų sluoksnio, todėl visuose perdavimo būduose naudojamas tas pats JSON-RPC 2.0 pranešimų formatas. Ši abstrakcija leidžia programoms sklandžiai persijungti tarp vietinių ir nuotolinių serverių.

### Saugumo aspektai

MCP įgyvendinimai turi laikytis kelių esminių saugumo principų, kad visos protokolo operacijos būtų saugios, patikimos ir apsaugotos:

- **Naudotojo sutikimas ir kontrolė**: Prieš pasiekiant bet kokius duomenis ar atliekant veiksmus, būtinas aiškus naudotojo sutikimas. Naudotojai turi aiškiai kontroliuoti, kokiais duomenimis dalijamasi ir kokie veiksmai leidžiami; tam turi padėti intuityvios naudotojo sąsajos, kuriose galima peržiūrėti ir patvirtinti veiksmus.

- **Duomenų privatumas**: Naudotojo duomenys gali būti atskleidžiami tik gavus aiškų sutikimą ir turi būti apsaugoti tinkamomis prieigos kontrolės priemonėmis. MCP įgyvendinimai turi apsaugoti nuo neteisėto duomenų perdavimo ir užtikrinti privatumą visos sąveikos metu.

- **Įrankių sauga**: Padarykite prieinamus įrankius ir jų iškvietimus matomus, suteikite naudotojams galimybę jų atsisakyti ir patvirtinkite jautrias arba reikšmingas operacijas. MCP nereikalauja atskiro patvirtinimo dialogo kiekvienam iškvietimui. Serverio pusėje autorizacija būtina net jei prieglobos programa iškvietimą patvirtino.

Tai yra įgyvendinimo pareigos, o ne vien dėl
MCP naudojimo suteikiamos garantijos. Naudojant HTTP, tikrinkite `Origin`, vietinius kūrimo klausytojus susiekite su
loopback adresu ir autentifikuokite apsaugotas užklausas. Žr.
[perdavimo saugumo reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Kodo pavyzdžiai: pagrindiniai komponentai

Šie išsamūs stdio serveriai pateikia `add` įrankį. Aritmetinis veiksmas užtikrina, kad pavyzdys būtų
deterministinis: nereikia orų API, prisijungimo duomenų ar modelio teikėjo paskyros.
Kiekvienas SDK tvarko įrėminimą, aptikimą, kiekvienos užklausos metaduomenis ir rezultatų apvalkalus.
Naudokite MCP sukonfigūruotą klientą `2026-07-28`, o ne `initialize`tik klientą.
Tai pavyzdinės realizacijos, o ne būtinos sąlygos norint atlikti konceptualią
užduotį. Jei reikia nuoseklios sąrankos instrukcijų, vykdykite
[pirmąją serverio pamoką](../03-GettingStarted/01-first-server/README.md) vietoj to;
joje pateikiama aplinka ir testavimo darbo eiga.

### .NET: atributai ir priklausomybių įterpimas

Naudodami .NET SDK 10, sukurkite konsolės projektą ir pridėkite fiksuotas paketų versijas:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Pakeiskite `Program.cs` į:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Sukurkite naudodami `dotnet build`. Sukonfigūruokite MCP klientą paleisti `dotnet` su
sukompiliuotu `ConceptsServer.dll` keliu kaip argumentu. Naudokite sukompiliuotą DLL,
o ne `dotnet run` , kad kūrimo išvestis negalėtų sugadinti stdout.
Atributai aprašo įrankį; .NET bendroji priegloba jį užregistruoja ir valdo
serverio proceso išjungimą. Ši .NET prieglobos abstrakcija nėra anksčiau pamokoje
aprašyta DI prieglobos programa.
Aiškiai nurodyta protokolo versija atmeta pasenusį inicializavimą.

Šaltiniai: [C# SDK v2.4.0 greitojo starto vadovas](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
ir [protokolo versijos parinktis](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: šiuolaikinės serverio funkcijos

Java SDK šiuolaikinį protokolą suskaido į
`io.modelcontextprotocol.modern`. Įrankio funkcija pateikia ir sąrašo operaciją,
ir paiešką pagal pavadinimą; perdavimas aptarnauja protokolą be inicializavimo
pasikeitimo.

Naudodami JDK 25 ir Maven, sukurkite tuščią projekto katalogą ir įdėkite į jį
`pom.xml` šį failą:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Sukurkite `src/main/java` katalogus projekte, tada išsaugokite tai kaip
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Sukompiliuokite klasę ir nukopijuokite jos vykdymo aplinkos priklausomybes:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Sukonfigūruokite klientą paleisti `java` su argumentais `-cp`,
`target/classes;target/dependency/*`ir `AddServer`, kaip darbinį katalogą nurodant projekto
katalogą. Linux ir macOS sistemose vietoj `:` naudokite
`;` kaip klasės kelio skirtuką. Funkcija patikrina argumentus prieš paleidžiant
apdorojimo funkciją. Palikite procesą veikti naudodami `start().block()` kol stdin bus uždaryta.

Jei reikia Java projekto su karkasu ir kūrimo instrukcijų, naudokite
[pirmojo serverio Java sprendimą](../03-GettingStarted/01-first-server/solution/java/README.md).
Šaltiniai: [šiuolaikinio stdio serverio pavyzdys](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
ir [argumentus tikrinanti įrankio funkcija](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: tipų užuominos ir dekoratoriai

Naudokite Python 3.13.17 ir oficialų `mcp` paketą, o ne atskirą
trečiosios šalies `fastmcp` paketą:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Vykdykite diegimo komandą naudodami naujausią pip versiją, palaikančią `--python`, arba
aktyvinkite `.venv` ir vykdykite `python -m pip install "mcp==2.3.0"`.
Išsaugokite tai kaip `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Sukonfigūruokite klientą paleisti virtualiosios aplinkos Python interpretatorių
naudodami absoliutų `server.py` kelią. Tipų užuominos sukuria argumentų schemą;
dekoratorius užregistruoja funkciją. Šis serveris palaiko šiuolaikines užklausas;
SDK taip pat palaiko senuosius klientus, todėl aiškiai sukonfigūruokite klientą naudoti
`2026-07-28` tikrinant šią pamoką.

Šaltinis: [Python SDK v2.3.0 minimalus serveris](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
ir [serverio įgyvendinimas](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schemos ir serverio gamykla

Naudokite Node.js 26.14.0. Tuščiame kataloge įdiekite modulinį serverio
paketą ir Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Išsaugokite tai kaip `server.mjs` (; `.mjs` plėtinys įgalina ES modulius):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Sukonfigūruokite klientą paleisti `node` naudodami absoliutų `server.mjs` kelią.
`registerTool` susieja patikrintą schemą su jos įgyvendinimu.
`serveStdio` parenka šiuolaikinį aptarnavimo režimą; tiesioginis serverio prijungimas prie
`StdioServerTransport` šiame SDK yra pasenęs būdas, net jei nustatyta
versija. `legacy: "reject"` apsaugo nuo netyčinio grįžimo prie atsarginio varianto.

Šaltiniai: [TypeScript SDK v2.4.0 registravimo pavyzdžiai](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
ir [modernus stdio įvesties taškas](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Išbandykite tą pačią operaciją skirtingomis kalbomis

Jei jau sukonfigūravote modernų klientą, siųskite `server/discover`, tada `tools/list`, ir iškvieskite `add`
su `{"a": 2, "b": 3}`. Rezultatas turėtų atitikti `5`. SDK gali apgaubti
primityvų rezultatą kitaip, todėl patikrinkite `content` ir, jei yra,
`structuredContent` o ne manykite, kad kiekvienas SDK grąžina identišką tekstą.
Taip pat pateikite neskaitinį argumentą ir įsitikinkite, kad jis atmetamas, o ne grąžinama
sėkminga suma. Patikrinkite aptikimo palaikomas versijas ir tikruosius užklausos
metaduomenis: vien tai, kad procesas veikia, neįrodo, kokį protokolą jis aptarnauja.

Visi keturi įterptiniai serveriai naudoja stdio ir laukia kliento įvesties; paleidus vieną iš jų
įprastame terminale, pokalbio atsakymas nebus pateiktas. Naudokite stdout tik
MCP pranešimams, o diagnostikai – stderr. Jei klientas negali paleisti
serverio, patikrinkite vykdomąjį failą, absoliutų scenarijaus arba DLL kelią, darbinį
katalogą ir įdiegtą SDK versiją. Jei aptikimas nepavyksta, patikrinkite, ar
klientas naudoja `2026-07-28` o ne senesnį inicijavimo rankos paspaudimą.
Patikrinkite serverio stderr, užuot darę prielaidą, kad veikiantis procesas
atsako. Jei norite išsamaus kliento vadovo, žr.
[kliento pamoką](../03-GettingStarted/02-client/README.md).

## Saugumas ir autorizavimas

MCP apima kelias įtaisytąsias sąvokas ir mechanizmus, skirtus saugumui ir autorizavimui viso protokolo veikimo metu valdyti:

1. **Įrankių leidimų valdymas**:  
  Klientai gali nurodyti, kuriuos įrankius modelis gali naudoti kiekvienai užklausai ar darbo eigai.
  Tai sumažina netyčinio duomenų atskleidimo modeliui riziką, bet nėra serverio lygmens prieigos
  valdymas. Serveris turi savarankiškai autorizuoti kiekvieną skambinantįjį kiekvienai užklausai.

2. **Autentifikavimas**:  
  Apsaugoti nuotoliniai serveriai vadovaujasi MCP OAuth autorizavimo specifikacija.
  Patikrinkite, ar nešiklio prieigos raktai skirti numatytam ištekliui, ir atskirkite
  autentifikavimą (kas skambina) nuo autorizavimo (ką jis gali daryti).

3. **Tikrinimas**:  
  Kiekvienas įrankis apibrėžia numatomus tipus ir apribojimus, o serveris privalo patikrinti
  argumentus prieš vykdymą. Vien schemos tikrinimas neapsaugo nuo įterpimo atakų:
  naudokite parametrizuotas duomenų bazės užklausas, saugias antrinių procesų API ir aiškias kelių
  ribas realizacijoje.

4. **Užklausų dažnio ribojimas**:  
  Siekdami užkirsti kelią piktnaudžiavimui ir užtikrinti sąžiningą serverio išteklių naudojimą, MCP serveriai gali
  riboti įrankių iškvietimų ir prieigos prie išteklių dažnį. Dažnio ribos gali būti
  taikomos vienam naudotojui, kredencialui, operacijai arba visuotinai.

Derindamas šiuos mechanizmus, MCP suteikia saugų pagrindą kalbos modeliams integruoti su išoriniais įrankiais ir duomenų šaltiniais, kartu leidžiant naudotojams ir kūrėjams tiksliai valdyti prieigą bei naudojimą.

## Protokolo pranešimai ir ryšio eiga

MCP ryšiui naudojami struktūruoti **JSON-RPC 2.0** pranešimai, užtikrinantys aiškią ir patikimą sąveiką tarp pagrindinių programų, klientų ir serverių. Protokole apibrėžti konkretūs pranešimų šablonai skirtingų tipų operacijoms:

### Pagrindiniai pranešimų tipai

#### Užklausų metaduomenys ir aptikimas

- **Kiekvienos užklausos metaduomenys**: Kiekviena `2026-07-28` užklausa yra savarankiška.
  Protokolo versija ir kliento galimybės lauke `_meta` yra privalomos. Kliento
  tapatybė (`clientInfo`) yra REKOMENDUOJAMA: šio kurso pavyzdžiuose ji pateikiama kaip
  įprasta praktika, o užklausos be jos priimamos. Visi trys elementai yra paties kliento deklaruojami
  teiginiai, o ne autentifikavimo duomenys; niekada neautorizuokite užklausos remdamiesi
  jais. Veiksmas `identity-is-optional` žingsnyje, esančiame
  [3.17 protokolo perdavimo sekoje](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  tai patikrina.
- **`server/discover` Užklausa**: Gauna palaikomas protokolo versijas, serverio
  tapatybę, galimybes ir plėtinius, kai jų reikia klientui.
- **Streamable HTTP antraštės**: HTTP užklausose yra `MCP-Protocol-Version` ir
  `Mcp-Method`; `tools/call`, `resources/read`, taip pat `prompts/get` yra
  `Mcp-Name`, atitinkantis turinio `name` arba ištekliaus `uri`. Protokolo antraštė
  turi atitikti turinio versijos metaduomenis.

Ankstesnėms protokolo versijoms priklauso `initialize`/`notifications/initialized` rankos paspaudimas ir protokolo lygmens seansų ID; jie
nepriklauso MCP `2026-07-28`.

#### Aptikimo pranešimai

- **`tools/list` Užklausa**: Aptinka serveryje pasiekiamus įrankius
- **`resources/list` Užklausa**: Išvardija pasiekiamus išteklius (duomenų šaltinius)
- **`prompts/list` Užklausa**: Gauna pasiekiamus raginimų šablonus

#### Vykdymo pranešimai

- **`tools/call` Užklausa**: Vykdo konkretų įrankį su pateiktais parametrais
- **`resources/read` Užklausa**: Gauna konkretaus ištekliaus turinį
- **`prompts/get` Užklausa**: Gauna raginimo šabloną su pasirenkamais parametrais

#### Kliento inicijuojamos įvesties užklausos

- **`elicitation/create`**: Serveris per klientą prašo naudotojo įvesties
  sąsajos, apdorodamas kliento užklausą.
- **`sampling/createMessage`**: Nebenaudojama serverio užklausa LLM užbaigimui.
- **`roots/list`**: Nebenaudojama serverio užklausa kliento failų sistemos šaknims gauti.

Pagal `2026-07-28`, serverio klientui siunčiamoms įvesties užklausoms naudojamas kelių apsikeitimų
`InputRequiredResult` šablonas, o ne pasikliaujama nuolatine sesija.

#### Pranešimų pranešimai

Pranešimams apie pakeitimus reikia palaikomos `subscriptions/listen` užklausos su
atitinkamu pasirenkamu filtru ir patvirtinimu. Jie nėra siunčiami
visiems prisijungusiems klientams:

- **`notifications/tools/list_changed`**: Serveris praneša klientui apie įrankių pakeitimus
- **`notifications/resources/list_changed`**: Serveris praneša klientui apie išteklių pakeitimus  
- **`notifications/prompts/list_changed`**: Serveris praneša klientui apie raginimų pakeitimus

Užklausai priskirtam `notifications/progress` reikalingas kliento
pateiktas eigos žetonas; jis susiejamas su jį inicijavusia užklausa, o ne su
pakeitimų prenumeratos srautu. Užbaigti talpykloje saugotini aptikimo, sąrašo ir
ištekliaus skaitymo rezultatai reikalauja `ttlMs` ir `cacheScope`; naudokite nurodytą
galiojimo trukmę ir atskirkite privačias talpyklas pagal autorizavimo kontekstą, o ne vien pagal
naudotoją. Nelaikykite talpykloje MRTR tarpinių rezultatų ar pakartotinių bandymų, kuriuose yra
`inputResponses` arba `requestState`. Žr.
[prenumeratas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ir [spartinimą talpykloje](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Pranešimo struktūra

Visi MCP pranešimai atitinka JSON-RPC 2.0 formatą, kuriame yra:

- **Užklausų pranešimai**: Turi `id` ir `method`; šiuolaikinėms MCP užklausoms taip pat būtinas `params._meta`, nors baziniame JSON-RPC jis yra `params` pasirenkamas
- **Atsakymų pranešimai**: Turi `id` ir arba `result` arba `error`  
- **Pranešimų pranešimai**: Turi `method` ir pasirenkamą `params` (nėra `id` ir atsakymo nesitikima)

Sėkmingo rezultato objektams taip pat būtinas `resultType`: `"complete"` galutiniam
rezultatui arba `"input_required"` MRTR tarpiniam rezultatui. Jei
`resultType` nėra, laikykite tai `"complete"` tik iš ankstesnės protokolo
versijos serverio rezultatu; 2026-07-28 serveris PRIVALO jį siųsti. Klientas PRIVALO laikyti
`resultType` neatpažįstamą reikšmę negaliojančia. Protokolo klaidos
naudoja JSON-RPC `error`; įrankio vykdymo nesėkmė gali būti pateikta kaip užbaigtas
įrankio rezultatas su `isError: true`. Nelaikykite nė vieno iš jų sėkmingu rezultatu.

Šis struktūruotas ryšys užtikrina patikimą, atsekamą ir plečiamą sąveiką, palaikančią pažangius scenarijus, tokius kaip naujinimai realiuoju laiku, įrankių grandinės ir patikimas klaidų apdorojimas.

### Tasks plėtinys

MCP sistemoje `2026-07-28`Tasks yra oficialus plėtinys, o ne eksperimentinė
pagrindinė funkcija. Jame naudojama perkurta `tasks/get`, `tasks/update`, o
`tasks/cancel` gyvavimo ciklo schema; `tasks/list` buvo pašalinta. Eksperimentinė
`2025-11-25` Tasks API nėra suderinama atgaline tvarka su šiuo plėtiniu. Žr.
[Kas pasikeitė MCP: 2026-07-28 specifikacija](./mcp-2026-07-28.md).

**Tasks** suteikia ilgalaikio vykdymo apvalkalus, skirtus atidėtiems rezultatams gauti ir
būsenai sekti:

- **Ilgai trunkančios operacijos**: Stebėkite daug skaičiavimo išteklių reikalaujančius skaičiavimus, darbo eigos automatizavimą ir paketinį apdorojimą
- **Atidėti rezultatai**: Tikrinkite užduoties būseną ir gaukite rezultatus, kai operacijos bus baigtos
- **Būsenos stebėjimas**: Stebėkite užduoties eigą pagal apibrėžtas gyvavimo ciklo būsenas
- **Kelių etapų operacijos**: Palaikykite sudėtingas darbo eigas, apimančias kelias sąveikas

Tasks apgaubia standartines MCP užklausas, kad būtų galima asinchroniškai vykdyti operacijas, kurių neįmanoma užbaigti iš karto.

## Svarbiausios išvados

- **Architektūra**: MCP naudoja kliento ir serverio architektūrą, kurioje pagrindinės programos valdo kelis kliento ryšius su serveriais
- **Dalyviai**: Ekosistemą sudaro pagrindinės programos (DI programos), klientai (protokolo jungtys)ir serveriai (galimybių teikėjai)
- **Transportavimo mechanizmai**: Ryšys palaiko stdio (vietinį) ir Streamable
  HTTP (nuotolinį transportą); `2026-07-28` panaikina atskirą GET įvykių srautą
- **Pagrindiniai primityvai**: Serveriai teikia įrankius (vykdomąsias funkcijas), išteklius (duomenų šaltinius)ir raginimus (šablonus)
- **Kliento primityvai**: Elicitation leidžia gauti naudotojo įvestį, o Sampling ir
  Roots paliekami tik kaip nebenaudojamos suderinamumo funkcijos
- **Plėtiniai**: Oficialus Tasks plėtinys suteikia ilgalaikio vykdymo
  apvalkalus ilgai trunkančioms operacijoms
- **Protokolo pagrindas**: Sukurtas ant JSON-RPC 2.0 su datomis pagrįstu versijavimu
  (dabartinė: `2026-07-28`)
- **Galimybės realiuoju laiku**: Palaiko pasirenkamas pakeitimų prenumeratas ir su užklausa susietus eigos pranešimus
- **Saugumas pirmiausia**: Pagrindiniai reikalavimai – aiškus naudotojo sutikimas, duomenų privatumo apsauga ir saugus transportas

## Praktinė užduotis

Praktikuokitės nieko neįdiegę:

1. Naudotojas prašo asistento sudėti 2 ir 3. Nurodykite pagrindinę programą, klientą, serverį,
   įrankį, įvestį ir rezultatą šiame scenarijuje.
2. Įvardykite vieną veiksmą, kurį pagrindinė programa turėtų atlikti prieš svarbų įrankio iškvietimą.
3. Sukurkite jūsų sričiai naudingą įrankį. Užrašykite jo pavadinimą, įvesties parametrus,
   numatomą išvestį ir situaciją, kai modelis galėtų pasiūlyti jį naudoti.

**Pasitikrinkite:** Asistento programa yra pagrindinė programa, jos MCP komponentas
yra klientas, o skaičiuoklės programa – serveris. Jo `add` įrankis
priima `2` ir `3` bei grąžina `5`. Pagrindinė programa turėtų parodyti veiksmą ir paprašyti
patvirtinimo, jei jis yra jautrus arba svarbus; serveris vis tiek turi
autorizuoti užklausą. Jūsų įrankio atsakymas gali skirtis.

---

## Kas toliau

Tęskite nuo [2026-07-28 redakcijos](./mcp-2026-07-28.md) kad suprastumėte
dabartinį užklausų modelį ir atpažintumėte senesnius pavyzdžius. Tada sukurkite
[pirmąjį serverį](../03-GettingStarted/01-first-server/README.md). Toliau pateikiama
[saugumo pamoka](../02-Security/README.md) įvadinių praktinių užsiėmimų
seka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->