# MCP duomenų bazės ir duomenų gavimo laboratoriniai darbai

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis pasirenkamas pažengusiųjų maršrutas tęsia 10 modulį ir taiko ankstesnes MCP sąvokas
mažmeninės prekybos scenarijui. Sukurkite tik skaitymui skirtą mažmeninės prekybos analizės serverį su PostgreSQL,
eilučių lygmens sauga (RLS), ir produktų paiešką naudodami Azure OpenAI Microsoft
Foundry aplinkoje. Naudokite **CPython 3.13.17**, **mcp 2.3.0**, ir, pasirinktinai,
**MCP Inspector 2.18.0**.
Šios [užfiksuotos priklausomybės](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) ir
[veikiantis sprendimas](./solution/README.md) priklauso šiai mokymo programai.
Paieška papildytas generavimas (RAG) naudoja gautus duomenis modelio
atsakymui pagrįsti. Kelių apsikeitimų užklausa (MRTR) leidžia serveriui paprašyti kliento pateikti
trūkstamą įvestį prieš užbaigiant operaciją.

## Pasirinkite kitą laboratorinį darbą

Šiuose 13 laboratorinių darbų naudojama ta pati programa; tai nėra atskiri serveriai. Skirkite
45–90 minučių vienam laboratoriniam darbui, neskaičiuojant parengimo, atsisiuntimų ir debesijos išteklių parengimo.
Pirmuosiuose laboratoriniuose darbuose aiškinamas projektas; vėlesniuose remiamasi parengta aplinka ir duomenų bazės
darbais. Debesijos ir pagrindinės aplinkos pratimai yra pasirenkami, jiems reikia papildomų paslaugų.
Šis mokomasis pavyzdys nėra pasirengimo darbui gamybinėje aplinkoje patvirtinimas.

| Pamoka | Tema | Šaltinis arba pratimas |
| --- | --- | --- |
| [00 Įvadas](./00-Introduction/README.md) | MCP privalumai, mažmeninės prekybos reikalavimai, architektūra, įmonių šablonai, technologijos | Verslo pagrindimas ir pasitikėjimo ribos |
| [01 Architektūra](./01-Architecture/README.md) | Sluoksniai, kelių nuomininkų architektūra, telkiniai, išteklių gyvavimo ciklas, klaidos ir kompromisai | `server.py`, `retail.py`, `schema.sql` |
| [02 Sauga](./02-Security/README.md) | RLS, Azure tapatybė, autorizavimas, auditas, testavimas ir reagavimas į grėsmes | Pagrindinio subjekto patikros, tik operacijai galiojantis kontekstas, dabartinis HTTP autorizavimo projektas |
| [03 Parengimas](./03-Setup/README.md) | Įrankiai, Azure parengimas, konteineriai, ryšys, trikčių šalinimas, darbo eiga | Pirmiausia parengimas neprisijungus; pasirenkamos operatoriaus valdomos paslaugos |
| [04 Duomenų bazė](./04-Database/README.md) | Mažmeninės prekybos schema, pgvector, RLS, sintetiniai duomenys, našumas, atsarginės kopijos ir atkūrimas | `schema.sql`, `seed.sql`, tikros duomenų bazės patikra |
| [05 Serveris](./05-MCP-Server/README.md) | SDK serveris, telkiniai, introspekcija, užklausų vykdymas, kontekstas, būklė, vietinis testavimas | Oficiali `MCPServer`, aptikimas, stdio komponavimas |
| [06 Įrankiai](./06-Tools/README.md) | Tikrinimas, saugios užklausos, introspekcija, analizė, klaidos, optimizavimas | Penki nukreipiami įrankiai ir MRTR parduotuvės pasirinkimas |
| [07 Paieška](./07-Semantic-Search/README.md) | Įterpiniai, pgvector, semantinė/hibridinė paieška, optimizavimas, rekomendacijos | Teiklio adapteris, duomenų įkėlimas, reitingavimas ir rekomendacijų įrankiai |
| [08 Testavimas](./08-Testing/README.md) | Vienetiniai/integraciniai testai, derinimas, tikroviška apkrova, stebėsena, CI | SDK testai neprisijungus/per protokolą ir pasirenkamas tiesioginis RLS testas |
| [09 VS Code](./09-VS-Code/README.md) | Pagrindinės aplinkos nustatymai, pokalbiai, derinimas, raginimai, darbo sritis ir keli serveriai | Dabartinė stdio konfigūracija ir aiškūs užklausos argumentai |
| [10 Diegimas](./10-Deployment/README.md) | Kelių etapų konteineris, Container Apps, tinklai, PostgreSQL HA, CI/CD, mastelio keitimas, stebėsena | Stdio konteineris ir apribotas nuotolinio diegimo pratimas; pasirenkama [dviejų replikų laboratorinis darbas](./10-Deployment/two-replicas/README.md) |
| [11 Stebėsena](./11-Monitoring/README.md) | Application Insights, žurnalai, metrikos, įspėjimai, ataskaitų sritys, veiksmų vadovai | Vietinės telemetrijos ir pasirenkami debesijos stebėsenos pratimai |
| [12 Geriausia praktika](./12-Best-Practices/README.md) | Našumas, saugumo stiprinimas, mastelio keitimas, operacijos, išlaidos, bendruomenė | Išmatuojamas baigiamasis projektas ir pasirengimo gamybinei aplinkai priėmimo kriterijai |

