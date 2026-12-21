# MCP turbe head tavad

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tase:** Kesktaseme ja edasijõudnutele mõeldud teatmik. **Eeldatav aeg:** 30 minutit,
seadistusaega arvestamata.

**Eeldused:** Läbi tuleb teha esmalt [turbeõppetund](./README.md) .
**JWT** on väidiseid sisaldav lubade vorming; selle sihtrühm määrab kavandatud
teenuse ning selle ulatus lubatud toimingud. Jaotises
[Edasijõudnutele mõeldud terminid](./README.md#terms-for-the-advanced-references) selgitatakse MRTR-i,
PKCE-d ja kliendi registreerimist.

## Õpieesmärgid

Pärast selle teatmiku lugemist oskate:

- eristada loa valideerimist, oleku omanikku ja tööriista sisu kontrollimist.
- valida, millised turbe kontroll-loendi jaotised kehtivad serveri ülevaatamisel.

## Vali ülevaatuse tee

Alusta loa turbest, olekuviitadest, tehisintellektispetsiifilistest ohtudest ja õigustest
(jaotised 1–4). Jaotised 5–12 käsitlevad valikulisi käitamis- ja ettevõtte
tavasid. Tee iga meetme puhul kindlaks, milline komponent seda jõustab, ja
milliseid tõendeid kontrolliksid; ainuüksi kontroll-loend serverit ei turva.

**Kontrollküsimus:** Kui helistaja esitab kehtiva loa mõne teise serveri jaoks, kas
see server peaks selle vastu võtma? Ei. Luba peab olema väljastatud sellele serverile ja vastama selle
autoriseerimisnõuetele, sealhulgas kõikidele nõutavatele ulatustele.

> **Tähtis:** See dokument kajastab versiooni
> [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ja ametlikku dokumenti
> [MCP turbe head tavad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Järgi [autoriseerimise spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [kehtivat päringumudeli kontroll-loendit](./README.md#secure-the-current-request-model).
Kasuta [käivitatavat autoriseerimise näidet](./samples/cimd-dcr-auth/README.md) et
harjutada iga päringu JWT valideerimist ja toimingupõhiseid ulatusi.

## Protokolli praegused piirid

MCP `2026-07-28` on olekuta: puuduvad `initialize`, protokolli seansi päised ega
eraldi GET-voog. Tuvasta võimalused päringuga `server/discover` ja saada
reserveeritud `_meta` väljad iga päringuga. HTTP korral kajasta versiooni,
meetodit ja nimetatud toimingut väljal `MCP-Protocol-Version`, `Mcp-Method`ning
`Mcp-Name`. Valideeri `Host` ja olemasolev `Origin`.

Tulemused sisaldavad `resultType`; hoia helistajast sõltuvad vahemäluvihjed privaatsena ja
autoriseeri vahemällu salvestatud lugemised uuesti. Täiendav sisend kasutab MRTR-i, mitte serveri algatatud
sõltumatuid päringuid. Seo terviklus kaitstult `requestState` järgmisega:
helistaja, algne toiming ja aegumine; autoriseeri korduspäringud uuesti ning jõusta
ühekordsus, kui see on nõutav.

## 🏔️ Praktiline turbekoolitus

Praktiliste rakenduskogemuste saamiseks soovitame **[MCP turbe tippkohtumise töötuba (Sherpa)](https://azure-samples.github.io/sherpa/)** – põhjalik juhendatud teekond MCP-serverite turvamiseks Azure'is. Töötoas käsitletakse kõiki OWASP MCP Top 10 riske metoodika „haavatav → kasuta ära → paranda → valideeri” abil.

Kõik selle dokumendi tavad on kooskõlas juhendiga **[OWASP MCP Azure'i turbe juhend](https://microsoft.github.io/mcp-azure-security-guide/)** Azure'i-põhiste rakendusjuhiste saamiseks.

## MCP rakenduste olulised turbetavad

Model Context Protocol toob kaasa ainulaadseid turbeprobleeme, mis ulatuvad
tavapärasest tarkvaraturbest kaugemale. Need tavad käsitlevad põhinõudeid
ja MCP-spetsiifilisi ohte, sealhulgas prompt injection'it, tööriista
mürgitamist, olekuviida kaaperdamist, segadusse aetud vahendaja probleeme ning loa
läbivoolu haavatavusi.

### **KOHUSTUSLIKUD turbenõuded** 

**MCP spetsifikatsiooni kriitilised nõuded:**

> **EI TOHI**: MCP-serverid **EI TOHI** vastu võtta ühtegi luba, mida pole sõnaselgelt MCP-serverile väljastatud
> 
> **PEAVAD**: autoriseerimist rakendavad MCP-serverid **PEAVAD** valideerima KÕIK sissetulevad päringud
>  
> **EI TOHI**: MCP-serverid **EI TOHI** käsitlema olekuviida omamist autentimisena
>
> **PEAVAD**: staatilist kolmanda osapoole kliendi ID-d kasutavad MCP-puhverserverid **PEAVAD**
> saama igalt MCP-kliendilt nõusoleku enne autoriseerimise edastamist

---

## 1. **Loa turve ja autentimine**

**Autentimise ja autoriseerimise meetmed:**
   - **Põhjalik autoriseerimise ülevaatus**: Auditeeri põhjalikult MCP-serveri autoriseerimisloogikat, et tagada ressurssidele juurdepääs ainult ettenähtud kasutajatele ja klientidele
   - **Välise identiteedipakkuja integreerimine**: Kasuta kohandatud autentimise loomise asemel väljakujunenud identiteedipakkujaid, näiteks Microsoft Entra ID-d
   - **Loa sihtrühma valideerimine**: Valideeri alati, et load oleks sõnaselgelt sinu MCP-serverile väljastatud – ära kunagi võta vastu ülesvoolu lube
   - **Nõuetekohane loa elutsükkel**: Rakenda turvalist loa vahetamist ja aegumispoliitikaid ning väldi loa kordusründeid
   - **Ressursside avastamine**: Avalda RFC 9728 metaandmed ja `resource_metadata`
     challenge; lisa RFC 8707 `resource` autoriseerimis- ja loapäringutesse
   - **Väljastaja sidumine**: Salvesta registreeringud ja load väljastaja järgi ning
     registreeri end uuesti, kui valitakse uus autoriseerimisserver

**Loa turvaline talletamine:**
   - Kasuta kõigi saladuste jaoks Azure Key Vaulti või samaväärset turvalist mandaadisalvestit
   - Krüpteeri load nii salvestamisel kui ka edastamisel
   - Vaheta mandaate regulaarselt ja jälgi volitamata juurdepääsu

## 2. **Olekviida ja transpordikihi turve**

**Rakenduse oleku turvalised tavad:**

- **Läbipaistmatud olekuviidad**: Kasuta turvalisi, mittedeterministlikke viitasid päringute vahel säilitatava
   rakenduse oleku jaoks
- **Kasutajapõhine sidumine**: Seo viidad serveripoolselt autentitud
   põhisubjektiga ja lükka tagasi nende kasutamine teise kasutaja poolt
- **Elutsükli haldus**: Aegu ja tühista viidad, et piirata haavatavuse
   ajavahemikke
- **Päringupõhine autoriseerimine**: Ära kunagi käsitle olekuviita autentimisena;
   autoriseeri iga päring, milles seda esitatakse

**Transpordikihi turve:**

- Nõua tootmiskeskkonnas kaugühendusega HTTP-transpordi jaoks HTTPS-i
- Kasuta kohalike stdio-serverite puhul protsesside eraldamist ja keskkonnamandaate
- Seadista tänapäevane TLS koos nõuetekohase sertifikaatide vahetamise ja valideerimisega

## 3. **Tehisintellektispetsiifiliste ohtude kaitse** 🤖

**Prompt injection'i kaitse:**
   - **Microsoft Prompt Shields**: Kasuta Microsoft Prompt Shieldsi pahatahtlike juhiste täiustatud tuvastamiseks ja filtreerimiseks
   - **Sisendi valideerimine**: Valideeri argumendid ja jõusta autoriseerimine; ainult sisendi valideerimine ei hoia ära kõiki prompt injection'i ega segadusse aetud vahendaja ründeid
   - **Sisu piirid**: Käsitle tööriista väljundit, ressursiteksti ja metaandmeid kui
     usaldamata andmeid. Eraldajad ja klassifikaatorid ei ole autoriseerimise meetmed

**Tööriista mürgitamise ennetamine:**
   - **Tööriista metaandmete valideerimine**: Rakenda tööriistamääratluste tervikluskontrolle ja jälgi ootamatuid muudatusi
   - **Dünaamiline tööriistade jälgimine**: Jälgi käitusaegset käitumist ja seadista ootamatute täitmismustrite jaoks hoiatused
   - **Kinnitamise töövood**: Nõua tööriistade muudatuste ja võimaluste muutmise jaoks kasutaja selgesõnalist kinnitust

## 4. **Juurdepääsukontroll ja õigused**

**Vähimate õiguste põhimõte:**
   - Anna MCP-serveritele ainult ettenähtud funktsionaalsuse jaoks vajalikud minimaalsed õigused
   - Rakenda rollipõhist juurdepääsukontrolli (RBAC) üksikasjalike õigustega
   - Vaata õigused regulaarselt üle ja jälgi pidevalt õiguste eskaleerimist

**Käitusaegsed õiguste kontrollid:**
   - Rakenda ressursside piiranguid, et vältida ressursside ammendumise ründeid
   - Kasuta tööriistade täitmiskeskkondade eraldamiseks konteinereid  
   - Piira failisüsteemi juurdepääsu pärast kanoonimist ja sümbollinkide lahendamist;
     selgesõnalised teeargumendid ja ressursi URI-d ei anna õigusi
   - Rakenda haldusfunktsioonide jaoks ajutist juurdepääsu

## 5. **Sisuohutus ja seire**

**Sisuohutuse rakendamine:**
   - **Azure Content Safety integreerimine**: Kasuta Azure Content Safetyt kahjuliku sisu, jailbreak-katsete ja poliitikate rikkumiste tuvastamiseks
   - **Käitumise analüüs**: Rakenda käitusaegset käitumise jälgimist, et tuvastada MCP-serveri ja tööriistade täitmise kõrvalekaldeid
   - **Põhjalik logimine**: Logi kõik autentimiskatsed, tööriistakutsed ja turbesündmused turvalisse võltsimiskindlasse talletuskohta

**Pidev seire:**
   - Reaalajas hoiatused kahtlaste mustrite ja volitamata juurdepääsukatsete kohta  
   - Integreeri SIEM-süsteemidega turbesündmuste keskseks haldamiseks
   - Auditeeri regulaarselt MCP-rakenduste turvet ja korralda läbistusteste

## 6. **Tarneahela turve**

**Komponentide kontrollimine:**
   - **Sõltuvuste skannimine**: Kasuta kõigi tarkvarasõltuvuste ja tehisintellekti komponentide automaatset haavatavuste skannimist
   - **Päritolu valideerimine**: Kontrolli mudelite, andmeallikate ja väliste teenuste päritolu, litsentsi ja terviklust
   - **Allkirjastatud paketid**: Kasuta krüptograafiliselt allkirjastatud pakette ja kontrolli allkirju enne juurutamist

**Turvaline arendustorustik:**
   - **GitHub Advanced Security**: Rakenda saladuste skannimine, sõltuvuste analüüs ja CodeQL-i staatiline analüüs
   - **CI/CD turve**: Integreeri turbe valideerimine kogu automaatsesse juurutustorustikku
   - **Artefaktide terviklus**: Rakenda juurutatud artefaktide ja konfiguratsioonide krüptograafiline kontrollimine

## 7. **OAuthi turve ja segadusse aetud vahendaja ennetamine**

**OAuth 2.1 rakendamine:**

- **PKCE**: Kasuta autoriseerimiskoodi voogu koos meetodiga **S256**
- **Kliendi registreerimine**: Eelista Client ID Metadata Documentsi või
  eelregistreerimist; kasuta aegunud dünaamilist kliendi registreerimist ainult
  ühilduvuse varuvariandina
- **Selgesõnaline nõusolek**: Staatilist kolmanda osapoole kliendi ID-d kasutavad MCP-puhverserverid peavad
  saama igalt MCP-kliendilt nõusoleku enne autoriseerimise edastamist
- **Ümbersuunamise URI valideerimine**: Nõua ümbersuunamise URI ja kliendi ID täpset kontrolli
- **Vastuse väljastaja**: Võrdle olemasolevat RFC 9207 `iss` täpselt väärtusega
  valideeritud väljastaja, mis salvestati enne ümbersuunamist, isegi kui sellest ei teatatud.
  Puuduva välja korral lükka päring tagasi `iss` kui toe olemasolust oli teatatud, enne koodivahetust
- **CIMD ja avastamise SSRF**: Valideeri metaandmete identiteet ja ümbersuunamise URI-d.
  Piira väljaminevat liiklust, lahendatud IP-aadresse, ümbersuunamisi, DNS-i muudatusi, vastuse suurust ja
  ajalõppe; ära eelda, et HTTPS-i URL-i hankimine on ohutu

### Pärandlahenduste märkused

[Roots, Sampling, Logging ja DCR on aegunud](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
kuid pole sellest redaktsioonist eemaldatud. Eelista selgesõnalisi teeargumente koos piiranguga,
pakkuja otse-API-sid, standardveavoogu/OpenTelemetryt ja CIMD-d või eelregistreerimist.
Kui protokolli logimine säilitatakse, määra `io.modelcontextprotocol/logLevel` see
iga päringu `_meta`väljal; ära kasuta püsivat logimistaseme seadet.

**Puhverserveri turve:**

- Väldi autoriseerimisest möödahiilimist staatilise kliendi ID ärakasutamise kaudu
- Rakenda kolmanda osapoole API-dele juurdepääsuks nõuetekohased nõusoleku töövood
- Jälgi autoriseerimiskoodide vargust ja volitamata API-juurdepääsu

## 8. **Intsidentidele reageerimine ja taastamine**

**Kiire reageerimise võimalused:**
   - **Automaatne reageerimine**: Rakenda mandaatide vahetamise ja ohtude ohjeldamise automatiseeritud süsteeme
   - **Tagasipööramise protseduurid**: Võimalus naasta kiiresti teadaolevalt heade konfiguratsioonide ja komponentide juurde
   - **Kohtuekspertiisi võimalused**: Üksikasjalikud auditijäljed ja logid intsidentide uurimiseks

**Teavitamine ja koordineerimine:**
   - Selged turbeintsidentide eskaleerimise protseduurid
   - Integreerimine organisatsiooni intsidendihalduse meeskondadega
   - Korralda regulaarselt turbeintsidentide simulatsioone ja õppusi

## 9. **Vastavus ja juhtimine**

**Õigusnormidele vastavus:**
   - Veendu, et MCP-rakendused vastavad valdkonnapõhistele nõuetele (GDPR, HIPAA, SOC 2)
   - Rakenda tehisintellekti andmetöötluse jaoks andmete klassifitseerimise ja privaatsuse kaitse meetmeid
   - Koosta vastavusauditi jaoks põhjalik dokumentatsioon

**Muudatuste haldus:**
   - Rakenda kõigi MCP-süsteemi muudatuste jaoks ametlikud turbeülevaatuse protsessid
   - Kasuta konfiguratsioonimuudatuste jaoks versioonihaldust ja kinnitamise töövooge
   - Hinda regulaarselt vastavust ja analüüsi puudujääke

## 10. **Täiustatud turbekontrollid**

**Nullusalduse arhitektuur:**
   - **Ära usalda kunagi, kontrolli alati**: Kontrolli pidevalt kasutajaid, seadmeid ja ühendusi
   - **Mikrosegmenteerimine**: Üksikuid MCP-komponente eraldavad üksikasjalikud võrgukontrollid
   - **Tingimusjuurdepääs**: Riskipõhised juurdepääsukontrollid, mis kohanduvad praeguse konteksti ja käitumisega

**Rakenduse käitusaegne kaitse:**
   - **Rakenduse käitusaegne enesekaitse (RASP)**: Rakenda RASP-meetodeid ohtude reaalajas tuvastamiseks
   - **Rakenduse jõudluse seire**: Jälgi jõudluse kõrvalekaldeid, mis võivad viidata rünnakutele
   - **Dünaamilised turbepoliitikad**: Rakenda turbepoliitikaid, mis kohanduvad vastavalt praegusele ohumaastikule

## 11. **Microsofti turb ökosüsteemi integreerimine**

**Microsofti turbe terviklik lahendus:**
   - **Microsoft Defender for Cloud**: MCP töökoormuste pilveturbe seisundi haldus
   - **Azure Sentinel**: Pilvepõhised SIEM-i ja SOAR-i võimalused täiustatud ohtude tuvastamiseks
   - **Microsoft Purview**: Tehisintellekti töövoogude ja andmeallikate andmehaldus ja vastavus

**Identiteedi- ja juurdepääsuhaldus:**
   - **Microsoft Entra ID**: Ettevõtte identiteedihaldus tingimusjuurdepääsu poliitikatega
   - **Privileged Identity Management (PIM)**: Ajutine juurdepääs ja kinnitamise töövood haldusfunktsioonide jaoks
   - **Identity Protection**: Riskipõhine tingimusjuurdepääs ja automaatne ohtudele reageerimine

## 12. **Turbe pidev areng**

**Ajakohasena püsimine:**
   - **Spetsifikatsiooni jälgimine**: Vaata MCP spetsifikatsiooni uuendused ja turbejuhiste muudatused regulaarselt üle
   - **Ohuteave**: Integreeri tehisintellektispetsiifilised ohuvood ja kompromiteerituse indikaatorid
   - **Turbekogukonnas osalemine**: Osale aktiivselt MCP turbekogukonna tegevuses ja haavatavuste avalikustamise programmides

**Kohanduv turve:**
   - **Masinõppe turve**: Kasuta uute ründemustrite tuvastamiseks masinõppel põhinevat anomaaliatuvastust
   - **Ennustav turbeanalüütika**: Rakenda ennetavaks ohtude tuvastamiseks ennustusmudeleid
   - **Turbe automatiseerimine**: Uuenda turbepoliitikaid automaatselt ohuteabe ja spetsifikatsiooni muudatuste põhjal

---

## **Olulised turberessursid**

### **Ametlik MCP dokumentatsioon**
- [MCP spetsifikatsioon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP turvalisuse parimad tavad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP autoriseerimise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-i MCP turvalisuse ressursid**
- [OWASP-i MCP Azure’i turvajuhend](https://microsoft.github.io/mcp-azure-security-guide/) - Põhjalik OWASP-i MCP Top 10 koos Azure’i juurutusjuhistega
- [OWASP-i MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Ametlikud MCP turvariskid OWASP-ilt
- [MCP turvatippkohtumise töötuba (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP turvalisuse praktiline koolitus Azure’is

### **Microsofti turbelahendused**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID turvalisus](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Turvastandardid**
- [OAuth 2.0 turvalisuse parimad tavad (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP-i suurte keelemudelite Top 10](https://genai.owasp.org/)
- [NIST-i tehisintellekti riskijuhtimise raamistik](https://www.nist.gov/itl/ai-risk-management-framework)

### **Juhendid juurutamiseks**
- [Azure API Managementi MCP autentimise lüüs](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID koos MCP-serveritega](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Turvateade:** MCP turvatavad arenevad kiiresti. Kontrollige alati
> kehtivat [MCP spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/)
> ja [ametlikku turbedokumentatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> enne juurutamist.

## Kokkuvõte

Tokenite valideerimine, juurdepääsuotsused, oleku omandiõiguse kontrollid ja sisu
kontrollimine kaitsevad erinevaid piire. Ükski neist ei asenda teisi.

## Mis järgmiseks

- Eelmine: [Turvalisuse kiirülevaade](./mcp-best-practices.md)
- Järgmine valikuline samm: [MCP turvakontrollid](./mcp-security-controls.md)
- Tagasi: [Turvamooduli ülevaade](./README.md)
- Jätka põhiteekonda: [Lihtne autentimine](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->