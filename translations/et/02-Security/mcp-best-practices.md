# MCP turbe kiirülevaade

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tase:** Kesktaseme teatmik. **Hinnanguline aeg:** 30 minutit, millele lisandub
seadistusaeg.

**Eeldused:** Läbi peab olema [turbeõppetund](./README.md) esmalt. Tokeni
Tokeni **sihtrühm** määrab teenuse, millele see on mõeldud; selle **ulatus**
nimetab lubatud toimingu. OAuthi ja päringuterminoloogia kohta vaadake [edasijõudnutele mõeldud termineid](./README.md#terms-for-the-advanced-references)
.

## Õpieesmärgid

Pärast selle teatmiku lugemist oskate:

- tuvastada tööriista autentimise, autoriseerimise ja sisendi käsitlemise kontrollid.
- selgitada, miks olekuviide või sisufilter ei anna õigusi.

## Kuidas seda teatmikku kasutada

Esimesel ülevaatamisel keskenduge kohustuslikele kontrollidele, sisendi valideerimisele,
autentimisele ja rakenduse olekule. Ülejäänud jaotised on valikulised
ideed keerukamate juurutuste jaoks, mitte loend toodetest, mida peate installima.
Näiteks kui tööriist loeb faili, kontrollige, kas helistajal on õigus seda faili lugeda
ja kas lahendatud tee jääb lubatud kataloogi piiresse.

**Kontroll:** Kas ettearvamatu failiviide annab lugemiseks piisava loa?
Ei. Kontrollige iga päringu puhul helistajat ja tema juurdepääsu just sellele failile.
Põhjalikumaks ülevaatuseks kasutage [kontrollide teatmikku](./mcp-security-controls.md) .

See põhjalik juhend kirjeldab olulisi turbe parimaid tavasid
Model Context Protocoli rakendamisel (MCP) süsteemidele, mis põhinevad
**MCP spetsifikatsioonil 2026-07-28** ja kehtivatel valdkonnastandarditel. Need
tavad käsitlevad nii tavapäraseid turbeprobleeme kui ka MCP juurutustele
ainuomaseid tehisintellektipõhiseid ohte.

Protokollinõuete allikana kasutage [MCP `2026-07-28` spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/),
[autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ja [ametlikke turbejuhiseid](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
.

## Praegune päringumudel

Lisage reserveeritud protokolliversioon, kliendi identiteet ja võimalused
`_meta` iga päringu juurde. HTTP nõuab lisaks `MCP-Protocol-Version`,
`Mcp-Method`ning `Mcp-Name` nimega toimingute puhul. Kasutage `server/discover`;
käepigistust ega protokolliseanssi pole. Enne suunamist valideerige Host ja Origin. Kasutage
ning `resultType` helistajast sõltuvate andmete puhul privaatse vahemälu vihjeid.

Kasutage lisasisendi jaoks MRTR-i, autoriseerige iga korduskatse uuesti ja siduge kaitstud
`requestState` selle kasutaja, toimingu ja aegumisega. Käsitlege tööriista väljundit ja
ressursiteksti ebausaldusväärsete andmetena. Kasutage rakenduse oleku jaoks selgesõnalisi argumente ja kasutajaga seotud
viiteid, mitte ühendust. Vaadake
[päringumudeli täielikku kontrollnimekirja](./README.md#secure-the-current-request-model)
ja [autoriseerimise näidist](./samples/cimd-dcr-auth/README.md).

## Kriitilised turbenõuded

### Kohustuslikud turbekontrollid (Nõuded, mida TULEB täita)

1. **Tokeni valideerimine**: MCP-serverid **EI TOHI** aktsepteerida tokeneid, mis pole selgesõnaliselt väljastatud MCP-serveri enda jaoks
2. **Autoriseerimise kontrollimine**: Autoriseerimist rakendavad MCP-serverid **PEAVAD** kontrollima KÕIKI sissetulevaid päringuid
3. **Kasutaja nõusolek**: Staatilisi kolmanda osapoole kliendi ID-sid kasutavad MCP-puhverserverid **PEAVAD** saama igalt MCP-kliendilt selgesõnalise nõusoleku enne autoriseerimisvoo edastamist
4. **Olekiviite turvalisus**: MCP-serverid **EI TOHI** käsitleda
	rakenduse olekuviite omamist autentimisena ning **PEAVAD** autoriseerima iga
	seda kasutavat päringut

## Turbe põhivõtted

### 1. Sisendi valideerimine ja puhastamine
- **Sisendi valideerimine**: Valideerige tööriista argumendid skeemide ja ärireeglite järgi. Käsitlege hangitud sisu ebausaldusväärsena; valideerimine üksi ei suuda ära hoida kõiki prompt-süstimisrünnakuid.
- **Parameetriskeemi jõustamine**: Rakendage kõigi tööriista parameetrite ja API sisendite puhul range JSON-skeemi valideerimine
- **Sisu filtreerimine**: Vajaduse korral kasutage tuvastustööriistu, näiteks Microsoft Prompt Shieldsi ja Azure Content Safetyt; edukas kontroll ei taga sisu ohutust
- **Väljundi puhastamine**: Valideerige ja puhastage enne kasutajatele või järgnevatele süsteemidele esitamist kõik mudeliväljundid

### 2. Tipptasemel autentimine ja autoriseerimine  
- **Välised identiteedipakkujad**: Delegeerige autentimine väljakujunenud identiteedipakkujatele (Microsoft Entra ID, OAuth 2.1 pakkujad) selle asemel, et rakendada kohandatud autentimine
- **Kliendi registreerimine**: Eelistage Client ID Metadata Documentse või eelregistreerimist; kasutage aegunud Dynamic Client Registrationit ainult ühilduvuse tagamiseks
- **OAuthi avastamine**: Avaldage RFC 9728 ressursi metaandmed ja
  `resource_metadata` väljakutse. Lisage RFC 8707 `resource` nii
  autoriseerimis- kui ka tokenipäringutesse
- **PKCE ja vastuse valideerimine**: Kasutage S256. Valideerige olemasolev RFC 9207 `iss`
  täpse võrdlusega enne tokenivahetust, isegi kui sellest pole teada antud;
  lükake tagasi puuduv `iss` juhul, kui toe olemasolust on teada antud
- **Väljastaja järgi seotud mandaadid**: Siduge registreeringud ja tokenid väljastajaga;
  autoriseerimisserveri vahetamisel registreerige uuesti
- **Metaandmete toomine**: Rakendage CIMD identiteedi/ümbersuunamiste valideerimise ja SSRF-i
  kontrolle lahendatud aadresside, ümbersuunamiste, DNS-i muutuste, suuruste ja ajalõppude jaoks
- **Üksikasjalikud õigused**: Rakendage vähimate õiguste põhimõttest lähtuvaid üksikasjalikke, tööriistapõhiseid õigusi
- **Tokeni elutsükli haldamine**: Kasutage lühikese kehtivusajaga juurdepääsutokeneid koos turvalise rotatsiooni ja sihtrühma nõuetekohase valideerimisega
- **Mitmeteguriline autentimine**: Nõudke inimeste administraatorijuurdepääsuks MFA-d; teenuste töökoormuste jaoks kasutage sobivaid mitteinteraktiivseid mandaate

### 3. Turvalised sideprotokollid
- **Transpordikihi turve**: Kasutage HTTPS-i koos nõuetekohase sertifikaadi valideerimisega
	kaugühendusega HTTP MCP-side jaoks; kohalike stdio-serverite puhul kasutage protsesside isoleerimist ja keskkonna
	mandaate
- **Otsast lõpuni krüptimine**: Rakendage täiendavaid krüptimiskihte väga tundlikele andmetele nii edastamisel kui ka salvestamisel
- **Sertifikaatide haldamine**: Tagage sertifikaatide elutsükli nõuetekohane haldamine automaatsete uuendamisprotsessidega
- **Protokolliversiooni jõustamine**: Kasutage MCP-d `2026-07-28`, lisage nõutav
	versiooni metaandmestik igale päringule ja lükake toetamata versioonid tagasi

### 4. Täiustatud kiirusepiirangud ja ressursside kaitse
- **Mitmekihilised kiirusepiirangud**: Rakendage kiirusepiiranguid kasutaja, mandaadi,
  toimingu, tööriista ja ressursi järgi, et vältida kuritarvitamist
- **Kohanduvad kiirusepiirangud**: Kasutage masinõppel põhinevaid kiirusepiiranguid, mis kohanduvad kasutusmustrite ja ohutunnustega
- **Ressursikvootide haldamine**: Määrake sobivad piirangud arvutusressurssidele, mälukasutusele ja käitusajale
- **DDoS-kaitse**: Juurutage terviklikud DDoS-kaitse ja liikluse analüüsi süsteemid

### 5. Põhjalik logimine ja jälgimine
- **Struktureeritud auditilogimine**: Rakendage kõigi MCP-toimingute, tööriistade käivituste ja turvasündmuste jaoks üksikasjalikud ning otsitavad logid
- **Reaalajas turbejärelevalve**: Juurutage MCP töökoormuste jaoks SIEM-süsteemid koos tehisintellektil põhineva anomaaliatuvastusega
- **Privaatsusnõuetele vastav logimine**: Logige turvasündmusi, järgides andmete privaatsuse nõudeid ja eeskirju
- **Intsidentidele reageerimise lõimimine**: Ühendage logimissüsteemid automatiseeritud intsidendihalduse töövoogudega

### 6. Täiustatud turvalise salvestamise tavad
- **Riistvaralised turvamoodulid**: Kasutage HSM-i toetatud võtmesalvestust (Azure Key Vault, AWS CloudHSM) kriitiliste krüptograafiliste toimingute jaoks
- **Krüpteerimisvõtmete haldamine**: Rakendage krüpteerimisvõtmete nõuetekohane rotatsioon, eraldamine ja juurdepääsukontrollid
- **Saladuste haldamine**: Salvestage kõik API-võtmed, tokenid ja mandaadid spetsiaalsetes saladuste haldamise süsteemides
- **Andmete klassifitseerimine**: Klassifitseerige andmed tundlikkuse järgi ja rakendage sobivaid kaitsemeetmeid

### 7. Täiustatud tokenihaldus
- **Tokenite edasiedastamise vältimine**: Keelake selgesõnaliselt tokenite edasiedastamise mustrid, mis turbekontrollidest mööda pääsevad
- **Sihtrühma valideerimine**: Kontrollige alati, kas tokeni sihtrühma väited vastavad soovitud MCP-serveri identiteedile
- **Väidetel põhinev autoriseerimine**: Rakendage tokeniväidetel ja kasutaja atribuutidel põhinevat üksikasjalikku autoriseerimist
- **Tokeni sidumine**: Kontrollige, et tokenid sihiksid soovitud MCP-ressurssi, ja
	siduge rakenduse olekuviited serveri poolel autentitud kasutajaga

### 8. Rakenduse oleku turvalisus

- **Krüptograafilised olekuviited**: Looge läbipaistmatud ja mittedeterministlikud viited
	päringute vahel kestva oleku jaoks
- **Kasutajapõhine sidumine**: Siduge iga viide serveri poolel autentitud
	kasutajaga; ärge usaldage kliendi esitatud kasutaja ID-d
- **Elutsükli kontrollid**: Aeguge ja tühistage viited ning määratlege, kuidas helistajad
	aegunud olekust taastuvad
- **Päringupõhine autoriseerimine**: Kontrollige autoriseerimist uuesti iga kord, kui viide
	esitatakse; viide on nimi, mitte mandaat

### 9. Tehisintellektipõhised turbekontrollid
- **Prompt-süstimise kaitse**: Juurutage Microsoft Prompt Shields koos esiletõstmise, eraldajate ja andmemärgistamise võtetega
- **Tööriista mürgitamise vältimine**: Valideerige tööriista metaandmed, jälgige dünaamilisi muudatusi ja kontrollige tööriista terviklust
- **Mudeli väljundi valideerimine**: Kontrollige mudeli väljundeid võimaliku andmelekkimise, kahjuliku sisu või turvapoliitika rikkumiste suhtes
- **Kontekstiakna kaitse**: Rakendage kontrolle kontekstiakna mürgitamise ja manipuleerimisrünnakute vältimiseks

### 10. Tööriistade käivitamise turvalisus
- **Käivituskeskkonna liivakast**: Käivitage tööriistad konteinerites, isoleeritud keskkondades ja ressursipiirangutega
- **Failisüsteemi eralduspiire**: Kanoniseerige teed ja lahendage sümbollingid enne
  lubatud kataloogi jõustamist; teeparameeter või ressursi URI ei anna õigust
- **Õiguste eraldamine**: Käivitage tööriistu minimaalsete vajalike õigustega ja eraldi teenusekontodega
- **Võrgu isoleerimine**: Rakendage tööriistade käituskeskkondade jaoks võrgu segmenteerimist
- **Käivituse jälgimine**: Jälgige tööriistade käivitamisel ebatavalist käitumist, ressursikasutust ja turvarikkumisi

### 11. Pidev turbevalideerimine
- **Automatiseeritud turbetestimine**: Lõimige turbetestimine CI-/CD-konveieritesse selliste tööriistadega nagu GitHub Advanced Security
- **Turvanõrkuste haldamine**: Kontrollige regulaarselt kõiki sõltuvusi, sealhulgas tehisintellekti mudeleid ja väliseid teenuseid
- **Läbitungimistestimine**: Korraldage korrapäraseid turvahindamisi, mis keskenduvad spetsiaalselt MCP rakendustele
- **Koodi turbeülevaatused**: Muutke kõigi MCP-ga seotud koodimuudatuste turbeülevaatus kohustuslikuks

### 12. Tehisintellekti tarneahela turvalisus
- **Komponentide kontrollimine**: Kontrollige kõigi tehisintellekti komponentide päritolu, terviklust ja turvalisust (mudelid, manused, API-d)
- **Sõltuvuste haldamine**: Hoidke kõigi tarkvara- ja tehisintellektisõltuvuste ajakohaseid loendeid ning jälgige turvanõrkusi
- **Usaldusväärsed hoidlad**: Kasutage kõigi tehisintellekti mudelite, teekide ja tööriistade jaoks kontrollitud ning usaldusväärseid allikaid
- **Tarneahela jälgimine**: Jälgige pidevalt tehisintellekti teenusepakkujate ja mudelihoidlate kompromiteerimist

## Täiustatud turbemustrid

### Pärandfunktsioonide märkused

[Roots, Sampling, Logging ja DCR on aegunud, kuid mitte eemaldatud](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Eelistage selgesõnalisi argumente, otseühendust LLM-i pakkuja API-dega ja stderr-i/OpenTelemetryt,
ning CIMD-d või eelregistreerimist. Säilitatud protokollilogimine kasutab päringupõhist
`_meta["io.modelcontextprotocol/logLevel"]`-, mitte `logging/setLevel`.

### MCP null-usaldusarhitektuur
- **Ärge kunagi usaldage, kontrollige alati**: Rakendage kõigi MCP osaliste pidevat kontrolli
- **Mikrosegmenteerimine**: Isoleerige MCP komponendid üksikasjalike võrgu- ja identiteedikontrollidega
- **Tingimusjuurdepääs**: Rakendage riskipõhiseid juurdepääsukontrolle, mis kohanduvad konteksti ja käitumisega
- **Pidev riskihindamine**: Hinnake turvaseisundit dünaamiliselt praeguste ohutunnuste põhjal

### Privaatsust säilitav tehisintellekti rakendamine
- **Andmete minimeerimine**: Avaldage iga MCP toimingu jaoks ainult minimaalselt vajalikud andmed
- **Diferentsiaalprivaatsus**: Rakendage tundlike andmete töötlemisel privaatsust säilitavaid võtteid
- **Homomorfne krüptimine**: Kasutage krüptitud andmetega turvaliseks arvutamiseks täiustatud krüptimistehnikaid
- **Föderatiivne õpe**: Rakendage hajutatud õppe meetodeid, mis säilitavad andmete lokaalsuse ja privaatsuse

### Tehisintellektisüsteemide intsidendihaldus
- **Tehisintellektipõhiste intsidentide protseduurid**: Töötage välja intsidentidele reageerimise protseduurid, mis arvestavad tehisintellekti ja MCP spetsiifiliste ohtudega
- **Automatiseeritud reageerimine**: Rakendage levinud tehisintellekti turvaintsidentide automaatset piiramist ja kõrvaldamist  
- **Kohtuekspertiisi võimalused**: Tagage valmisolek tehisintellektisüsteemide kompromiteerimise ja andmelekkega seotud kohtuekspertiisiks
- **Taastamisprotseduurid**: Kehtestage protseduurid tehisintellekti mudeli mürgitamisest, prompt-süstimisrünnakutest ja teenuste kompromiteerimisest taastumiseks

## Rakendusressursid ja standardid

### 🏔️ Praktiline turbekoolitus
- **[MCP Security Summiti töötuba (Sherpa)](https://azure-samples.github.io/sherpa/)** - Põhjalik praktiline töötuba MCP-serverite turvamiseks Azure'is
- **[OWASP-i MCP Azure'i turbejuhend](https://microsoft.github.io/mcp-azure-security-guide/)** - Viitearhitektuur ja juhised OWASP MCP Top 10 rakendamiseks

### Ametlik MCP dokumentatsioon
- [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Kehtiv MCP protokolli spetsifikatsioon
- [MCP turbe parimad tavad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Ametlikud turbejuhised
- [MCP autoriseerimise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP autoriseerimismustrid
- [MCP transpordid](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transpordinõuded

### Microsofti turbelahendused
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Täiustatud kaitse prompt-süstimise eest
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Põhjalik tehisintellekti sisu filtreerimine
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Ettevõtte identiteedi- ja juurdepääsuhaldus
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Saladuste ja mandaatide turvaline haldamine
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Tarneahela ja koodi turbe skannimine

### Turvastandardid ja raamistikud
- [OAuth 2.1 turbe parimad tavad](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Kehtivad OAuthi turbejuhised
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Veebirakenduste turvariskid
- [OWASP Top 10 LLM-idele](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Tehisintellektipõhised turvariskid
- [NISTi tehisintellekti riskijuhtimise raamistik](https://www.nist.gov/itl/ai-risk-management-framework) - Põhjalik tehisintellekti riskijuhtimine
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Infoturbe haldussüsteemid

### Rakendusjuhendid ja õpetused
- [Azure API Management MCP autentimislüüsina](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Ettevõtte autentimismustrid
- [Microsoft Entra ID koos MCP-serveritega](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Identiteedipakkuja integreerimine
- [Turvalise loa salvestamise rakendamine](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Loahaldamise parimad tavad
- [Konfidentsiaalne tehisintellekt](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Andmete ja mudelite kaitsmine kasutamise ajal konfidentsiaalse andmetöötluse abil

### Täiustatud turberessursid
- [Microsofti turvalise arenduse elutsükkel](https://www.microsoft.com/sdl) - Turvalise arenduse tavad
- [Tehisintellekti punase meeskonna juhised](https://learn.microsoft.com/security/ai-red-team/) - Tehisintellektipõhine turvatestimine
- [Tehisintellektisüsteemide ohumudeldus](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Tehisintellekti ohumudeldamise metoodika
- [Privaatsustehnika tehisintellekti jaoks](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Privaatsust säilitavad tehisintellekti meetodid

### Vastavus ja juhtimine
- [Tehisintellekti GDPR-i nõuetele vastavus](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Privaatsusnõuete järgimine tehisintellektisüsteemides
- [Tehisintellekti juhtimisraamistik](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Vastutustundliku tehisintellekti rakendamine
- [Tehisintellektiteenuste SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Turvakontrollid tehisintellektiteenuste pakkujatele
- [Tehisintellekti HIPAA nõuetele vastavus](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Tervishoiu tehisintellekti nõuetele vastavuse nõuded

### DevSecOps ja automatiseerimine
- [DevSecOps-konveier tehisintellekti jaoks](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Turvalised tehisintellekti arenduskonveierid
- [Automatiseeritud turvatestimine](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Pidev turbe valideerimine
- [Taristu koodina turvalisus](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Taristu turvaline juurutamine
- [Tehisintellekti konteinerite turvalisus](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Tehisintellekti töökoormuste konteineritesse paigutamise turvalisus

### Seire ja intsidentidele reageerimine  
- [Azure Monitor tehisintellekti töökoormuste jaoks](https://learn.microsoft.com/azure/azure-monitor/overview) - Põhjalikud seirelahendused
- [Tehisintellekti turbeintsidentidele reageerimine](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Tehisintellektile eriomased intsidendiprotseduurid
- [SIEM tehisintellektisüsteemidele](https://learn.microsoft.com/azure/sentinel/overview) - Turvateabe ja -sündmuste haldus
- [Microsoft Sentinel: ohuteave](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Ohuteabevoogude integreerimine turveseiresse

## 🔄 Pidev täiustamine

### Hoia end muutuvate standarditega kursis
- **MCP spetsifikatsiooni uuendused**: Jälgi MCP ametliku spetsifikatsiooni muudatusi ja turbehoiatusi
- **Ohuteave**: Telli tehisintellekti turbeohtude vood ja haavatavuste andmebaaside uuendused  
- **Kogukonnas osalemine**: Osale MCP turbekogukonna aruteludes ja töörühmades
- **Regulaarne hindamine**: Hinda turvaseisundit kord kvartalis ja uuenda vastavalt sellele tavasid

### MCP turvalisusesse panustamine
- **Turbeuuringud**: Panusta MCP turbeuuringutesse ja haavatavuste avalikustamise programmidesse
- **Parimate tavade jagamine**: Jaga kogukonnaga turvalahendusi ja saadud õppetunde
- **Standardite väljatöötamine**: Osale MCP spetsifikatsiooni väljatöötamises ja turbestandardite loomises
- **Tööriistade arendamine**: Arenda ja jaga MCP ökosüsteemi turbetööriistu ja teeke

---

*See dokument kajastab MCP turvalisuse parimaid tavasid seisuga 9. september 2026,
MCP spetsifikatsiooni põhjal `2026-07-28`. Turbetavasid tuleks korrapäraselt
üle vaadata, kui protokoll ja ohumaastik arenevad.*

## Kokkuvõte

Anna igale toimingule luba eraldi, käsitle välist sisu ebausaldusväärsena
ja kaitse olekut, toetumata üksnes tunnuse omamisele.

## Mis järgmiseks?

- Eelmine: [Turvatund](./README.md)
- Valikuline järgmine: [MCP turvalisuse parimad tavad](./mcp-security-best-practices.md)
- Tagasi: [Turvamooduli ülevaade](./README.md)
- Jätka põhiteekonda: [Lihtne autentimine](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->