# MCP saugumo geriausios praktikos

Ši pamoka skirta [2026-07-28 MCP specifikacijai][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Lygis:** Vidutinio ir aukštesnio lygio informacinė medžiaga. **Numatoma trukmė:** 30 minučių,
neįskaitant parengimo.

**Būtinosios žinios:** Pirmiausia užbaikite [saugumo pamoką](./README.md) .
**JWT** yra prieigos raktų formatas, kuriame pateikiamos deklaracijos; jo auditorija nurodo numatytą
paslaugą, o jo apimtis nurodo leidžiamas operacijas. Sąvokos
[pažengusiesiems](./README.md#terms-for-the-advanced-references) paaiškina MRTR,
PKCE ir klientų registraciją.

## Mokymosi tikslai

Perskaitę šią informacinę medžiagą galėsite:

- Atskirti prieigos raktų tikrinimą, būsenos nuosavybę ir įrankių turinio patikras.
- Pasirinkti, kurie saugumo kontrolinio sąrašo skyriai taikomi serverio peržiūrai.

## Pasirinkite peržiūros kelią

Pradėkite nuo prieigos raktų saugumo, būsenos identifikatorių, DI specifinių grėsmių ir leidimų
(1–4 skyriai). 5–12 skyriai apima pasirenkamas veiklos ir įmonės
praktikas. Kiekvienai kontrolei nustatykite, kuris komponentas ją įgyvendina, ir kokius
įrodymus tikrintumėte; vien kontrolinis sąrašas serverio neapsaugo.

**Patikrinkite:** Jei skambinantysis pateikia galiojantį prieigos raktą, skirtą kitam serveriui, ar
šis serveris turėtų jį priimti? Ne. Prieigos raktas turi būti išduotas šiam serveriui ir atitikti jo
autorizacijos reikalavimus, įskaitant visas privalomas apimtis.

> **Svarbu:** Šiame dokumente atsižvelgiama į
> [2026-07-28 MCP specifikaciją](https://modelcontextprotocol.io/specification/2026-07-28/)
> ir oficialiąsias
> [MCP saugumo geriausias praktikas](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Vadovaukitės [autorizacijos specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [dabartiniu užklausų modelio kontroliniu sąrašu](./README.md#secure-the-current-request-model).
Naudokite [veikiantį autorizacijos pavyzdį](./samples/cimd-dcr-auth/README.md) ir
praktikuokite kiekvienos užklausos JWT tikrinimą bei konkrečiai operacijai skirtas apimtis.

## Dabartinės protokolo ribos

MCP `2026-07-28` yra būsenos neturintis protokolas: nėra `initialize`protokolo seanso antraščių ar
atskiro GET srauto. Galimybes atraskite naudodami `server/discover` ir siųskite
rezervuotus `_meta` laukus su kiekviena užklausa. Naudodami HTTP, atkartokite versiją,
metodą ir įvardytą operaciją lauke `MCP-Protocol-Version`, `Mcp-Method`, ir
`Mcp-Name`. Patikrinkite `Host` ir esantį `Origin`.

Rezultatai turi `resultType`; nuo skambinančiojo priklausančius podėlio nurodymus laikykite privačiais ir
iš naujo autorizuokite podėlyje saugomų duomenų skaitymą. Papildoma įvestis naudoja MRTR, o ne nepriklausomas
serverio inicijuojamas užklausas. Susiekite vientisumo apsaugotą `requestState` su
skambinančiuoju, pradine operacija ir galiojimo pabaigos laiku; pakartotines užklausas autorizuokite iš naujo ir, kai reikia, užtikrinkite
vienkartinį naudojimą.

## 🏔️ Praktiniai saugumo mokymai

Norint įgyti praktinės įgyvendinimo patirties, rekomenduojame **[MCP saugumo viršūnių susitikimo praktinį seminarą („Sherpa“)](https://azure-samples.github.io/sherpa/)** – išsamią vedamą ekspediciją, skirtą MCP serverių apsaugai „Azure“ aplinkoje. Seminare aptariamos visos OWASP MCP Top 10 rizikos, taikant metodiką „pažeidžiamas → išnaudojamas → pataisomas → patvirtinamas“.

Visos šiame dokumente aprašytos praktikos atitinka **[OWASP MCP Azure saugumo vadovą](https://microsoft.github.io/mcp-azure-security-guide/)** kuriame pateikiamos „Azure“ specifinės įgyvendinimo gairės.

## Esminės MCP įgyvendinimo saugumo praktikos

Model Context Protocol kelia unikalių saugumo iššūkių, kurie peržengia
tradicinės programinės įrangos saugumo ribas. Šios praktikos apima pagrindinius
reikalavimus ir MCP specifines grėsmes, įskaitant komandų injekciją, įrankių
užnuodijimą, būsenos identifikatorių užgrobimą, painiojo tarpininko problemas ir prieigos raktų
perdavimo pažeidžiamumus.

### **PRIVALOMI saugumo reikalavimai** 

**Svarbiausi MCP specifikacijos reikalavimai:**

> **NEGALI**: MCP serveriai **NEGALI** priimti jokių prieigos raktų, kurie nebuvo aiškiai išduoti MCP serveriui
> 
> **PRIVALO**: MCP serveriai, įgyvendinantys autorizaciją, **PRIVALO** patikrinti VISAS gaunamas užklausas
>  
> **NEGALI**: MCP serveriai **NEGALI** laikyti būsenos identifikatoriaus turėjimo tapatybės patvirtinimu
>
> **PRIVALO**: MCP tarpiniai serveriai, naudojantys statinį trečiosios šalies kliento ID, **PRIVALO**
> gauti kiekvieno MCP kliento sutikimą prieš persiųsdami autorizacijos užklausą

---

## 1. **Prieigos raktų saugumas ir autentifikavimas**

**Autentifikavimo ir autorizacijos kontrolės priemonės:**
   - **Griežta autorizacijos peržiūra**: Atlikite išsamų MCP serverio autorizacijos logikos auditą, kad užtikrintumėte, jog prie išteklių prieina tik numatyti naudotojai ir klientai
   - **Išorinio tapatybės teikėjo integravimas**: Naudokite patikimus tapatybės teikėjus, pvz., „Microsoft Entra ID“, užuot kūrę pasirinktinį autentifikavimą
   - **Prieigos rakto auditorijos tikrinimas**: Visada patikrinkite, ar prieigos raktai buvo aiškiai išduoti jūsų MCP serveriui – niekada nepriimkite ankstesnių paslaugų prieigos raktų
   - **Tinkamas prieigos raktų gyvavimo ciklas**: Įgyvendinkite saugų prieigos raktų keitimą, galiojimo pabaigos taisykles ir apsaugą nuo pakartotinio jų panaudojimo
   - **Išteklių aptikimas**: Skelbkite RFC 9728 metaduomenis ir `resource_metadata`
     užklausą; įtraukite RFC 8707 `resource` į autorizacijos ir prieigos rakto užklausas
   - **Leidėjo susiejimas**: Registracijas ir prieigos raktus saugokite pagal leidėją ir
     iš naujo registruokite, kai pasirenkamas naujas autorizacijos serveris

**Apsaugota prieigos raktų saugykla:**
   - Visiems slaptiems duomenims naudokite „Azure Key Vault“ ar panašias saugias įgaliojimų saugyklas
   - Šifruokite prieigos raktus ir saugomus, ir perduodamus
   - Reguliariai keiskite įgaliojimus ir stebėkite, ar nėra neteisėtos prieigos

## 2. **Būsenos identifikatorių ir transportavimo saugumas**

**Saugus programos būsenos valdymas:**

- **Nepermatomi būsenos identifikatoriai**: Naudokite saugius, nedeterministinius identifikatorius
   programos būsenai, kuri išlieka tarp užklausų
- **Susiejimas su konkrečiu naudotoju**: Susiekite identifikatorius serverio pusėje su autentifikuotu
   subjektu ir atmeskite pakartotinį naudojimą tarp naudotojų
- **Gyvavimo ciklo valdymas**: Nustatykite identifikatorių galiojimo pabaigą ir panaikinkite juos, kad apribotumėte pažeidžiamumo
   laikotarpį
- **Kiekvienos užklausos autorizavimas**: Niekada nelaikykite būsenos identifikatoriaus autentifikavimu;
   autorizuokite kiekvieną užklausą, kurioje jis pateikiamas

**Transporto lygmens saugumas:**

- Gamybinėje aplinkoje nuotoliniams HTTP transportams reikalaukite HTTPS
- Vietiniams stdio serveriams naudokite procesų izoliavimą ir aplinkos įgaliojimus
- Konfigūruokite šiuolaikinį TLS, tinkamai keisdami ir tikrindami sertifikatus

## 3. **DI specifinių grėsmių apsauga** 🤖

**Apsauga nuo komandų injekcijos:**
   - **„Microsoft Prompt Shields“**: Įdiekite DI „Prompt Shields“, kad būtų galima geriau aptikti ir filtruoti kenkėjiškas instrukcijas
   - **Įvesties tikrinimas**: Patikrinkite argumentus ir taikykite autorizaciją; vien įvesties tikrinimas neapsaugo nuo visų komandų injekcijos ar painiojo tarpininko atakų
   - **Turinio ribos**: Įrankio išvestį, išteklių tekstą ir metaduomenis laikykite
     nepatikimais duomenimis. Skyrikliai ir klasifikatoriai nėra autorizacijos kontrolės priemonės

**Apsauga nuo įrankių užnuodijimo:**
   - **Įrankių metaduomenų tikrinimas**: Įgyvendinkite įrankių apibrėžčių vientisumo patikras ir stebėkite netikėtus pakeitimus
   - **Dinaminė įrankių stebėsena**: Stebėkite vykdymo aplinkos elgseną ir nustatykite įspėjimus apie netikėtus vykdymo šablonus
   - **Patvirtinimo darbo eigos**: Reikalaukite aiškaus naudotojo patvirtinimo dėl įrankių pakeitimų ir galimybių keitimo

## 4. **Prieigos kontrolė ir leidimai**

**Mažiausiųjų privilegijų principas:**
   - Suteikite MCP serveriams tik tas minimalias teises, kurių reikia numatytoms funkcijoms
   - Įgyvendinkite vaidmenimis pagrįstą prieigos kontrolę (RBAC) su detaliais leidimais
   - Reguliariai peržiūrėkite leidimus ir nuolat stebėkite, ar privilegijos nedidinamos

**Vykdymo aplinkos leidimų kontrolė:**
   - Taikykite išteklių apribojimus, kad išvengtumėte išteklių išeikvojimo atakų
   - Įrankių vykdymo aplinkas izoliuokite konteineriais  
   - Apribokite prieigą prie failų sistemos po kanonizavimo ir simbolinių nuorodų išsprendimo;
     aiškūs kelio argumentai ir išteklių URI nesuteikia leidimo
   - Administracinėms funkcijoms įgyvendinkite prieigą tik tada, kai jos reikia

## 5. **Turinio sauga ir stebėsena**

**Turinio saugos įgyvendinimas:**
   - **„Azure Content Safety“ integravimas**: Naudokite „Azure Content Safety“, kad aptiktumėte žalingą turinį, apsaugos priemonių apėjimo bandymus ir politikos pažeidimus
   - **Elgsenos analizė**: Įgyvendinkite vykdymo aplinkos elgsenos stebėseną, kad aptiktumėte MCP serverio ir įrankių vykdymo anomalijas
   - **Išsamus registravimas**: Registruokite visus autentifikavimo bandymus, įrankių iškvietimus ir saugumo įvykius, saugodami duomenis apsaugotai nuo klastojimo

**Nuolatinė stebėsena:**
   - Įspėjimai realiuoju laiku apie įtartinus šablonus ir neteisėtos prieigos bandymus  
   - Integravimas su SIEM sistemomis, kad saugumo įvykiai būtų valdomi centralizuotai
   - Reguliariai audituokite MCP įgyvendinimus ir atlikite jų įsiskverbimo bandymus

## 6. **Tiekimo grandinės saugumas**

**Komponentų tikrinimas:**
   - **Priklausomybių pažeidžiamumų paieška**: Visoms programinės įrangos priklausomybėms ir DI komponentams naudokite automatizuotą pažeidžiamumų paiešką
   - **Kilmės patvirtinimas**: Patikrinkite modelių, duomenų šaltinių ir išorinių paslaugų kilmę, licencijas ir vientisumą
   - **Pasirašyti paketai**: Naudokite kriptografiškai pasirašytus paketus ir prieš diegdami patikrinkite jų parašus

**Saugus kūrimo konvejeris:**
   - **„GitHub Advanced Security“**: Įgyvendinkite paslapčių paiešką, priklausomybių analizę ir statinę „CodeQL“ analizę
   - **CI/CD saugumas**: Integruokite saugumo tikrinimą į automatizuotus diegimo konvejerius
   - **Artefaktų vientisumas**: Įgyvendinkite diegiamų artefaktų ir konfigūracijų kriptografinį tikrinimą

## 7. **„OAuth“ saugumas ir painiojo tarpininko prevencija**

**„OAuth 2.1“ įgyvendinimas:**

- **PKCE**: Naudokite autorizacijos kodo srautą su **S256**
- **Klientų registracija**: Pirmenybę teikite „Client ID Metadata Documents“ arba
  išankstinei registracijai; pasenusią dinaminę klientų registraciją naudokite tik kaip
  suderinamumo atsarginį variantą
- **Aiškus sutikimas**: MCP tarpiniai serveriai, naudojantys statinį trečiosios šalies kliento ID, privalo
  gauti kiekvieno MCP kliento sutikimą prieš persiųsdami autorizacijos užklausą
- **Peradresavimo URI tikrinimas**: Reikalaukite tiksliai sutampančių peradresavimo URI ir kliento ID
- **Atsakymo leidėjas**: Palyginkite pateiktą RFC 9207 `iss` tiksliai su
  patvirtintu leidėju, užregistruotu prieš peradresavimą, net jei jis nebuvo skelbiamas.
  Atmeskite trūkstamą `iss` kai apie palaikymą buvo paskelbta, dar prieš keisdamiesi kodu
- **CIMD ir SSRF apsauga aptikimo metu**: Patikrinkite metaduomenų tapatybę ir peradresavimo URI.
  Apribokite siunčiamą srautą, išspręstus IP adresus, peradresavimus, DNS pakeitimus, atsakymų dydžius ir
  skirtuosius laikus; nemanykite, kad HTTPS URL saugu gauti

### Pastabos apie senąsias funkcijas

[Roots, Sampling, Logging ir DCR yra pasenusios](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
bet iš šios redakcijos nepašalintos. Pirmenybę teikite aiškiems kelio argumentams su apribota aplinka,
tiesioginėms teikėjų API, stderr/OpenTelemetry ir CIMD arba išankstinei registracijai.
Jei protokolo registravimas paliekamas, kiekvienoje užklausoje nustatykite `io.modelcontextprotocol/logLevel` į
užklausos `_meta`; nenaudokite nuolatinio registravimo lygio nustatymo.

**Tarpinio serverio saugumas:**

- Užkirskite kelią autorizacijos apėjimui išnaudojant statinį kliento ID
- Įgyvendinkite tinkamas sutikimo darbo eigas prieigai prie trečiųjų šalių API
- Stebėkite, ar nevagiami autorizacijos kodai ir neteisėtai neprieinama prie API

## 8. **Reagavimas į incidentus ir atkūrimas**

**Greito reagavimo galimybės:**
   - **Automatizuotas reagavimas**: Įgyvendinkite automatizuotas įgaliojimų keitimo ir grėsmių izoliavimo sistemas
   - **Grąžinimo į ankstesnę būseną procedūros**: Galimybė greitai grįžti prie žinomų gerų konfigūracijų ir komponentų
   - **Teismo ekspertizės galimybės**: Išsamios audito sekos ir registravimo duomenys incidentams tirti

**Komunikacija ir koordinavimas:**
   - Aiškios saugumo incidentų eskalavimo procedūros
   - Integravimas su organizacijos reagavimo į incidentus komandomis
   - Reguliarios saugumo incidentų simuliacijos ir pratybos prie stalo

## 9. **Atitiktis ir valdymas**

**Teisės aktų reikalavimų laikymasis:**
   - Užtikrinkite, kad MCP įgyvendinimai atitiktų konkrečios pramonės šakos reikalavimus (GDPR, HIPAA, SOC 2)
   - Įgyvendinkite DI duomenų tvarkymo duomenų klasifikavimo ir privatumo kontrolės priemones
   - Tvarkykite išsamią atitikties audito dokumentaciją

**Pakeitimų valdymas:**
   - Taikykite oficialius saugumo peržiūros procesus visiems MCP sistemos pakeitimams
   - Naudokite konfigūracijos pakeitimų versijų kontrolę ir patvirtinimo darbo eigas
   - Reguliariai vertinkite atitiktį ir analizuokite spragas

## 10. **Pažangios saugumo kontrolės priemonės**

**Nulinio pasitikėjimo architektūra:**
   - **Niekada nepasitikėkite, visada tikrinkite**: Nuolat tikrinkite naudotojus, įrenginius ir ryšius
   - **Mikrosegmentavimas**: Detalios tinklo kontrolės priemonės, izoliuojančios atskirus MCP komponentus
   - **Sąlyginė prieiga**: Rizika pagrįstos prieigos kontrolės priemonės, prisitaikančios prie esamo konteksto ir elgsenos

**Vykdymo aplinkos programų apsauga:**
   - **Savigynos vykdymo aplinkos programa (RASP)**: Įdiekite RASP metodus, kad grėsmės būtų aptinkamos realiuoju laiku
   - **Programų našumo stebėsena**: Stebėkite našumo anomalijas, kurios gali rodyti atakas
   - **Dinaminės saugumo politikos**: Įgyvendinkite saugumo politikas, prisitaikančias prie esamos grėsmių aplinkos

## 11. **Integravimas į „Microsoft“ saugumo ekosistemą**

**Visapusiškas „Microsoft“ saugumas:**
   - **„Microsoft Defender for Cloud“**: MCP darbo krūvių debesijos saugumo būsenos valdymas
   - **„Azure Sentinel“**: Debesijos SIEM ir SOAR galimybės pažangiam grėsmių aptikimui
   - **„Microsoft Purview“**: DI darbo eigų ir duomenų šaltinių duomenų valdymas ir atitiktis

**Tapatybės ir prieigos valdymas:**
   - **„Microsoft Entra ID“**: Įmonės tapatybės valdymas su sąlyginės prieigos politikomis
   - **Privilegijuotų tapatybių valdymas (PIM)**: Prieiga tik tada, kai jos reikia, ir patvirtinimo darbo eigos administravimo funkcijoms
   - **Tapatybės apsauga**: Rizika pagrįsta sąlyginė prieiga ir automatizuotas reagavimas į grėsmes

## 12. **Nuolatinė saugumo raida**

**Naujausios informacijos sekimas:**
   - **Specifikacijos stebėsena**: Reguliariai peržiūrėkite MCP specifikacijos atnaujinimus ir saugumo gairių pakeitimus
   - **Grėsmių žvalgyba**: Integruokite DI specifinių grėsmių informacijos srautus ir kompromitavimo požymius
   - **Saugumo bendruomenės įsitraukimas**: Aktyviai dalyvaukite MCP saugumo bendruomenėje ir pažeidžiamumų atskleidimo programose

**Prisitaikantis saugumas:**
   - **Mašininio mokymosi saugumas**: Naudokite mašininiu mokymusi pagrįstą anomalijų aptikimą naujiems atakų modeliams nustatyti
   - **Prognozinė saugumo analizė**: Įgyvendinkite prognozinius modelius, kad grėsmės būtų nustatomos iš anksto
   - **Saugumo automatizavimas**: Automatiškai atnaujinkite saugumo politikas pagal grėsmių žvalgybos duomenis ir specifikacijos pakeitimus

---

## **Svarbiausi saugumo ištekliai**

### **Oficiali MCP dokumentacija**
- [MCP specifikacija (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Geriausios MCP saugumo praktikos](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP autorizavimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP saugumo ištekliai**
- [OWASP MCP „Azure“ saugumo vadovas](https://microsoft.github.io/mcp-azure-security-guide/) - Išsamus OWASP MCP 10 svarbiausių rizikų sąrašas ir įgyvendinimas „Azure“
- [OWASP MCP 10 svarbiausių rizikų](https://owasp.org/www-project-mcp-top-10/) - Oficialios OWASP MCP saugumo rizikos
- [MCP saugumo aukščiausiojo lygio susitikimo praktinės dirbtuvės (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktiniai MCP saugumo mokymai, skirti „Azure“

### **„Microsoft“ saugumo sprendimai**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Security](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Saugumo standartai**
- [OAuth 2.0 saugumo geriausios praktikos (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 10 svarbiausių didžiųjų kalbos modelių rizikų](https://genai.owasp.org/)
- [NIST dirbtinio intelekto rizikos valdymo sistema](https://www.nist.gov/itl/ai-risk-management-framework)

### **Įgyvendinimo vadovai**
- [„Azure API Management“ MCP autentifikavimo šliuzas](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID su MCP serveriais](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Saugumo įspėjimas:** MCP saugumo praktika sparčiai keičiasi. Visada patikrinkite
> pagal galiojančią [MCP specifikaciją](https://modelcontextprotocol.io/specification/2026-07-28/)
> ir [oficialią saugumo dokumentaciją](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> prieš įgyvendindami.

## Svarbiausia

Žetonų tikrinimas, prieigos sprendimai, būsenos nuosavybės patikros ir turinio
tikrinimas apsaugo skirtingas ribas. Nė viena iš šių priemonių nepakeičia kitų.

## Kas toliau

- Ankstesnis: [Saugumo trumpa atmintinė](./mcp-best-practices.md)
- Pasirinktinai toliau: [MCP saugumo kontrolės priemonės](./mcp-security-controls.md)
- Grįžti į: [Saugumo modulio apžvalga](./README.md)
- Tęskite pagrindinę mokymosi seką: [Paprastas autentifikavimas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->