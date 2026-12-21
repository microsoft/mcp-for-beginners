# Turinio saugos skaičiuoklė

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 ir
LangChain4j 1.24.1. MCP klientas aiškiai pasirenka `2026-07-28`, nenaudodamas
pasenusio atsarginio varianto.

Tai pažengusiems skirta pasirenkama
[praktinio įgyvendinimo pamokos](../../../README.md)dalis, kuriai skirkite 60–120
minučių, neįskaitant paruošimo, atsisiuntimų ir debesijos išteklių parengimo. Turėtumėte
gerai mokėti Java, paleisti HTTP MCP serverį ir naudoti aplinkos kintamuosius.
Neprisijungus atliekamiems testams nereikia Azure išteklių; praktinei užduočiai su žiniatinklio programa reikia Microsoft
Foundry modelio diegimo, Azure Content Safety ištekliaus ir veikiančio
skaičiuotuvo serverio. Naudojantis debesijos paslaugomis gali būti taikomi mokesčiai.

Stebėsite, kaip užklausa pereina patikrą, modelį ir skaičiuotuvo įrankį, ir
nustatysite, kurios patikros nepakeičia autentifikavimo ar autorizavimo.
LangChain4j yra Java biblioteka, jungianti modelį su MCP klientu. Galinis
taškas yra adresas, kuriuo programa pasiekia paslaugą. Modelio
diegimas – tai modelis, pasiekiamas paslaugos galiniame taške.

## Sistemos architektūra

Šiame projekte demonstruojama žiniatinklio programa, kuri prieš perduodama naudotojų užklausas skaičiuotuvo paslaugai per Model Context Protocol patikrina turinio saugą (MCP).

![Sekų diagrama, kurioje pavaizduota užklausų patikra, skaičiuotuvo iškvietimai ir atsakymų patikra.](../../../../../../translated_images/lt/plant.b079fed84e945b7c.webp)

Diagramos veiksmas „Rodyti įspėjimą“ nepakankamai aprašo nesaugų atsakymą:
rodomoje saugos analizėje taip pat pateikiamas pažymėtas atsakymo tekstas.

### Kaip tai veikia

1. **Naudotojo įvestis**: Naudotojas žiniatinklio sąsajoje įveda skaičiavimo užklausą
2. **Turinio saugos patikra (Įvesties)**: užklausa analizuojama naudojant Azure Content Safety API
3. **Saugos sprendimas (Įvesties)**:
   - Jei turinys saugus (sunkumui < visose kategorijose esant mažesniam nei 2), užklausa perduodama skaičiuotuvui
   - Jei turinys pažymimas kaip galimai žalingas, procesas sustabdomas ir pateikiamas įspėjimas
4. **Integracija su skaičiuotuvu**: Saugų turinį apdoroja LangChain4j, kuris palaiko ryšį su MCP skaičiuotuvo serveriu
5. **Turinio saugos patikra (išvesties)**: boto atsakymas analizuojamas naudojant Azure Content Safety API
6. **Saugos sprendimas (išvesties)**:
   - Jei boto atsakymas saugus, jis parodomas naudotojui
   - Jei boto atsakymas pažymimas kaip galimai žalingas, atsakymo lauke
     rodomas įspėjimas, tačiau rodomoje saugos analizėje vis tiek pateikiamas
     pažymėtas atsakymo tekstas
7. **Atsakymas**: Rezultatai (jei saugūs) parodomi naudotojui kartu su abiem saugos analizėmis

## Naudokite Model Context Protocol su skaičiuotuvo paslaugomis

Šiame projekte parodoma, kaip naudoti Model Context Protocol (MCP) skaičiuotuvo MCP paslaugoms iš LangChain4j iškviesti. Įgyvendinime naudojamas vietinis MCP serveris, veikiantis 8080 prievade ir teikiantis skaičiuotuvo operacijas.

### Paruoškite Azure Content Safety

Prieš naudodami turinio saugos funkcijas, turite sukurti Azure Content Safety paslaugos išteklių:

