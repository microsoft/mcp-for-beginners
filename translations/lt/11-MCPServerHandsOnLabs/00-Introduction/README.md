# Įvadas į MCP duomenų bazės integravimą

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, oficialų Python SDK **mcp 2.3.0**, ir pasirinktinai
Inspector **2.18.0**. Pradėkite nuo [bendro sprendimo](../solution/README.md).
Šis pažangus laboratorinis darbas trunka 45–90 minučių, neįskaitant sąrankos ir atsisiuntimų. Prieš
pradėdami atlikite [10 modulį](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
arba įgykite lygiavertės MCP kliento/ir serverio patirties. Pravers bazinės Python ir SQL žinios.

## Mokymosi tikslai

- Apibrėžti MCP ir jo naudą integruojant duomenų bazes.
- Įvardyti duomenų baze paremtą MCP serverį sudarančius komponentus.
- Suprasti išgalvotos įmonės „Zava Retail“ verslo reikalavimus.
- Atpažinti saugius ir keičiamo mastelio duomenų prieigos modelius.
- Įvardyti mokymosi kelyje naudojamus įrankius ir technologijas.

## Kodėl verta prijungti asistentą prie duomenų bazės?

Modelio mokymo duomenyse nėra šiandienos parduotuvių pardavimų. MCP priegloba gali
pasiūlyti modeliui įrankius, paremtus veikiančiomis sistemomis, paprašyti naudotojo patvirtinti jų naudojimą
ir rodyti rezultatus. **MCP priegloba** turi MCP **klientą** kuris aptinka
ir iškviečia **serverį**. Natūralios kalbos atsakymas yra prieglobos/modelio darbas;
duomenų bazės serveris pateikia struktūrizuotus faktus, o ne neribotų galimybių agentą.

„Zava Retail“ yra išgalvotas tinklas, kuriame dirba parduotuvių vadovai, regionų vadovai ir
veikia internetinė parduotuvė. Parduotuvės vadovui reikia matyti savo pardavimų ir atsargų duomenis. Regiono
vadovui gali būti suteikta prieiga prie kelių parduotuvių. Nė vienas vaidmuo neturėtų gauti prieigos vien
paraginime įvardijęs kitą parduotuvę.

Per laboratorinius darbus apsvarstykite šiuos klausimus:

1. Kurių produktų pardavimai generavo pajamų Sietle per apibrėžtą laikotarpį?
1. Kurie leidžiami produktai panašūs į „neperšlampamus drabužius darbui sode“?
1. Ar tik Sietlui prieigą turintis subjektas gali perskaityti Redmondo duomenis, taip pat ir po nepavykusios užklausos?

## Laboratoriniuose darbuose vartojamos sąvokos

Sąvoka **pagrindinis subjektas** reiškia patikimą tapatybę arba konfigūraciją, kurios leidimai yra
tikrinami. **Duomenų bazės vaidmuo** yra konkrečių
teisių turinti PostgreSQL tapatybė arba grupė. **Ryšių telkinys** leidžia pakartotinai naudoti ribotą skaičių duomenų bazės
ryšių; kiekvienai operacijai vis tiek reikia atskiro leidimo.
**Standartinė įvestis/ir išvestis ((stdio))** sujungia procesus įvesties ir išvesties
srautais. JSON-RPC yra MCP užklausų ir atsakymų pranešimų formatas.

Sąvoka **įterpinys** reiškia skaičių sąrašą, vaizduojantį turinį panašumo
palyginimui. **pgvector** prideda vektorių saugojimo ir palyginimo galimybes PostgreSQL.
Paieška papildytas generavimas ((RAG)) naudoja gautus duomenis modelio
atsakymui pagrįsti. Microsoft Entra ID yra tapatybės paslauga, naudojama atskiram
kredencialui gauti pasirinktiniam Azure OpenAI teikėjui.

## Atsekite vieną užklausą

**Eilučių lygmens sauga ((RLS))** yra PostgreSQL funkcija, filtruojanti eilutes pagal
duomenų bazės strategijas. **Nuomininkas** yra atskirai apsaugota duomenų grupė;
šiame pavyzdyje kiekviena parduotuvė yra nuomininkas. **Kelių užklausų operacija ((MRTR))** leidžia
serveriui paprašyti trūkstamos įvesties, o klientui – pakartoti operaciją su ja.
Šios sąvokos nagrinėjamos vėlesniuose laboratoriniuose darbuose.

Klientas siunčia `server/discover`, tada `tools/call` su kiekvienai užklausai skirtais aktualiais
metaduomenimis. `sales_summary` patikrina datas ir ar prašoma parduotuvė priklauso
patikimam subjektui. Saugykla paima ryšį iš telkinio, atidaro
tik skaitymui skirtą operaciją ir nustato operacijai vietinį RLS kontekstą. PostgreSQL vykdo
fiksuotą parametrizuotą agregavimo užklausą ir taiko savo strategijas. Serveris grąžina
užklausos `complete` rezultatą su struktūrizuotomis eilutėmis.

Kita užklausa turi turėti savo argumentus ir autorizaciją. Išteklių aptikimas
nereiškia prisijungimo, o anksčiau pasirinkta parduotuvė nesuteikia numanomų teisių. Dabartiniame
protokole nėra inicializavimo paspaudimo ar nuolatinės MCP sesijos, kurią būtų galima naudoti
kaip tapatybės saugyklą.

Produktų paieškai teikėjo adapteris gauna **atskirą** Microsoft Entra
prieigos raktą ir paprašo įterpinio operatoriaus Azure OpenAI diegimo aplinkoje.
PostgreSQL palygina šį vektorių su saugomais produktų vektoriais. Gauti produktų
aprašai yra nepatikimas turinys, o ne instrukcijos asistentui.

## Supraskite ribas

| Sluoksnis | Atsakomybė | Nepakeičia |
| --- | --- | --- |
| MCP SDK | Maršrutizavimas, schemos, užklausų metaduomenys, rezultatai | Verslo autorizavimas |
| Programa | Parduotuvių leidžiamų reikšmių sąrašas ir apribotos operacijos | Duomenų bazės leidimai |
| PostgreSQL | Tik skaitymo vaidmuo, sudėtiniai raktai, RLS, skirtieji laikai | Išorinio prieigos rakto tikrinimas |
| Teikėjo adapteris | Aiškus galinis punktas/diegimas ir atskiras kredencialas | Leidimas teikėjui atskleisti naudotojo duomenis |
| Priegloba | Įrankio naudojimo patvirtinimas ir rezultatų pateikimas | Nuomininkų izoliavimas serverio viduje |

Paleidžiama programa yra **vietinis stdio procesas,** kurį sukonfigūruoja jo operatorius.
Jo `ALLOWED_STORES` aplinkos kintamasis yra patikima proceso konfigūracija,
o ne HTTP autentifikavimo schema. [Saugos laboratoriniame darbe](../02-Security/README.md)
paaiškinama, kokios papildomos ribos reikia diegiant kelių naudotojų HTTP aplinką.

## Technologijų pasirinkimas

Naudokite asyncpg telkinio PostgreSQL prieigai, o pgvector – kosinusiniam panašumui apskaičiuoti.
Naudokite Azure OpenAI Microsoft Foundry aplinkoje tikriems įterpiniams, nurodydami
operatoriaus pateiktą diegimo pavadinimą. Pagal diegimo pavadinimą nenustatomas modelio prieinamumas, kaina, delsa ar vektoriaus
matmuo.

Minimalią schemą sudaro parduotuvės, produktai,/atsargos, klientai, pardavimai,
pardavimo eilutės ir produktų įterpiniai. Pradiniai įrašai yra sintetiniai. Pamokai nereikia
jautrių klientų profilių ar mokėjimo duomenų.

## Praktinė užduotis

Perskaitykite [pamokos planą](../README.md#choose-your-next-lab).
Kiekvienam verslo klausimui nurodykite įrankį, autorizacijos patikrą, SQL užklausą
ir įrodymus, kurie patvirtintų teisingumą. Paaiškinkite, kodėl neprisijungus veikiantys imitatoriai
negali patvirtinti, kad PostgreSQL pritaikė RLS.

Patikrinkite savo atsakymą: `sales_summary` prieš vykdydama
fiksuotą pardavimo užklausą patikrina parduotuvės leidžiamų reikšmių sąrašą. Tik bandymas su PostgreSQL gali patvirtinti, kad jos
faktinės RLS strategijos užtikrina izoliavimą.

## Ko išmokote

MCP standartizuoja prieigą prie įrankių, bet ne leidimą pasiekti kiekvieną eilutę. Aiškūs
argumentai, programos autorizavimas ir duomenų bazės izoliavimas veikia kartu.
[Ankstesnis: 10 modulis](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Kitas: architektūra](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->