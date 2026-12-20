# Suplanuokite „OAuth“ apsaugotą MCP diegimą su „Azure“

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
„Azure Container Apps“ talpina konteinerį; „Azure API Management“ (APIM) yra
šliuzas prieš MCP galinį punktą.

**5 etapas · Pažengusiesiems · Numatoma trukmė – 60–120 min.**, neįskaitant parengimo, atsisiuntimų
ir debesijos išteklių parengimo. Pirmiausia užbaikite [02 modulio saugumo pamoką](../../02-Security/README.md),
ir [vietinę „OAuth“ pamoką](README.md), taip pat [09 modulį](../../09-CaseStudy/README.md).
APIM yra šliuzas, galintis autentifikuoti ir nukreipti užklausas prieš joms pasiekiant
jūsų vidinę sistemą; jis nepakeičia jos autorizacijos patikrų.
Kelių šaltinių išteklių bendrinimas (CORS) nustato, kurių naršyklės šaltinių turinį galima skaityti iš
atsakymų; tai nėra autorizacijos pakaitalas.
„OpenID Connect“ (OIDC) yra tapatybės lygmuo, sukurtas „OAuth“ pagrindu.

> [!IMPORTANT]
> Šis priedas yra diegimo projektavimo kontrolinis sąrašas, o ne išbandyta „Azure“
> diegimo instrukcija. Nepakeistas vietinis demonstracinis pavyzdys nėra
> paruoštas viešam srautui. Vietinių bandymų metu nebuvo naudojama jokia „Container App“, APIM politika, išorinis tapatybės
> teikėjas ar debesijos kredencialai.

## Ko išmoksite

- Nustatyti viešąjį MCP išteklių ir autorizacijos serverio leidėją.
- Apibūdinti šliuze ir vidinėje sistemoje būtinas patikras.
- Suplanuoti priėmimo bandymus prieš paskelbiant diegimą paruoštu gamybai.

## Tikslinės versijos ir išbandytas pradinis kodas

| Komponentas | Tikslas |
|---|---|
| MCP specifikacija | 2026-07-28 |
| „Java“ LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Žr. [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js, skirtas „Inspector“ | 26.14.0 |

Pradėkite nuo [vietinės sąrankos ir „Inspector“ instrukcijų](README.md). Tikrasis
įgyvendinimas, o ne antras konfigūracijos pavyzdys, yra pagrindinis šaltinis:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) užregistruoja
  pasveikinimo įrankį ir „loopback“ Host/šaltinių leidžiamųjų sąrašus.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  atskiria autorizacijos serverio ir išteklių serverio filtrus, skelbia
  apsaugoto ištekliaus metaduomenis ir tikrina leidėją, ištekliaus auditoriją bei apimtį.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) apibrėžia
  vietinį leidėją, išteklių ir prievadą.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  tikrina vietinį žetonų išdavimą, metaduomenis, autentifikuotus MCP iškvietimus ir
  transporto atmetimo atvejus.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  tikrina kliento konfigūraciją ir atmeta neteisingus JWT leidėjus bei auditorijas.

Šie bandymai nepatvirtina, kad šliuzas išsaugo tą pačią elgseną.
Šiame pratime nepateikiama paruošta diegti APIM politika.

## Pasirinkite viešąjį išteklių ir leidėją

„ **Leidėjas** nurodo autorizacijos serverį, kuris pasirašo žetonus.
„ **Ištekliaus auditorija** nurodo API, kurią žetonas gali pasiekti. Kliento ID
nurodo iškviečiančią programą; tai nėra MCP ištekliaus auditorija.

Pavyzdžiui, toliau pateiktos reikšmės yra projektavimo vietaženkliai, o ne įdiegti galiniai punktai:

