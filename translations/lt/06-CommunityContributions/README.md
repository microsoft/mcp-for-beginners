# Bendruomenė ir indėlis

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Numatoma trukmė:** 20–40 minučių, neįskaitant pasiruošimo.
Pasirenkamas [praktinis CSV pratimas](samples/python/README.md) trunka apytiksliai
45–90 minučių, neįskaitant pasiruošimo.

**Prieš pradedant:** Užbaikite [05 modulio išplėstines temas](../05-AdvancedTopics/README.md),
arba, jei reikia, peržiūrėkite jo pamokas. Turėtumėte žinoti, kaip MCP klientas iškviečia
serverio įrankį, ir mokėti skaityti Python funkcijas bei JSON. Pasirenkamam
pratimui taip pat reikės terminalo ir Python; pavyzdiniame README
pateikiamos sąrankos instrukcijos.

[![Kaip prisidėti prie MCP: įrankiai, dokumentacija, kodas ir kt.](../../../translated_images/lt/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Pasirinkite vaizdą, kad peržiūrėtumėte pamoką. Jei vaizdo įraše matote senesnę SDK sintaksę ar
prisidėjimo procedūras, vadovaukitės toliau pateiktu versijuotu šaltiniu.

## Apžvalga

Prisidėkite prie Model Context Protocol (MCP) pateikdami dokumentaciją, pranešimus apie problemas,
programinės įrangos kūrimo rinkinio (SDK) pataisas ir savarankiškai prižiūrimus
serverius. Šioje pamokoje bendruomenės gairės derinamos su paleidžiamu įrankiu, skirtu
kableliais atskirtoms reikšmėms (CSV), lenteliniams duomenims skirtam tekstiniam formatui.

SDK yra biblioteka, padedanti įgyvendinti protokolą. Pavyzdyje naudojami
Python SDK `mcp==2.3.0` ir CPython `3.13.17`. Jo paketo versija ir
protokolo versija yra skirtingi identifikatoriai.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Rasti tinkamą MCP bendruomenę ir prisidėjimo kanalą.
- Atskirti specifikacijos pakeitimus nuo SDK ir serverių indėlio.
- Paleisti ir išnagrinėti pasirinktinį MCP įrankį.
- Parengti tikslinį indėlį su atkuriamais įrodymais.
- Paaiškinti, kaip bendrinti serverį neišgalvojant protokolo lygmens paketų API.

## MCP bendruomenės ekosistema

Protokolo prižiūrėtojai, SDK prižiūrėtojai, serverių autoriai, integracijų teikėjai
ir naudotojai prisideda prie skirtingų saugyklų. Pradėkite nuo projekto
prisidėjimo gairių ir nemanykite, kad visur taikomas tas pats procesas.
„ **problema** aprašo problemą arba pasiūlymą; **pakeitimo užklausa (PR)** siūlo
konkretų pakeitimą, kurį kiti gali peržiūrėti. Serveris pateikia operacijas, vadinamas
**įrankiais**, , o klientas pagrindinės programos vardu prašo jas atlikti.

### Oficialūs kanalai ir ištekliai

- [MCP organizacija GitHub platformoje](https://github.com/modelcontextprotocol)
- [MCP dokumentacija](https://modelcontextprotocol.io/)
- [MCP specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP komunikacijos kanalai](https://modelcontextprotocol.io/community/communication)
- [Darbo ir interesų grupės](https://modelcontextprotocol.io/community/working-interest-groups)
- [Etaloniniai serveriai](https://github.com/modelcontextprotocol/servers)
- [Oficialių SDK apžvalga](https://modelcontextprotocol.io/docs/sdk)
- [MCP registras](https://modelcontextprotocol.io/registry/about)

### Bendruomenės ištekliai

Bendruomenės prižiūrimi katalogai, pavyzdžiui,
[Puikūs MCP serveriai](https://github.com/wong2/awesome-mcp-servers) ir
[PulseMCP](https://www.pulsemcp.com/) , padeda atrasti projektus. Tačiau jie nėra
įrodymas, kad serveris yra saugus, prižiūrimas ar suderinamas su jūsų pagrindine programa.
Peržiūrėkite jo šaltinio kodą, leidimų istoriją, prašomus leidimus ir bandymų įrodymus.
Naudokitės oficialiu komunikacijos puslapiu, kad rastumėte aktualius diskusijų kanalus,
o ne pasikliaukite nepatikrintu kvietimu ar žyma.

## Prisidėjimas prie MCP

### Pasirinkite tinkamą indėlio tipą

„ **schema** aprašo duomenų struktūrą. „ **regresinis testas** aptinka
anksčiau pastebėtą problemą, jei ji vėl pasikartoja.

| Indėlis | Pateiktini įrodymai |
| --- | --- |
| Specifikacija arba schema | Problema, versija, grupės diskusija, prototipas |
| SDK klaidos pataisa | Tiksli versija, atkūrimo veiksmai, nepavykstantis regresinis testas |
| Dokumentacija | Šaltiniais pagrįstas pataisymas, nuorodos, paleidžiami pavyzdžiai |
| Naujas įrankis arba serveris | Versijos, schemos, ribos, testai, diegimas |
| Pagalba bendruomenei | Problemos atkūrimo informacija be privačių duomenų |

Protokolo pakeitimams naudokite specifikacijos prisidėjimo gaires, paveikto
SDK klaidoms – jo problemų sekimo sistemą, o dokumentacijos pataisoms – dokumentacijos saugyklos
gaires. Nauji serveriai gali būti talpinami atskirose saugyklose.

Dokumentacija, problemų rūšiavimas, testavimas, mentorystė ir prieinamumo gerinimas
taip pat yra vertingas indėlis. Laikykitės kiekvienos saugyklos elgesio kodekso,
licencijos, prisidėjimo reikalavimų ir dirbtinio intelekto pagalbos atskleidimo politikos.

### Prisidėjimo prie specifikacijos procesas

Oficialiose [prisidėjimo gairėse](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
reikalaujama konkrečių įgyvendinimo įrodymų, o pasiūlymai teikiami per
[specifikacijos tobulinimo pasiūlymo ((SEP)) procesą](https://modelcontextprotocol.io/community/sep-guidelines).
Prieš rengdami pasiūlymą aptarkite jį su atitinkama darbo grupe ir gaukite
rėmėjo pritarimą, prieš pažymėdami SEP pakeitimo užklausą kaip parengtą peržiūrai.

Patikrinimo dieną tik `modelcontextprotocol` GitHub
organizacijos nariai gali pateikti pakeitimo užklausas specifikacijos saugykloje.
Ne nariai turėtų naudoti jos problemų šablonus arba kreiptis į darbo grupes, kad pakeitimas
būtų apsvarstytas. Šis apribojimas netaikomas visiems SDK ar nepriklausomoms
serverių saugykloms; skaitykite jų atskiras gaires.

### Paruoškite tikslinę saugyklą

Dirbdami su specifikacija, vadovaukitės dabartinėmis
[sąrankos instrukcijomis](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Naudokite jose nurodytą `.nvmrc` (Node versiją) ir užrakinimo failo (priklausomybių versijas), o ne
nesusijusio SDK vykdymo aplinkos reikalavimus. Toliau pateikti scenarijų pavadinimai buvo patikrinti pagal
[`package.json` versiją `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Užduotis | Pirminės saugyklos scenarijus |
| --- | --- |
| Patikrinti TypeScript schemos šaltinį | `npm run check:schema:ts` |
| Iš naujo sugeneruoti schemos artefaktus | `npm run generate:schema` |
| Patikrinti dokumentaciją | `npm run check:docs` |
| Suformatuoti šaltinio kodą ir dokumentaciją | `npm run format` |
| Peržiūrėti dokumentacijos peržiūros versiją | `npm run serve:docs` |

Vietiniam CSV pratimui šios pirminės saugyklos komandos nevykdomos. Kai kurioms reikia
su POSIX suderinamo apvalkalo, pavyzdžiui, Bash; dėl savo aplinkos žr.
pirminės saugyklos gaires. Negeneruotų schemos artefaktų neredaguokite rankiniu būdu.

## Praktinis indėlio pratimas: vietinis CSV serveris

MCP įrankis yra serverio pateikiama operacija, o ne iš
protokole apibrėžtos „standartinės bibliotekos“ paveldima klasė. Šiame mokymo programos pavyzdyje naudojamos
oficialaus Python SDK `MCPServer` ir `@mcp.tool()` API.

Atverkite [paleidžiamą pavyzdį ir sąrankos instrukcijas](samples/python/README.md).
Pratimas pasirenkamas: galite perskaityti prisidėjimo gaires ir tęsti
07 modulį nieko neįdiegę. Ryšiui naudojami standartiniai
įvesties ir išvesties srautai ((stdio)), vietinis procesų tarpusavio ryšio kanalas.
Visus šaltinio failus sudaro:

- [Serveris](../../../06-CommunityContributions/samples/python/csv_server.py): apibendrina CSV duomenis, filtruoja eilutes pagal
  pažodinę poeilutę arba paverčia eilutes į JSON suderinamus įrašus.
- [Klientas](../../../06-CommunityContributions/samples/python/client.py): paleidžia serverį per stdio, siunčia
  užklausą atpažinti serverį, išvardija jo įrankį ir išbando kiekvieną operaciją.
- [Testai](../../../06-CommunityContributions/samples/python/test_csv_server.py): tikrina CSV veikimą, apribotas
  įvestis, matomas klaidas ir tikras protokolo užklausas.

Pratimas priima tik CSV tekstą. Jis neatsisiunčia URL, neskaito vietinių failų,
neįkelia modelių ir nereikalauja pandas. Įvesties dydis apribotas iki 16 384 UTF-8
(simbolių koduotės)baitų, 100 duomenų eilučių ir 32 stulpelių. Atmetamos
pasikartojančios arba tuščios antraštės ir nevienodo pločio eilutės. CSV reikšmės lieka
eilutėmis: konvertuojant nenustatomi
skaitiniai tipai, nevykdomos formulės ir nekeičiami failai.

### Pataisykite klaidą

Tarkime, CSV filtras klaidingai traktuoja naudotojo paieškos reikšmę kaip reguliariąją
išraišką. Tada pažodinė reikšmė `.` atitiktų beveik visas eilutes, o ne tik
tašką. Pavyzdžio
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) testas
patvirtina numatytą elgseną, iškviesdamas tikrą įrankį. Tai mokymo pratimas, o ne teiginys,
kad tokia klaida yra oficialiame SDK.

Prisidėdami prie esamo projekto:

1. Atkurkite nurodytą elgseną naudodami tikslią versiją.
2. Pridėkite tikslinį regresinį testą, kuris prieš pataisą nepavyksta.
3. Atlikite kuo mažesnį pataisymą ir vykdykite projekte numatytas patikras.
4. Pakeitimo užklausoje aprašykite priežastį, numatytą elgseną ir gautus rezultatus.

### Išplėskite įrankį

Pasirinkite vieną patobulinimą, pavyzdžiui, galimybę pasirinkti dalį stulpelių. Apibrėžkite
įvesties ir/išvesties sutartį, išlaikykite esamas ribas, atmeskite nežinomus stulpelius
ir prieš keisdami įgyvendinimą pridėkite tikrą kliento testą. Negrąžinkite
sėkmės pranešimo apie dar neįgyvendintą operaciją.

Serveris jau įgyvendina apibendrinimą, filtravimą ir konvertavimą. Transformavimo
operacija sąmoningai nepateikiama; jos pridėjimas yra išplėtimo užduotis,
o ne nebaigtas kelias, paslėptas po sėkmingo atsakymo.

### Supraskite dabartinę protokolo elgseną

MCP `2026-07-28` kiekvienoje užklausoje perduoda versiją, tapatybę ir galimybes;
jame nenaudojamas pradinis suderinimo apsikeitimas ar MCP seanso ID. Žr.
[versijų valdymą ir suderinamumą](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Pavyzdinis klientas siunčia `server/discover` užklausą serveriui, kad sužinotų, kokias protokolo
versijas ir galimybes jis palaiko. Klientas patikrina atsakymą ir pasirenka
tikslinę versiją. Pririštas Python klientas kitu atveju gali naudoti vietoje sukurtą
atpažinimo rezultatą, todėl aiškia užklausa patikrinamas tikrasis serveris. Tada klientas
išvardija įrankį ir atlieka tikrus stdio iškvietimus.

SDK generuoja įrankio įvesties schemą ir ją tikrina (– tai yra priimamų argumentų
aprašas, sudaromas) pagal anotuotą funkcijos signatūrą. Programos
tikrinimas vis tiek užtikrina UTF-8 baitų ir eilučių skaičiaus ribas.
Netinkamas CSV grąžina klaidos įrankio rezultatą, o ne išgalvotus duomenis ar sėkmingą
tuščią atsakymą. Testai taip pat tikrina nepalaikomos protokolo versijos atmetimą.

## MCP serverių kūrimas ir bendrinimas

### Naudokite oficialų SDK

SDK [apžvalgoje](https://modelcontextprotocol.io/docs/sdk) pateikiamos nuorodos į įvairių kalbų
įgyvendinimus ir jų palaikymo lygius. Jei renkatės kitą kalbą, pradėkite nuo
jos naujausių pavyzdžių ir paketų manifestų, o ne bandykite Python
klasių pavadinimus perkelti į spėjamas API.

Šio modulio paleidžiamas pavyzdys parašytas Python kalba. Rinkdamiesi kitą kalbą, vadovaukitės jos
SDK prisidėjimo gairėmis ir prieš publikuodami patikrinkite pasirinktą versiją.

### Bendrinkite kodą ir diegimo instrukcijas

Bendrinkite serverio saugyklą, kurioje yra licencija, užfiksuotos priklausomybių versijos, vykdomasis
šaltinio kodas, testai ir README. Aprašykite transportą, palaikomas protokolo
versijas, įvesties ir/išvesties schemas, klaidų atvejus, leidimus ir išteklių apribojimus.
Atskirkite vietinį stdio procesą nuo nuotolinės paslaugos.

Jei platinamas Python paketas, vadovaukitės
[Python paketų rengimo vadovu](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Naudokite jame pateiktą aktualią `pyproject.toml` darbo eigą ir švarioje aplinkoje išbandykite įdiegti sukurtą
artefaktą. Nemanykite, kad neegzistuojančio
`mcp_tools` arba `mcp_server` paketo importavimas įgyvendina MCP SDK. Čia naudojama oficialaus SDK
priklausomybė yra `mcp`.

Šiuo pratimu paketas nepublikuojamas, registro įrašas neteikiamas ir nuotolinė paslauga nediegiama.
Norint publikuoti, reikia savo paketo identifikatoriaus, prisijungimo duomenų
ir leidimo peržiūros. Niekada nedėkite prisijungimo duomenų į šaltinio kodą ar žurnalus.

### Naudokite esamą MCP registrą

Oficialus [MCP registras](https://modelcontextprotocol.io/registry/about)
jau leidžia aptikti serverių metaduomenis. Jis nurodo paketus arba nuotolinius
serverius; tai nėra paketų priegloba ar atskirų įrankių iškvietimų registras.
Šiuo metu jis aprašomas kaip peržiūros versija, todėl prieš teikdami metaduomenis
[peržiūrėkite](https://modelcontextprotocol.io/registry/quickstart)
naujausią schemą ir publikavimo vadovą.

Bendruomenės projektui galite apsvarstyti dokumentacijos tobulinimą arba
tik skaitymui skirto katalogo kūrimą pagal dokumentuotą API. Nepainiokite atmintyje
veikiančios CRUD demonstracinės versijos su gamybiniu registru. Publikuojant ir šalinant reikia tapatybės
patvirtinimo, prieigos kontrolės, patvarios saugyklos, piktnaudžiavimo prevencijos ir
už veikimą atsakingo prižiūrėtojo. Įrašas registre nepakeičia serverio peržiūros.

### Praktinis darbas: atradimas nereiškia pasitikėjimo

[Atradimas nereiškia pasitikėjimo](discover-vs-trust/README.md) (45–60 min.,
ir papildomas 15 minučių pasirenkamasis pratimas) palygina registro įrašą, serverio
kortelę `server/discover`ir `tools/list`. Tikrinate vietinį `server.json`
įrašą pagal prisegtą schemą ir jo paketo metaduomenis, užfiksuojate įrankių apibrėžtis, kad
pasikeitus aprašui reikėtų naujo patvirtinimo, ir atskiriate atradimą nuo
leidimo suteikimo. Palyginime [su plėtiniais](discover-vs-trust/extensions-comparison.md)
„Skills“, „Server Cards“ ir „Events“ pažymėti jų paskelbtais gyvavimo ciklo etapais.
Į tikrą registrą nieko nepublikuojama.

## Bendradarbiavimo ir bendrinimo gerosios praktikos

Teikite aiškias, tikslingas pakeitimų užklausas ir konstruktyviai reaguokite į peržiūrą. Naudinga
peržiūra įvertina:

- **Aiškumą:** ar kitas bendradarbis gali įdiegti ir suprasti pavyzdį?
- **Teisingumą:** ar testai apima tikrą protokolo elgseną ir klaidų atvejus?
- **Suderinamumą:** ar aiškiai nurodyti SDK, vykdymo aplinka ir protokolo versija?
- **Leidimus:** ar aiškiai aprašyta prieiga prie duomenų, išoriniai iškvietimai ir šalutiniai poveikiai?
- **Išsamumą:** ar dokumentuotos priklausomybės, apribojimai ir komandos?

Apie saugumo problemas praneškite privačiai, laikydamiesi tikslinio projekto saugumo
politikos. Neskelbkite neviešų detalių, žetonų, privačių CSV duomenų ar jautrių
problemos atkūrimo žurnalų viešoje problemos kortelėje ar pakeitimo užklausoje.

## Svarbiausios mintys

- Pasirinkite tinkamą saugyklą ir laikykitės joje galiojančio prisidėjimo proceso.
- Naudokite oficialias SDK API ir sąžiningai nurodykite mokomosios programos pavyzdžius.
- Tikrinkite sėkmingas operacijas ir klaidas naudodami tikrąjį transportą.
- Pateikite atkuriamus įrodymus, o ne teiginius, kad nevykdyti pavyzdžiai veikia.
- Atskirkite paketų platinimą, serverių aptikimą ir įrankių iškvietimą.

## Pasitikrinkite, ar supratote

1. Serveris grąžina netinkamas eilutes pagal pažodinį filtrą. Kur praneštumėte
   apie problemą ir kokie įrodymai padėtų prižiūrėtojui ją atkurti?
2. Kodėl serverio įrašas registre neįrodo, kad jį saugu paleisti?
3. Kodėl pavyzdyje aiškiai prašoma `server/discover`?

<details>
<summary>Siūlomi atsakymai</summary>

1. Praneškite apie tai serverio problemų stebėjimo sistemoje ir nurodykite jo versiją, pateikite nedidelį nejautrių duomenų
   įvesties pavyzdį, laukiamą rezultatą, gautą rezultatą ir atkūrimo veiksmus.
2. Įrašas apibūdina serverį, bet nepriklausomai nepatvirtina jo kodo,
   teisių, priežiūros ar suderinamumo.
3. Užklausa tikrina tikrojo serverio nurodomas versijas ir galimybes,
   užuot pasikliovus kliento vietoje sukurtu aptikimo rezultatu.

</details>

Praktikai atlikite [pasirenkamą CSV užduotį](samples/python/README.md), tada
išbandykite patobulinimą, aprašytą skiltyje [Įrankio išplėtimas](#extend-the-tool). Jei pateikiate
pakeitimą, laikykitės tikslinio projekto indėlio teikimo politikos.

## Papildomi ištekliai

- [Python SDK `v2.3.0` šaltinio kodas](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK indėlio teikimo vadovas](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP bendruomenės projektai](https://github.com/topics/model-context-protocol)

## Kas toliau

Ankstesnė tema: [Išplėstinės temos](../05-AdvancedTopics/README.md) |
Pasirenkama praktika: [Vietinis CSV pavyzdys](samples/python/README.md) |
Kita tema: [Ankstyvojo diegimo pamokos](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->