# Trumpasis MCP saugumo žinynas

Ši pamoka skirta [2026-07-28 MCP specifikacijai][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Lygis:** Vidutinio lygio žinynas. **Numatoma trukmė:** 30 minučių, neįskaitant
paruošimo.

**Būtinos žinios:** Pirmiausia užbaikite [saugumo pamoką](./README.md) .
prieigos raktas **auditorija** nurodo paslaugą, kuriai jis skirtas; jo **apimtis**
nurodo leidžiamą operaciją. OAuth ir užklausų terminus rasite [išplėstinių terminų skyriuje](./README.md#terms-for-the-advanced-references)
.

## Mokymosi tikslai

Perskaitę šį žinyną galėsite:

- Atpažinti įrankio autentifikavimo, autorizavimo ir įvesties apdorojimo patikras.
- Paaiškinti, kodėl būsenos identifikatorius ar turinio filtras nesuteikia leidimo.

## Kaip naudotis šiuo žinynu

Pirmą kartą peržiūrėdami daugiausia dėmesio skirkite privalomoms kontrolės priemonėms, įvesties tikrinimui,
autentifikavimui ir programos būsenai. Likę skyriai – tai pasirenkamos
idėjos sudėtingesnėms diegimo aplinkoms, o ne produktų, kuriuos privalote įdiegti, sąrašas.
Pavyzdžiui, jei įrankis skaito failą, patikrinkite, ar skambinantysis turi teisę jį skaityti
ir ar galutinis kelias lieka leidžiamame kataloge.

**Patikrinkite:** Ar nenuspėjamas failo identifikatorius yra pakankamas pagrindas leisti skaityti?
Ne. Kiekvienos užklausos metu patikrinkite skambinantįjį ir jo prieigą prie konkretaus failo.
Išsamesnei peržiūrai naudokite [kontrolės priemonių žinyną](./mcp-security-controls.md) .

Šiame išsamiame vadove aprašoma svarbiausia saugumo geriausia praktika, skirta
Model Context Protocol sistemoms įgyvendinti (MCP) pagal
**2026-07-28 MCP specifikaciją** ir dabartinius pramonės standartus. Ši
praktika apima tiek tradicines saugumo problemas, tiek konkrečias dirbtinio intelekto grėsmes,
būdingas MCP diegimo aplinkoms.

Protokolo reikalavimų šaltiniais laikykite [MCP `2026-07-28` specifikaciją](https://modelcontextprotocol.io/specification/2026-07-28/),
[autorizavimo reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ir [oficialias saugumo gaires](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
.

## Dabartinis užklausų modelis

Kiekvienoje užklausoje siųskite rezervuotą protokolo versiją, kliento tapatybę ir galimybes.
`_meta` kiekvienoje užklausoje. HTTP taip pat reikalauja `MCP-Protocol-Version`,
`Mcp-Method`ir `Mcp-Name` įvardytoms operacijoms. Naudokite `server/discover`;
– nėra rankos paspaudimo ar protokolo seanso. Prieš nukreipdami užklausą patikrinkite Host ir Origin. Naudokite
ir privačiosios talpyklos nurodymus nuo skambinančiojo priklausomiems duomenims. `resultType` ir privačiosios talpyklos nurodymus nuo skambinančiojo priklausomiems duomenims.

Papildomai įvesties informacijai naudokite MRTR, pakartotinai autorizuokite kiekvieną bandymą ir susiekite apsaugotus
`requestState` su atitinkamu subjektu, operacija ir galiojimo pabaigos laiku. Įrankio išvestį ir
išteklių tekstą laikykite nepatikimais duomenimis. Programos būsenai naudokite aiškius argumentus ir su subjektu susietus
identifikatorius, o ne ryšį. Žr.
[visą užklausų modelio kontrolinį sąrašą](./README.md#secure-the-current-request-model)
ir [autorizavimo pavyzdį](./samples/cimd-dcr-auth/README.md).

## Kritiniai saugumo reikalavimai

### Privalomos saugumo kontrolės priemonės (PRIVALOMI reikalavimai)

1. **Prieigos raktų tikrinimas**: MCP serveriai **NEGALI** priimti jokių prieigos raktų, kurie nebuvo aiškiai išduoti pačiam MCP serveriui
2. **Autorizavimo tikrinimas**: Autorizavimą įgyvendinantys MCP serveriai **PRIVALO** patikrinti VISAS gaunamas užklausas
3. **Naudotojo sutikimas**: MCP tarpiniai serveriai, naudojantys statinius trečiųjų šalių klientų ID, **PRIVALO** gauti aiškų kiekvieno MCP kliento sutikimą prieš persiųsdami autorizavimo eigą
4. **Būsenos identifikatoriaus saugumas**: MCP serveriai **NEGALI** laikyti vien
	programos būsenos identifikatoriaus turėjimo autentifikavimu ir **PRIVALO** autorizuoti kiekvieną
	užklausą, kurioje jis naudojamas

## Pagrindinė saugumo praktika

### 1. Įvesties tikrinimas ir valymas
- **Įvesties tikrinimas**: Tikrinkite įrankio argumentus pagal schemas ir verslo taisykles. Gauto turinio nelaikykite patikimu; vien tikrinimas negali užkirsti kelio visoms raginimų injekcijoms.
- **Parametrų schemos taikymas**: Griežtai tikrinkite visų įrankio parametrų ir API įvesčių JSON schemas
- **Turinio filtravimas**: Kai tinkama, naudokite aptikimo įrankius, pavyzdžiui, „Microsoft Prompt Shields“ ir „Azure Content Safety“; sėkmingas patikrinimas negarantuoja, kad turinys saugus
- **Išvesties valymas**: Prieš pateikdami naudotojams ar tolesnėms sistemoms, patikrinkite ir išvalykite visas modelio išvestis

### 2. Pažangus autentifikavimas ir autorizavimas  
- **Išoriniai tapatybės teikėjai**: Autentifikavimą perduokite patikimiems tapatybės teikėjams, (pvz., „Microsoft Entra ID“ ar „OAuth 2.1“ teikėjams,) užuot kūrę pasirinktinį autentifikavimą
- **Klientų registravimas**: Pirmenybę teikite klientų ID metaduomenų dokumentams arba išankstiniam registravimui; pasenusį dinaminį klientų registravimą naudokite tik suderinamumui užtikrinti
- **OAuth aptikimas**: Skelbkite RFC 9728 išteklių metaduomenis ir
  `resource_metadata` iššūkį. Įtraukite RFC 8707 `resource` į autorizavimo
  ir prieigos rakto užklausas
- **PKCE ir atsakymo tikrinimas**: Naudokite S256. Jei RFC 9207 `iss`
  yra, tiksliai palyginkite jo reikšmę prieš apsikeisdami prieigos raktu, net jei apie jį nepranešta;
  jei palaikymas buvo paskelbtas, `iss` bet jo nėra, užklausą atmeskite
- **Pagal išdavėją susieti kredencialai**: Susiekite registracijas ir prieigos raktus su išdavėju;
  pasikeitus autorizavimo serveriui, registruokite iš naujo
- **Metaduomenų gavimas**: Taikykite CIMD tapatybės/peradresavimų tikrinimo ir SSRF
  kontrolės priemones išspręstiems adresams, peradresavimams, DNS pakeitimams, dydžiams ir skirties laikams
- **Smulkiai apibrėžti leidimai**: Įgyvendinkite detalius, konkretiems įrankiams skirtus leidimus, laikydamiesi mažiausių privilegijų principo
- **Prieigos raktų gyvavimo ciklo valdymas**: Naudokite trumpalaikius prieigos raktus, saugiai juos atnaujinkite ir tinkamai tikrinkite jų auditoriją
- **Daugiafaktorė autentifikacija**: Reikalaukite MFA administratorių prieigai; paslaugų darbo krūviams naudokite tinkamus neinteraktyvius kredencialus

### 3. Saugūs ryšio protokolai
- **Transporto lygmens sauga**: Naudokite HTTPS ir tinkamai tikrinkite sertifikatus
	nuotoliniam MCP ryšiui per HTTP; vietiniams stdio serveriams naudokite procesų izoliavimą ir aplinkos
	kredencialus
- **Visapusis šifravimas**: Itin jautriems perduodamiems ir saugomiems duomenims taikykite papildomus šifravimo sluoksnius
- **Sertifikatų valdymas**: Tinkamai valdykite sertifikatų gyvavimo ciklą ir automatizuokite jų atnaujinimą
- **Protokolo versijos taikymas**: Naudokite MCP `2026-07-28`, kiekvienoje užklausoje pateikite reikiamus
	versijos metaduomenis ir atmeskite nepalaikomas versijas

### 4. Pažangus spartos ribojimas ir išteklių apsauga
- **Kelių lygmenų spartos ribojimas**: Ribokite spartą pagal naudotoją, kredencialą,
  operaciją, įrankį ir išteklių, kad išvengtumėte piktnaudžiavimo
- **Adaptyvusis spartos ribojimas**: Naudokite mašininio mokymosi pagrindu veikiantį spartos ribojimą, prisitaikantį prie naudojimo šablonų ir grėsmių požymių
- **Išteklių kvotų valdymas**: Nustatykite tinkamas skaičiavimo išteklių, atminties naudojimo ir vykdymo trukmės ribas
- **DDoS apsauga**: Įdiekite visapusiškas DDoS apsaugos ir srauto analizės sistemas

### 5. Išsamus registravimas ir stebėsena
- **Struktūrizuotas audito žurnalas**: Rinkite išsamius, paieškai pritaikytus visų MCP operacijų, įrankių vykdymo ir saugumo įvykių žurnalus
- **Saugumo stebėsena realiuoju laiku**: MCP darbo krūviams įdiekite SIEM sistemas su dirbtiniu intelektu pagrįstu anomalijų aptikimu
- **Privatumo reikalavimus atitinkantis registravimas**: Registruokite saugumo įvykius, laikydamiesi duomenų privatumo reikalavimų ir teisės aktų
- **Integravimas su reagavimu į incidentus**: Susiekite registravimo sistemas su automatizuotomis reagavimo į incidentus darbo eigomis

### 6. Patobulinta saugaus saugojimo praktika
- **Aparatinės saugos moduliai**: Naudokite HSM pagrįstą raktų saugyklą („Azure Key Vault“, „AWS CloudHSM“) svarbioms kriptografinėms operacijoms
- **Šifravimo raktų valdymas**: Tinkamai keiskite šifravimo raktus, atskirkite juos ir valdykite prieigą prie jų
- **Paslapčių valdymas**: Visus API raktus, prieigos raktus ir kredencialus saugokite specializuotose paslapčių valdymo sistemose
- **Duomenų klasifikavimas**: Klasifikuokite duomenis pagal jautrumo lygį ir taikykite tinkamas apsaugos priemones

### 7. Pažangus prieigos raktų valdymas
- **Prieigos raktų persiuntimo prevencija**: Aiškiai uždrauskite prieigos raktų persiuntimo šablonus, apeinančius saugumo kontrolės priemones
- **Auditorijos tikrinimas**: Visada patikrinkite, ar prieigos rakto auditorijos reikšmės atitinka numatytą MCP serverio tapatybę
- **Teisių suteikimas pagal teiginius**: Įgyvendinkite smulkiai apibrėžtą teisių suteikimą pagal prieigos rakto teiginius ir naudotojo atributus
- **Prieigos rakto susiejimas**: Patikrinkite, ar prieigos raktai skirti numatytam MCP ištekliui, ir
	susiekite programos būsenos identifikatorius serverio pusėje su autentifikuotu subjektu

### 8. Saugi programos būsena

- **Kriptografiniai būsenos identifikatoriai**: Generuokite nepermatomus, nedeterminuotus identifikatorius
	užklausas apimančiai būsenai
- **Susiejimas su naudotoju**: Kiekvieną identifikatorių serverio pusėje susiekite su autentifikuotu
	subjektu; nepasitikėkite kliento pateiktu naudotojo ID
- **Gyvavimo ciklo kontrolė**: Nustatykite identifikatorių galiojimo pabaigą ir atšaukimą bei apibrėžkite, kaip skambinantieji
	gali atkurti pasenusią būseną
- **Autorizavimas kiekvienai užklausai**: Pakartotinai patikrinkite autorizavimą kiekvieną kartą, kai identifikatorius
	pateikiamas; identifikatorius yra pavadinimas, o ne kredencialas

### 9. Konkrečios DI saugumo kontrolės priemonės
- **Apsauga nuo raginimų injekcijos**: Įdiekite „Microsoft Prompt Shields“ ir naudokite išryškinimo, skirtukų bei duomenų žymėjimo metodus
- **Apsauga nuo įrankių užnuodijimo**: Tikrinkite įrankių metaduomenis, stebėkite dinaminius pakeitimus ir tikrinkite įrankių vientisumą
- **Modelio išvesties tikrinimas**: Ieškokite modelio išvestyse galimo duomenų nutekėjimo, žalingo turinio ar saugumo politikos pažeidimų
- **Konteksto lango apsauga**: Įgyvendinkite priemones, neleidžiančias užnuodyti konteksto lango ar juo manipuliuoti

### 10. Įrankių vykdymo saugumas
- **Vykdymo smėliadėžė**: Vykdykite įrankius izoliuotose konteinerių aplinkose, nustatę išteklių ribas
- **Failų sistemos izoliavimas**: Prieš taikydami
  leidžiamo katalogo apribojimus, kanonizuokite kelius ir išspręskite simbolines nuorodas; kelio parametras ar ištekliaus URI nesuteikia autorizavimo
- **Privilegijų atskyrimas**: Vykdykite įrankius tik su būtinomis minimaliomis privilegijomis ir naudokite atskiras paslaugų paskyras
- **Tinklo izoliavimas**: Įrankių vykdymo aplinkoms taikykite tinklo segmentavimą
- **Vykdymo stebėsena**: Stebėkite, ar vykdant įrankius nepasireiškia anomalijos, perteklinis išteklių naudojimas ar saugumo pažeidimai

### 11. Nuolatinis saugumo tikrinimas
- **Automatizuotas saugumo testavimas**: Integruokite saugumo testavimą į CI/ir CD konvejerius, naudodami tokius įrankius kaip „GitHub Advanced Security“
- **Pažeidžiamumų valdymas**: Reguliariai tikrinkite visas priklausomybes, įskaitant DI modelius ir išorines paslaugas
- **Įsiskverbimo testavimas**: Reguliariai atlikite saugumo vertinimus, specialiai skirtus MCP diegimams
- **Saugumo kodo peržiūros**: Nustatykite privalomas visų su MCP susijusių kodo pakeitimų saugumo peržiūras

### 12. DI tiekimo grandinės saugumas
- **Komponentų tikrinimas**: Patikrinkite visų DI komponentų kilmę, vientisumą ir saugumą (modelių, įterpinių, API)
- **Priklausomybių valdymas**: Nuolat atnaujinkite visų programinės įrangos ir DI priklausomybių sąrašus bei stebėkite pažeidžiamumus
- **Patikimos saugyklos**: Visiems DI modeliams, bibliotekoms ir įrankiams naudokite patikrintus, patikimus šaltinius
- **Tiekimo grandinės stebėsena**: Nuolat stebėkite, ar DI paslaugų teikėjai ir modelių saugyklos nebuvo pažeisti

## Pažangūs saugumo šablonai

### Pastabos apie senesnes funkcijas

[Roots, Sampling, Logging ir DCR yra pasenusios, bet nepašalintos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Pirmenybę teikite aiškiems argumentams, tiesioginėms LLM tiekėjų API, stderr/OpenTelemetry,
taip pat CIMD arba išankstinei registracijai. Išsaugotas protokolo registravimas naudoja kiekvienai užklausai skirtą
`_meta["io.modelcontextprotocol/logLevel"]`, o ne `logging/setLevel`.

### Nulinio pasitikėjimo architektūra MCP
- **Niekada nepasitikėkite, visada tikrinkite**: Nuolat tikrinkite visus MCP dalyvius
- **Mikrosegmentavimas**: Izoliuokite MCP komponentus taikydami detalias tinklo ir tapatybės kontrolės priemones
- **Sąlyginė prieiga**: Įgyvendinkite rizika pagrįstą prieigos kontrolę, prisitaikančią prie konteksto ir elgsenos
- **Nuolatinis rizikos vertinimas**: Dinamiškai vertinkite saugumo būklę pagal esamus grėsmių požymius

### Privatumą užtikrinantis DI diegimas
- **Duomenų kiekio mažinimas**: Kiekvienai MCP operacijai atskleiskite tik būtiniausius duomenis
- **Diferencialusis privatumas**: Naudokite privatumą užtikrinančius metodus jautriems duomenims apdoroti
- **Homomorfinis šifravimas**: Saugiai atlikite skaičiavimus su užšifruotais duomenimis, taikydami pažangius šifravimo metodus
- **Federacinis mokymasis**: Taikykite paskirstytojo mokymosi metodus, išsaugančius duomenų vietą ir privatumą

### Reagavimas į DI sistemų incidentus
- **DI incidentų procedūros**: Parenkite reagavimo į incidentus procedūras, pritaikytas DI ir MCP grėsmėms
- **Automatizuotas reagavimas**: Įgyvendinkite dažnų DI saugumo incidentų automatinį izoliavimą ir šalinimą  
- **Kriminalistinės analizės galimybės**: Pasirenkite DI sistemų pažeidimų ir duomenų nutekėjimo kriminalistinei analizei
- **Atkūrimo procedūros**: Nustatykite, kaip atkurti sistemas po DI modelio užnuodijimo, raginimų injekcijos atakų ir paslaugų pažeidimų

## Diegimo ištekliai ir standartai

### 🏔️ Praktiniai saugumo mokymai
- **[MCP saugumo aukščiausiojo lygio susitikimo seminaras („Sherpa“)](https://azure-samples.github.io/sherpa/)** – išsamus praktinis seminaras apie MCP serverių apsaugą „Azure“ aplinkoje
- **[OWASP MCP „Azure“ saugumo vadovas](https://microsoft.github.io/mcp-azure-security-guide/)** – orientacinė architektūra ir OWASP MCP Top 10 įgyvendinimo gairės

### Oficiali MCP dokumentacija
- [2026-07-28 MCP specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/) – dabartinė MCP protokolo specifikacija
- [MCP saugumo geroji praktika](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) – oficialios saugumo gairės
- [MCP autorizavimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) – HTTP autorizavimo šablonai
- [MCP transportai](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) – transporto reikalavimai

### „Microsoft“ saugumo sprendimai
- [„Microsoft Prompt Shields“](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – pažangi apsauga nuo raginimų injekcijos
- [„Azure Content Safety“](https://learn.microsoft.com/azure/ai-services/content-safety/) – visapusiškas DI turinio filtravimas
- [„Microsoft Entra ID“](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) – įmonės tapatybės ir prieigos valdymas
- [„Azure Key Vault“](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) – saugus paslapčių ir kredencialų valdymas
- [„GitHub Advanced Security“](https://github.com/security/advanced-security) – tiekimo grandinės ir kodo saugumo tikrinimas

### Saugumo standartai ir sistemos
- [„OAuth 2.1“ saugumo geriausia praktika](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) – dabartinės OAuth saugumo gairės
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) – žiniatinklio programų saugumo rizikos
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) – su DI susijusios saugumo rizikos
- [NIST dirbtinio intelekto rizikos valdymo sistema](https://www.nist.gov/itl/ai-risk-management-framework) - Išsamus DI rizikos valdymas
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Informacijos saugumo valdymo sistemos

### Įgyvendinimo vadovai ir mokomosios instrukcijos
- [„Azure API Management“ kaip MCP autentifikavimo šliuzas](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Įmonėms skirti autentifikavimo šablonai
- [„Microsoft Entra ID“ su MCP serveriais](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Tapatybės teikėjo integravimas
- [Saugus prieigos raktų saugojimo įgyvendinimas](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Geriausia prieigos raktų valdymo praktika
- [Konfidencialus DI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Apsaugokite duomenis ir modelius naudojimo metu, pasitelkdami konfidencialųjį skaičiavimą

### Pažangūs saugumo ištekliai
- [„Microsoft“ saugaus kūrimo gyvavimo ciklas](https://www.microsoft.com/sdl) - Saugios kūrimo praktikos
- [DI „Red Team“ gairės](https://learn.microsoft.com/security/ai-red-team/) - DI pritaikytas saugumo testavimas
- [DI sistemų grėsmių modeliavimas](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - DI grėsmių modeliavimo metodika
- [Privatumo inžinerija DI srityje](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Privatumo apsaugos DI metodai

### Atitiktis ir valdymas
- [BDAR reikalavimų laikymasis DI srityje](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Privatumo reikalavimų laikymasis DI sistemose
- [DI valdymo sistema](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Atsakingo DI įgyvendinimas
- [SOC 2 DI paslaugoms](https://learn.microsoft.com/compliance/regulatory/offering-soc) - DI paslaugų teikėjams taikomos saugumo kontrolės priemonės
- [HIPAA reikalavimų laikymasis DI srityje](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Sveikatos priežiūros DI atitikties reikalavimai

### „DevSecOps“ ir automatizavimas
- [DI „DevSecOps“ konvejeris](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Saugūs DI kūrimo konvejeriai
- [Automatizuotas saugumo testavimas](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Nuolatinis saugumo patvirtinimas
- [Infrastruktūros kaip kodo saugumas](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Saugus infrastruktūros diegimas
- [DI konteinerių saugumas](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - DI darbo krūvių konteinerizavimo saugumas

### Stebėsena ir reagavimas į incidentus  
- [„Azure Monitor“ DI darbo krūviams](https://learn.microsoft.com/azure/azure-monitor/overview) - Išsamūs stebėsenos sprendimai
- [Reagavimas į DI saugumo incidentus](https://learn.microsoft.com/security/compass/incident-response-playbooks) - DI pritaikytos incidentų procedūros
- [SIEM DI sistemoms](https://learn.microsoft.com/azure/sentinel/overview) - Saugumo informacijos ir įvykių valdymas
- [„Microsoft Sentinel“ grėsmių žvalgyba](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Grėsmių žvalgybos duomenų srautų integravimas į saugumo stebėseną

## 🔄 Nuolatinis tobulinimas

### Sekite besikeičiančius standartus
- **MCP specifikacijos atnaujinimai**: Stebėkite oficialius MCP specifikacijos pakeitimus ir saugumo įspėjimus
- **Grėsmių žvalgyba**: Prenumeruokite DI saugumo grėsmių informacijos srautus ir pažeidžiamumų duomenų bazes  
- **Bendruomenės įsitraukimas**: Dalyvaukite MCP saugumo bendruomenės diskusijose ir darbo grupėse
- **Reguliarus vertinimas**: Kas ketvirtį vertinkite saugumo būklę ir atitinkamai atnaujinkite praktiką

### Prisidėjimas prie MCP saugumo
- **Saugumo tyrimai**: Prisidėkite prie MCP saugumo tyrimų ir pažeidžiamumų atskleidimo programų
- **Gerosios patirties dalijimasis**: Dalinkitės su bendruomene saugumo įgyvendinimo patirtimi ir išmoktomis pamokomis
- **Standartų kūrimas**: Dalyvaukite kuriant MCP specifikaciją ir saugumo standartus
- **Įrankių kūrimas**: Kurkite ir bendrinkite MCP ekosistemai skirtus saugumo įrankius ir bibliotekas

---

*Šiame dokumente pateikiama geriausia MCP saugumo praktika, aktuali 2026 m. rugsėjo 9 d.,
remiantis MCP specifikacija `2026-07-28`. Saugumo praktiką reikėtų reguliariai
peržiūrėti protokolui ir grėsmių aplinkai kintant.*

## Pagrindinė mintis

Kiekvieną operaciją autorizuokite atskirai, išorinį turinį laikykite nepatikimu,
o būseną apsaugokite nesiremdami vien galimybe turėti identifikatorių.

## Kas toliau

- Ankstesnis: [Saugumo pamoka](./README.md)
- Pasirinktinai – toliau: [MCP saugumo geriausios praktikos](./mcp-security-best-practices.md)
- Grįžti į: [Saugumo modulio apžvalga](./README.md)
- Tęskite pagrindinį maršrutą: [Paprastas autentifikavimas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->