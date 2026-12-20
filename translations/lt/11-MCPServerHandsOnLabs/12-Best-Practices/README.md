# Geriausios praktikos ir optimizavimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Užbaikite [bendrą sprendimą](../solution/README.md) prieš baigiamąjį projektą.
Skirkite 45–90 minučių, neskaičiuojant parengimo ir išteklių paruošimo. Pirmiausia peržiūrėkite ankstesnes
praktines užduotis. Aktyvios duomenų gavimo, duomenų bazės, pakavimo ir debesijos užduotys reikalauja
atitinkamų pasirenkamų priklausomybių.

## Mokymosi tikslai

- Taikyti našumo optimizavimą, pagrįstą matavimais.
- Sustiprinti programos, tapatybės, tinklo ir duomenų bazės apsaugos ribas.
- Projektuoti keičiamo mastelio diegimo šablonus.
- Nustatyti stebėsenos, priežiūros ir atkūrimo procedūras.
- Kontroliuoti išlaidas neslepiant klaidų.
- Prisidėti prie atkuriamų MCP bendruomenės patobulinimų.

## Optimizuokite remdamiesi įrodymais

Derindami našumą išlaikykite įvardytų užklausų ir nuomininkų ribas. Pradėkite nuo
užklausų planų, laukimo prie jungčių telkinio ir teikėjo delsos žinomame duomenų rinkinyje. Išlaikykite tikslius
rezultatus ir nuomininkų atskyrimą, kai lyginate indekso, podėlio ar reitingavimo pakeitimus.

Neišjunkite nuoseklaus nuskaitymo visame pasaulyje, nenustatykite privilegijuotų serverio parametrų
įprastų jungčių telkinio užklausų metu ir nedidinkite telkinio ribų vien pagal procesoriaus branduolių skaičių. Atsižvelkite į kiekvieną kopiją, duomenų įkėlimo procesą, priežiūros užduotį ir paskesnės sistemos kvotą.
Atsižvelkite į kiekvieną kopiją, duomenų įkėlimo procesą, priežiūros užduotį ir paskesnės sistemos kvotą.
Dėl skirtojo laiko pabaigos ir atšaukimo turi būti atšaukiama transakcija ir atlaisvinamos jungtys.

Podėlis sukuria naują duomenų ribą. Rezultatus raktuokite pagal nuomininką, su autorizavimu susijusią
tapatybę/politikos versiją, užklausos argumentus ir modelio/korpuso versiją, jei taikoma.
Apribokite podėlio dydį ir saugojimo trukmę. Teisių atšaukimui ir duomenų atnaujinimams reikia invalidavimo.
Mokomojoje programoje sąmoningai nenaudojamas visam procesui bendras rezultatų/įterpinių podėlis,
todėl nėra paslėpto podėlio, per kurį vienos saugyklos rezultatai galėtų nutekėti į kitą.

## Išlaikykite saugumo modelį

Peržiūrėkite [saugumo praktinę užduotį](../02-Security/README.md) prieš atverdami bet kurį tinklo
galinį tašką. Gamybinės aplinkos kontrolinis sąrašas apima naujausius OAuth metaduomenis/PKCE/išteklių
indikatorius, tikslų išdavėjo atsako patvirtinimą, auditorijos patikras, jokio žetono
perdavimo toliau, Host/Origin/DNS apsaugą, mažiausių teisių principą, parametrizuotą SQL,
nuomininkui saugius raktus ir tikrus neigiamus RLS testus.

Joks modelio/įrankio argumentas nesuteikia prieigos prie saugyklos. Tęsinio žetonas turi būti
aiškus, susietas su skambintoju, apimties ribotas, galiojantis ribotą laiką ir atšaukiamas; autorizavimas turi būti
tikrinamas iš naujo kiekvieną kartą jį naudojant. Niekada nepaverskite requestState, aptikimo, duomenų bazės parametro
arba nuolatinės jungties tapatybės patvirtinimo duomenimis.

Atskirkite vykdymo aplinkos, duomenų įkėlimo, perkėlimo, atsarginių kopijų kūrimo ir diegimo tapatybes.
Keiskite prisijungimo duomenis pagal patvirtintą operatoriaus darbo eigą ir patikrinkite, ar seni
prisijungimo duomenys/nebeveikia. Nekeiskite tikrų prisijungimo duomenų ir nesilpninkite
saugumo nustatymų kaip mokomosios programos numatytosios testavimo komandos dalies.