| Parametras | Pavyzdys | Būtinas suderinamumas |
|---|---|---|
| Viešasis MCP išteklius | `https://mcp.example.com/mcp` | Kliento `resource` parametras, JWT auditorija, APIM auditorijos patikra ir vidinės sistemos auditorijos patikra |
| Autorizacijos serverio leidėjas | `https://login.example.com/tenant` | Teikėjo metaduomenys, JWT leidėjas, APIM pasitikėjimas ir vidinės sistemos pasitikėjimas |
| Privalomas leidimas | `mcp.access` | Žetono leidimai ir abiejų – šliuzo bei/vidinės sistemos – autorizacijos taisyklės |
| Apsaugoto ištekliaus metaduomenys | Viešasis HTTPS URL, skelbiamas MCP iššūkyje | Metaduomenų `resource` lauke nurodomas viešasis MCP išteklius; `authorization_servers` lauke nurodomas patikimas leidėjas |

Kaip auditoriją naudokite viešojo MCP ištekliaus URI, net jei APIM pasiekia
kitą privatų vidinės sistemos pagrindinio kompiuterio vardą. Šios reikšmės turi sutapti, o ne
silpninkite tikrinimo, kad būtų priimtas kliento ID arba nesusijusios API žetonas.

Pavyzdyje naudojamas vietinis kliento kredencialų suteikimo srautas, atmintyje laikomas klientų registras
ir paleidimo metu sugeneruoti pasirašymo raktai. Pakeitus `DEMO_OAUTH_ISSUER` arba
`DEMO_OAUTH_RESOURCE` pasikeičia demonstracinio pavyzdžio adresai; tai nesieja jo su išoriniu
tapatybės teikėju, neišsaugo raktų ir nesukonfigūruoja gamybinės aplinkos pasitikėjimo.