1. Prisijunkite prie [Azure portalo](https://portal.azure.com)
2. Spustelėkite „Create a resource“ ir ieškokite „Content Safety“
3. Pasirinkite „Content Safety“ ir spustelėkite „Create“
4. Įveskite unikalų ištekliaus pavadinimą
5. Pasirinkite prenumeratą ir išteklių grupę (arba sukurkite naują)
6. Pasirinkite palaikomą regioną (žr. [Regionų prieinamumas](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) daugiau informacijos)
7. Pasirinkite tinkamą kainodaros planą
8. Spustelėkite „Create“, kad įdiegtumėte išteklių
9. Baigę diegti, spustelėkite „Go to resource“
10. Kairiojoje srityje, skiltyje „Resource Management“, pasirinkite „Keys and Endpoint“
11. Nukopijuokite vieną iš raktų ir galinio taško URL – jų reikės kitame veiksme

### Konfigūruokite aplinkos kintamuosius

Nustatykite Microsoft Foundry modelio galinį tašką, API raktą ir esamą
diegimo pavadinimą terminale, kuriame paleisite programą. Toliau pateiktas
pavyzdys skirtas PowerShell; vietoje rezervuotų reikšmių įrašykite savąsias ir niekada neįkelkite raktų į saugyklą:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

POSIX apvalkale naudokite `export` vietoj to:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Turinio saugos funkcijoms nustatykite:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Programai reikia galiojančių prisijungimo duomenų. Jei nenurodytos Content Safety nuostatos,
naudojamos rezervuotos reikšmės, kurios neleidžia autentifikuotis; nenurodžius
modelio galinio taško programa taip pat nepasileidžia. Nekopijuokite paslapčių į užklausas ir
nesidalykite terminalo išvestimi, kurioje jų yra.

### Paleiskite MCP skaičiuotuvo serverį

Atskirame terminale vadovaukitės
[Java skaičiuotuvo serverio instrukcijomis](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
serveriui surinkti ir paleisti localhost:8080. Naudodami programą palikite jį
veikti. Klientas jungiasi prie `http://127.0.0.1:8080/mcp` naudodamas Streamable
HTTP.

## Projekto aprašas

Šiame projekte demonstruojama Model Context Protocol (MCP) integracija su LangChain4j skaičiuotuvo paslaugoms iškviesti. Pagrindinės funkcijos:

- MCP naudojimas prisijungti prie skaičiuotuvo paslaugos ir atlikti pagrindines matematines operacijas
- Dviejų lygių turinio saugos patikra – tikrinamos ir naudotojų užklausos, ir boto atsakymai
- Integracija su įdiegtu Microsoft Foundry modeliu per LangChain4j
- MCP naudojamas Streamable HTTP transportas (LangChain4j `StreamableHttpMcpTransport`)
- Sukurta naudojant Java 25 LTS, Spring Boot 4.1.2 ir LangChain4j 1.24.1

## Kūrimas ir testavimas

```powershell
mvn clean verify
```

Vykdykite šią komandą iš `04-PracticalImplementation/samples/java/containerapp` ir
tikėkitės Maven `BUILD SUCCESS`. Jei Maven arba Java nerandama, patikrinkite
įdiegtas versijas ir terminalo `PATH`; jei nepavyksta atsisiųsti priklausomybių, patikrinkite
ryšį su registru ir, išsiaiškinę klaidos priežastį, bandykite dar kartą.

Neprisijungus atliekami testai paleidžia vietinį testų serverį ir patikrina, ar MCP klientas gali
aptikti, išvardyti ir iškviesti įrankius naudodamas reikiamą versiją ir HTTP antraštes.
Kituose testuose modelis ir Content Safety paslaugos pakeičiami bandomaisiais pakaitalais,
kad būtų galima patikrinti įvesties ir išvesties patikrą nenaudojant Azure. Skaičiuotuvo
įrankių sąrašas yra nekintamas; klientas neseka įrankių sąrašo pakeitimų.

Microsoft Entra ID yra Microsoft tapatybės ir prieigos valdymo paslauga.
Tiesioginiam Content Safety naudojimui, Microsoft Foundry modelio iškvietimams, Entra ID ir Azure
diegimui reikalingi atskiri prisijungimo duomenys, todėl kiekvieną iš jų reikia patikrinti atskirai.
Žiniatinklio programa pagal numatytuosius nustatymus susieja adresą su `127.0.0.1` ; prieš pasiekdami ją iš kitų įrenginių, įvertinkite autentifikavimą ir
HTTP apsaugos priemones.

## Content Safety integracija

Projektas tikrina ir naudotojų įvestį, ir sistemos atsakymus:

1. **Įvesties patikra**: Prieš apdorojant visas naudotojų užklausas tikrinama, ar jose nėra žalingo turinio kategorijų, pavyzdžiui, neapykantos kalbos, smurto, savęs žalojimo ir seksualinio turinio.

2. **Išvesties patikra**: Sistema tikrina sugeneruotus atsakymus naudodama
   tuos pačius turinio saugos filtrus. Analizėje pateikiamas tikrintas tekstas,
   įskaitant pažymėtus atsakymus.

Patikra sumažina riziką, bet negarantuoja, kad visas žalingas turinys bus
aptiktas. Įvertinkite paslaugos kategorijas ir slenksčius pagal savo naudojimo atvejį.

## Žiniatinklio klientas

Programoje yra patogi žiniatinklio sąsaja, leidžianti naudotojams sąveikauti su turinio saugos skaičiuotuvo sistema:

### Žiniatinklio sąsajos funkcijos

- Paprasta ir intuityvi forma skaičiavimo užklausoms įvesti
- Dviejų lygių turinio saugos patikra (įvesties ir išvesties)
- Tiesioginis užklausos ir atsakymo saugos būsenos grįžtamasis ryšys
- Spalvomis pažymėti saugos indikatoriai, kuriuos lengva suprasti
- Tvarkingas, įvairiems įrenginiams pritaikytas dizainas
- Saugių užklausų pavyzdžiai naudotojams

### Naudokite žiniatinklio klientą

1. Paleiskite programą:
   ```sh
   mvn spring-boot:run
   ```

2. Atidarykite naršyklę ir eikite į `http://localhost:8087`

3. Pateiktame teksto lauke įveskite skaičiavimo užklausą (pvz., „Apskaičiuokite 24,5 ir 17,3 sumą“)

4. Spustelėkite „Submit“, kad užklausa būtų apdorota

5. Peržiūrėkite rezultatus, kuriuose bus:
   - jūsų užklausos turinio saugos analizė
   - apskaičiuotas rezultatas (jei užklausa saugi)
   - boto atsakymo turinio saugos analizė
   - visi saugos įspėjimai, jei buvo pažymėta įvestis arba išvestis

Pateikus pirmiau nurodytą pavyzdį, sėkmingame atsakyme turėtų būti rezultatas `41.8`
ir abi saugos analizės. Modelio formuluotė gali skirtis. Jei nepavyksta paleisti,
patikrinkite aplinkos kintamuosius ir įsitikinkite, kad skaičiuotuvas veikia
8080 prievade. Jei nepavyksta atlikti patikros arba iškviesti modelio, patikrinkite atitinkamą galinį tašką,
diegimą, prisijungimo duomenis ir prieigą prie paslaugos; dalydamiesi klaidomis
neatskleiskite prisijungimo duomenų. Kiekviename terminale paspauskite Ctrl+C, kad sustabdytumėte abu vietinius procesus.
Baigę ištrinkite visus debesijos išteklius, sukurtus tik šiai užduočiai.

## Patikrinkite ir tęskite

**Patikrinkite:** Ar sėkminga įvesties patikra reiškia, kad sugeneruotas atsakymas yra saugus
arba kad naudotojui leidžiama iškviesti įrankį? Ne. Programa atskirai tikrina
atsakymą, o patikra nesuteikia leidimo ir negarantuoja
saugumo.

Programa patikrina užklausą, apdoroja priimtą įvestį naudodama modelį ir skaičiuotuvą,
o tada patikrina atsakymą. Šis pavyzdys yra vietinė demonstracija, o ne
gamybinė saugumo riba.
Grįžkite į [pamokos užduotį](../../../README.md#exercise) arba tęskite ir peržiūrėkite
[geriausią praktiką](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->