## Planuokite patikimą eksploatavimą

Perkelkite nekintamus artefaktus kartu su jų šaltinio revizija, priklausomybių sprendimo duomenimis,
atliktų testų įrodymais ir žinomomis spragomis. Po SDK
atnaujinimų iš naujo patikrinkite protokolo veikimą: aptikimą, privalomus rezultatų tipus, versijų klaidas, MRTR ir užklausų
metaduomenys yra stebimas veikimas, o ne vien paketo versijos žymimasis langelis.

Prižiūrėkite patikrintą atsarginių kopijų/atkūrimo instrukciją, perjungimo į atsarginę sistemą planą, grąžinimo artefaktą,
budintį atsakingą asmenį, saugojimo politiką ir ribotą pakartotinių bandymų politiką. Numatyti lėšų žurnalams,
duomenų bazės saugyklai,/indeksams, įterpiniams, tinklui ir nenaudojamiems pajėgumams. Teikėjo
klaida nėra pagrindas grąžinti išgalvotus įterpinius ar pateikti tuščią
sėkmingą rezultatą.

Diegimui debesijoje, sąveikumui su prieglobos aplinka ir paslaugų lygio tikslams reikia
patikrų atitinkamoje aplinkoje.

## Baigiamojo projekto vertinimas

| Užduotis | Priėmimo įrodymai |
| --- | --- |
| Paleiskite oficialų klientą | Naujausias aptikimas ir struktūrizuota ataskaita su numatytomis pradinių duomenų sumomis |
| Pademonstruokite MRTR | Klausimų ciklas be darbo su DB; priimkite ir atšaukite užklausas |
| Atmeskite neteisėtą prieigą prie saugyklos | Jokio saugyklos/teikėjo iškvietimo ir aiški klaida |
| Patikrinkite SQL parametrų susiejimą/su kontekstu | Autonominiai kontraktiniai testai ir tikras RLS testas su vienos jungties telkiniu |
| Palyginkite duomenų gavimą | Autorizuoti semantiniai/hibridiniai rezultatai ir išmatuotas aktualumo rinkinys, naudojant tikrus įterpinius |
| Derinkite užklausą | Prieš/ir po pakeitimų gauti planai, tas pats teisingumas, realistiški delsos duomenys |
| Supakuokite programą | Peržiūrėtas atvaizdo turinys, ne root teises turinti vykdymo aplinka, jokie įterpti prisijungimo duomenys |
| Sukurkite nuotolinio diegimo projektą | Patikrinta žetono/Origin/ir nuomininko riba prieš atveriant įėjimo srautą |
| Praktikuokite eksploatavimo procedūras | Atkūrimo rezultatas, grąžinimo kriterijai, už įspėjimus atsakingas asmuo ir nuasmeninta telemetrija |

Užbaikite visas taikomas patikras prieš laikydami baigiamąjį projektą užbaigtu.
Vien sėkmingas autonominių testų rinkinys nepatvirtina veikimo su aktyvia duomenų baze/ar debesija
ir neįrodo pasirengimo gamybinei aplinkai.

## Prisidėkite atsakingai

Pateikite pakeitimus su minimaliu atkuriamu pavyzdžiu, dabartine SDK/specifikacijos redakcija, aiškiai nurodytomis
testavimo komandomis ir kiekvieno pavyzdžio šaltiniu. Naudokite saugyklos
[prisidėjimo gaires](../../CONTRIBUTING.md) ir
[saugumo politiką](../../SECURITY.md) bei atitinkamą pranešimo kanalą.

Toliau galite pridėti vieną ribotos apimties verslo ataskaitą arba įvertinti kitą
duomenų gavimo strategiją. Neplėskite serverio taip, kad jis vykdytų bet kokį SQL, vien tam,
kad demonstracija būtų lankstesnė.

## Ką išmokote

Visas procesas apima naujausius MCP veikimo principus, aiškiai apibrėžtą prieigos teisę, nuoseklų
duomenų bazės modelį, tikrus duomenų gavimo adapterius ir įrodymais pagrįstą eksploatavimą.
[Ankstesnis: stebėsena](../11-Monitoring/README.md) |
[Kitas: 12 modulis](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->