Prieš diegdami įgyvendinkite ir patikrinkite atskirą integraciją su autorizacijos serveriu,
kurioje būtų užtikrintas ilgalaikis raktų keitimas ir kredencialų valdymas. Prieš
diegimą interaktyviesiems klientams būtina „OAuth 2.1“ autorizavimo kodo eiga su
PKCE, autorizacijos atsakymo leidėjo tikrinimas ir dabartiniai klientų registravimo
reikalavimai; pirmenybę teikite CIMD, o ne pasenusiam DCR. Vietinis įrenginių tarpusavio
demonstracinis pavyzdys šių interaktyviųjų srautų neįgyvendina. Laikykitės
[dabartinių MCP autorizacijos reikalavimų](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Parenkite „Container App“ perimetrą

Šiam tinkintam „Java“ serveriui naudokite atskirą konteinerio programą. Konteinerio
talpinimas automatiškai neprideda ir neatnaujina MCP autorizacijos.

1. Sukurkite projektą ir patikrinkite jį vietoje pagal [README](README.md), tada
   sukurkite [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) aplinkoje, kurioje veikia „Docker“. Konteinerio
   vykdymas vietiniais „Maven“ bandymais nepatikrinamas.
2. Planuokite naudoti šio pavyzdžio nurodytą įeinančio srauto paskirties prievadą **8081**, . Numatytasis nustatymas
   `SERVER_ADDRESS=127.0.0.1` nepasiekiamas per konteinerio prievado persiuntimą.
   Susiejimas konteinerio viduje su `SERVER_ADDRESS=0.0.0.0` būtinas įeinančiam srautui,
   tačiau dėl to programa netampa tinkama viešam naudojimui.
3. Palikite SDK antraštės tikrintuvą. Vietinius leidžiamųjų sąrašus pakeiskite
   peržiūrėtomis, aiškiai nurodytomis vidinės sistemos/ir šliuzo Host reikšmėmis bei patvirtintais naršyklės Origin šaltiniais
   pasirinktai topologijai. Nepašalinkite tikrinimo ir nenaudokite neribotų
   pakaitos simbolių, kad maršrutizavimas veiktų. Persiųstomis antraštėmis pasitikėkite tik iš
   jūsų valdomo šliuzo.
4. Pirmenybę teikite privačiai vidinei sistemai, kurią gali pasiekti APIM, arba apribokite jos įeinantį srautą iki
   numatyto šliuzo tinklo. Nedarykite „Container App“ viešai
   pasiekiamos vien tam, kad supaprastintumėte šliuzo konfigūraciją.
5. Viešajame perimetre reikalaukite HTTPS ir tikrinkite vidinės sistemos TLS sertifikatus.
   Laikykite kredencialus valdomose paslaptyse arba „Key Vault“, o ne atvaizdo sluoksniuose,
   komandose ar pradinio kodo failuose.
6. Prieš pridėdami replikų išspręskite raktų išsaugojimo ir teikėjo integravimo klausimus.
   Nepakeisto demonstracinio pavyzdžio kiekvieno proceso pasirašymo raktai nėra bendra tapatybės
   tarnyba ir pasikeičia jai paleidus iš naujo.

Apie palaikomas talpinimo ir įeinančio srauto parinktis skaitykite
[MCP „Container Apps“ aplinkoje](https://learn.microsoft.com/azure/container-apps/mcp-overview)
ir [„Container Apps“ įeinantis srautas](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Sukonfigūruokite APIM perimetrą

Naudokite APIM esamam MCP HTTP galiniam punktui apsaugoti ir srautui nukreipti. Nemanykite,
kad įjungus valdomą MCP funkciją atnaujinamas vidinės sistemos protokolas.

**Tikrinkite abiejuose perimetruose.** Sukonfigūruokite tinkamą žetonų tikrinimo
politiką, kuri prieš nukreipdama įrankių užklausas patikrintų patikimą parašą, leidėją, galiojimo laiką, viešojo MCP auditoriją
ir būtiną leidimą. Atsižvelkite į tikrąjį teikėjo apimties arba programos leidimo
teiginio formatą. Palikite įjungtą vidinės sistemos JWT ir leidimų
tikrinimą, net kai APIM tikrina tą pačią užklausą.

APIM `validate-jwt` politika gali naudoti teikėjo „OpenID Connect“ aptikimo
dokumentą pasirašymo raktams rasti. Naudokite tikrojo teikėjo palaikomus metaduomenis
ir raktų keitimo konfigūraciją. Šiame demonstraciniame pavyzdyje OIDC aptikimas neįjungtas:
nemanykite, kad `/.well-known/openid-configuration` egzistuoja, ir nepainiokite
autorizacijos serverio aptikimo su MCP apsaugoto ištekliaus metaduomenimis.

**Užtikrinkite metaduomenų pasiekiamumą.** Apsaugoto ištekliaus metaduomenis nukreipkite nereikalaudami
prieigos žetono, kurį klientai bando gauti. Išsaugokite 401
`WWW-Authenticate` iššūkį ir jo `resource_metadata` URL. Iššūkyje
ir metaduomenyse turi būti pasiekiami viešieji HTTPS URL, o ne „loopback“ ar
privatūs konteinerio adresai. Jei APIM atmeta užklausą jai nepasiekus
vidinės sistemos, pačios APIM 401 atsakyme turi būti pateiktas tinkamas metaduomenų iššūkis.
Autorizacijos serverio aptikimą ir žetonų galinius punktus palikite už MCP įrankių
maršruto prieigos žetono reikalavimo ribų; žetonų galiniame punkte vis tiek būtinas jo
teikėjo kliento autentifikavimas.

Sujungtas vietinis demonstracinis pavyzdys sukuria metaduomenų iššūkį pagal vietinį leidėją,
nes abu vaidmenys naudoja tą patį šaltinį. Norint atskirti autorizacijos serverį
nuo MCP ištekliaus, reikia pritaikyti šią logiką ir ją išbandyti per
šliuzą; vien adresų ypatybių pakeitimo nepakanka.

**Išsaugokite protokolą.** Persiųskite POST `/mcp`, JSON turinį, įskaitant
kiekvienos užklausos `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ir
būtinas turinio suderinimo antraštes. Išsaugokite JSON-RPC klaidas ir srautinius
POST atsakymus, nepakeisdami jų prisijungimo HTML, nekaupdami eigos duomenų iki
užbaigimo ir nenustatydami netinkamos skirtojo laiko ribos. Nepridėkite paleidimo patikros,
seanso antraštės ar tęsiamo GET transporto. Nebendrinkite autentifikuotų
MCP rezultatų talpykloje tarp skirtingų iškvietėjų.

**Nepersiųskite nesusijusių žetonų.** Tas pats su MCP ištekliumi susietas nešiklio
žetonas gali būti persiųstas per APIM į jai skirtą MCP vidinę sistemą, kur jis tikrinamas dar kartą.
Tai šliuzo atliekamas persiuntimas vienam loginiam ištekliui, o ne leidimas priimti
žetoną, išduotą kitai API, ar perduoti jį tolesnei tarnybai. Gaukite
atskirus, tinkamai įgaliotus ir tinkamai nukreiptus kredencialus iškvietimams į tolesnes tarnybas.
Niekada neišjunkite vidinės sistemos tikrinimo ir nekeiskite auditorijos patikrų, kad žetonas būtų
priimtas.

Žr. [MCP prieigos apsauga naudojant APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
ir [„validate-jwt“ politikos aprašą](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Diegimo priėmimo kontrolinis sąrašas

Atlikite šiuos patikrinimus viešajame šliuze ir užrašykite tikrąsias komandas
bei jų išvestį, prieš teigdami, kad diegimas veikia:

- Negavus žetono, grąžinamas 401 atsakymas su pasiekiamu apsaugoto ištekliaus metaduomenų
  iššūkiu; metaduomenyse nurodomas viešasis išteklius ir patikimas leidėjas.
- Tiek APIM, tiek vidinė sistema atmeta netinkamą leidėją, auditoriją ar leidimus, pasibaigusio galiojimo žetonus
  ir netinkamus parašus. Nėra alternatyvaus maršruto, kuriuo būtų galima apeiti patikras.
- Įgaliotas klientas, naudojantis dabartinį protokolą, aptinka serverį, išvardija ir iškviečia
  `hello`įrankį ir per APIM gauna laukiamą pasveikinimą.
- Neapdorotuose atsakymuose išsaugoma `resultType`; nepalaikomos versijos atmetamos;
  Origin/ir Host apsaugos bei tik POST naudojimo taisyklė lieka veiksmingos.
- Jei naudojamas srautinis perdavimas, išsaugoma eiga ir užbaigimas. Šliuzo kaupimas talpykloje,
  CORS, klaidų politika ir skirtieji laikai nekeičia MCP sutarties.
- Paleidimo iš naujo, pasirašymo raktų keitimo ir replikų bandymai išsaugo numatytą
  autorizacijos elgseną ir neatskleidžia žetonų žurnaluose.

Vietinių „Java“ ir „Inspector“ bandymų rezultatai taikomi tik vietiniam pavyzdžiui; jie nepatvirtina
„Azure“ diegimo elgsenos. Patikrinkite „Azure“ išteklius, maršrutizavimą, politikas,
pasitikėjimą teikėju ir diegimo išlaidas pagal savo sukonfigūruotą diegimą.

## Patikra ir kitas žingsnis

Jei šliuzas patikrina žetoną, ar vidinė sistema gali praleisti savo auditorijos ir
leidimų patikras? Ne. Taikykite autorizaciją ir patikrinkite ją abiejuose perimetruose.
Šis priedas yra projektavimo pratimas, o ne diegimo instrukcija. Grįžkite į
[pažengusiesiems skirtų temų rodyklę](../README.md) ir pasirinkite kitą 5 etapo temą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->