## Pradėkite čia

**Ankstesnis kelias:** [10 modulis](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Jei jau turite lygiavertės patirties valdant MCP serverį ir klientą,
tęskite šį pasirenkamą etapą. Pravers Python, terminalo, pagrindinių
SQL ir aplinkos kintamųjų žinios.
Perskaitykite [įvadą](./00-Introduction/README.md), tada atlikite laboratorinius darbus eilės tvarka
ir pradėkite nuo [testų neprisijungus](./solution/README.md#run-without-external-services)
prieš ką nors parengdami. Reikės Python ir priklausomybių atsisiuntimų;
Azure, PostgreSQL, Docker ir VS Code neprisijungus vykdomiems testams nereikia.

Programa pateikia pavadintas, parametrizuotas skaitymo operacijas, o ne neribotą galimybę
modeliui rašyti SQL. Saugios užklausos pamokoje taip pat aptariama introspekcija ir
analizė, tačiau nesiūloma manyti, kad SQL raktinių žodžių filtras yra saugumo riba.
Parduotuvė pasirenkama aiškiai kiekvieno iškvietimo metu; jei ji nenurodoma, naudojama
kelių apsikeitimų užklausa (MRTR), o ne ryšio būsena.

## Pasirinkite tinkamus patikrinimus

Neprisijungus vykdomi testai tikrina **tikrąjį oficialų SDK**, aptikimą, JSON-RPC per stdio,
privalomą `resultType`, versijos atmetimą, visus penkis įrankius, MRTR, argumentų
tikrinimą, operatorių žurnalavimą į stderr ir įterptas duomenų bazės/teikėjo ribas.
Jie **ne** įrodo PostgreSQL RLS, pgvector reitingavimo kokybę, Azure tapatybę,
Foundry diegimo prieinamumą, suderinamumą su VS Code, konteinerių kūrimą
ar Azure infrastruktūrą.

Tiesioginis duomenų bazės testas vykdomas tik tada, kai `TEST_DATABASE_URL` nurodo jau
parengtą, duomenimis užpildytą, vienkartinę laboratorinę duomenų bazę. Jei šis nustatymas nenurodytas, pytest
praleidžia tiesioginį testą; naudokite tikrą duomenų bazę RLS patikrinti. Numatytoji testavimo komanda
neparengia debesijos išteklių, nepaleidžia Docker ir nesukelia debesijos išlaidų.

## Oficialūs šaltiniai

- [Pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizavimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Geriausia saugos praktika](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP bendruomenė](https://modelcontextprotocol.io/community/communication)

Baigę baigiamąjį projektą, tęskite [12 modulį](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->