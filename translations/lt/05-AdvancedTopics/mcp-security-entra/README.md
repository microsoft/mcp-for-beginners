# Microsoft Entra ID ir MCP autorizavimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Vietiniuose Python pratimuose naudojama Python **3.13.17**, `mcp` **2.3.0**, ir
`azure-identity` **1.27.0**. Apsaugotas
[Java pavyzdys](../mcp-oauth2-demo/README.md) naudoja Java **25.0.5.1+2**,
Spring AI **2.1.0**, ir MCP Java SDK. **2.2.0**.

**3 etapas · Vidutinis · Numatyta trukmė 60–120 minučių**, neįskaitant parengimo,
atsisiuntimų ir debesijos išteklių parengimo. Pirmiausia užbaikite [02 modulio saugumo](../../02-Security/README.md),
[paprastojo autentifikavimo](../../03-GettingStarted/11-simple-auth/README.md),
ir [vietinio OAuth pamoką.](../mcp-oauth2-demo/README.md).

Microsoft Entra ID yra tapatybės teikėjas. Jis išduoda žetonus, kuriuos atskirai
sukonfigūruotas MCP serveris gali patikrinti; vien programos registravimas
neapsaugo galinio punkto.

Toliau pateiktame sraute vartojami šie terminai:

| Terminas | Reikšmė |
| --- | --- |
| Išdavėjas | Autorizavimo serveris, išdavęs žetoną |
| Auditorija | Išteklius, kuriam skirtas žetonas |
| Apimtis arba vaidmuo | Operacijai prašomas arba suteiktas leidimas |
| JWT | JSON žiniatinklio žetonas su pasirašytomis išlygomis, pavyzdžiui, išdavėjo ir auditorijos |
| OIDC | OpenID Connect – OAuth pagrindu sukurtas tapatybės nustatymo sluoksnis |
| SSRF | Serverio pusės užklausų klastojimas – kai serveris paskatinamas pasiekti nenumatytą paskirties vietą |
| PKCE | Įrodymo rakto naudojimas keičiant kodą – mechanizmas, susiejantis autorizavimo kodą su jo paprašiusiu klientu |
| CIMD | Kliento ID metaduomenų dokumentai – būdas skelbti kliento registracijos informaciją |
| DCR | Dinaminė kliento registracija – dabartinėje MCP specifikacijoje nebenaudojamas registracijos mechanizmas |

## Mokymosi tikslai

- Atskirti viešuosius ir konfidencialiuosius OAuth klientus nuo MCP serverių.
- Suplanuoti nuotolinio MCP ištekliaus registracijas sistemoje Entra.
- Kiekvienos operacijos metu tikrinti auditoriją, išdavėją, apimtis ir programos vaidmenis.
- Atskirti MCP autorizavimą nuo tolesnėms sistemoms skirtų Foundry prisijungimo duomenų.
- Prieš diegimą, kuriam reikia prisijungimo duomenų, išbandyti vietines autorizavimo ribas.

## Vaidmenys ir srautas

MCP serveris yra apsaugotas išteklius. MCP klientas gauna prieigos žetoną
šiam ištekliui. Entra ID yra išorinis tapatybės ir autorizavimo
teikėjas; modelis nėra nė vienas iš šių komponentų.

Stalinio kompiuterio arba naršyklės programa paprastai yra **viešasis klientas,**, neatsižvelgiant į tai, ar jos
MCP serveris yra vietinis, ar nuotolinis. Ji negali saugiai saugoti kliento slaptojo rakto.
Tarnyba su apsaugotais prisijungimo duomenimis yra **konfidencialusis klientas.**. Vien serverio
vieta nenulemia kliento tipo.

Interaktyviojo HTTP kliento atveju:

1. Perskaitykite serverio 401 iššūkį ir RFC 9728 apsaugoto ištekliaus metaduomenis.
2. Suraskite pasirinktą autorizavimo serverį naudodami patvirtintus OAuth/OIDC metaduomenis.
3. Naudokite iš anksto užregistruotą klientą arba CIMD, jei teikėjas tai palaiko.
4. Prašykite autorizavimo kodo su PKCE S256, apsauga nuo CSRF ir
   RFC 8707 `resource` indikatoriumi šiam MCP ištekliui.
5. Prieš išpirkdami kodą, palyginkite bet kokį pateiktą autorizavimo atsakymo
   `iss` išdavėją tiksliai su užregistruotu išdavėju. Jei metaduomenyse nurodyta, kad išdavėjo
   palaikymas galimas, atmeskite ir trūkstamą `iss` taip pat.
6. Įtraukite tą patį ištekliaus indikatorių į žetono užklausą.
7. Siųskite auditorijai susietą prieigos žetoną su kiekviena MCP HTTP užklausa.

Prieš palygindami autorizavimo atsakymo išdavėją, jo nenormalizuokite.
Saugokite prisijungimo duomenis pagal juos išdavusį autorizavimo serverį, o ne vien pagal
serverio rodomąjį pavadinimą. DCR nebenaudojama; jei ją palaikote dėl suderinamumo,
naudokite tinkamą `application_type` ir su išdavėju susietą registraciją.

Entra programų registracijos ir palaikomi žetonų parametrai priklauso nuo jūsų
nuomotojo ir pasirinkto srauto. Patikrinkite integraciją pagal naujausias
Entra ir MCP gaires; netvirtinkite, kad protokolas atitinka reikalavimus, vien todėl, kad veikia
bendrinis OAuth nešiklio žetonas.

## Sąmoningai sukonfigūruokite nuotolinį išteklių

Užregistruokite ištekliaus programą ir nurodykite siaurai apibrėžtas deleguotas
teises ir/arba programos vaidmenis. Atskirai užregistruokite klientą kaip
atitinkamo viešojo/arba konfidencialiojo tipo, nurodydami tikslius peradresavimo URI. Naudokite
konkrečiam nuomotojui skirtą patikimą išdavėją, nebent esate aiškiai įdiegę ir
išbandę kelių nuomotojų pasitikėjimo politiką.

Išteklių serveris turi patikrinti JWT parašą pagal išdavėjo
patikimus raktus, išdavėją, numatytą auditoriją, laiko išlygas ir kiekvienam įrankiui
reikalingas apimtis arba vaidmenis. Nepakanka priimti bet kokį žetoną iš žinomo nuomotojo.
Saugiai laikykite raktus talpykloje ir palaikykite jų keitimą; neišjunkite parašo
arba galiojimo laiko tikrinimo, jei nepavyksta gauti metaduomenų.

Paskelbkite teisingus apsaugoto ištekliaus metaduomenis ir pateikite naudingą iššūkį per
savo MCP programą arba šliuzą. Vien Entra programos registracija nepaskelbia RFC 9728 metaduomenų jūsų MCP galiniam punktui.
MCP galiniam punktui.

## Transporto ir programos valdikliai

Nuotolinius galinius punktus pateikite per HTTPS. Vietiniam HTTP naudokite `127.0.0.1` ir
tikrinkite Host ir Origin pagal aiškiai apibrėžtus leidžiamų reikšmių sąrašus, kad sumažintumėte DNS
perrišimo riziką. OAuth/CIMD metaduomenų gavimą laikykite SSRF rizikos riba, įskaitant
peradresavimų ir pakartotinio DNS sprendimo tikrinimą.

Nepersiųskite gaunamo Foundry arba Graph žetono MCP serveriui ir neperduokite MCP žetono
nepakeisto tolesniam ištekliui. Gaukite atskirus autorizuotus prisijungimo
duomenis tolesniam ištekliui. Jei veikiate kaip OAuth tarpinis serveris, prieš pradinį srautą
užtikrinkite kiekvieno kliento naudotojo sutikimą; vien esamo sutikimo slapuko nepakanka.

MCP yra būsenos neturintis protokolas: kliento metaduomenys nėra tapatybė. Jei programa saugo
būseną tarp užklausų, susiekite prieigą su patvirtintu skambintoju ir iš naujo patikrinkite
autorizavimą kiekvieną kartą. 5 etapo [saugumo kontrolinis sąrašas](../mcp-security/README.md)
išsamiau nagrinėja rankenas ir kelių užklausų procesus.

## Išbandykite autorizavimo ribą

Naudokite [OAuth apsaugotą MCP pasisveikinimo pavyzdį,](../mcp-oauth2-demo/README.md) kad susipažintumėte su metaduomenimis,
su ištekliumi susietais žetonais, išdavėjo ir/auditorijos tikrinimu bei šiuolaikiniais įrankių iškvietimais.
Jame veikiantis autorizavimo serveris yra vietinis mašinų tarpusavio ryšio bandomasis pavyzdys,
**o ne Entra ID,**, jis nepalaiko naršyklės PKCE ar CIMD.

„ [Foundry“ tiltas](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
naudoja `DefaultAzureCredential` atskirai debesijos jungčiai užmegzti, o vietiniam antriniam procesui –
oficialų šiuolaikinį MCP klientą. Jo testuose imituojamas Foundry ir tikrinamos patvirtinimo
bei išvalymo ribos nenaudojant prisijungimo duomenų.

Vietinis pratimas neapima tiesioginio prisijungimo prie Entra, nuomotojo sutikimo, išorinio
autorizavimo serverio aptikimo ar Azure diegimo. Tam reikia sukonfigūruoto
nuomotojo ir išteklių. Atlikite šiuos bandymus prieš teigdami, kad
diegimas apsaugotas naudojant Entra ID.

## Pratimas

Aprašykite numatytą išdavėją, MCP ištekliaus URI/auditoriją, deleguotas apimtis arba
programos vaidmenis, peradresavimo URI ir kliento tipą. Išbandykite netinkamą išdavėją, netinkamą
auditoriją, pasibaigusio galiojimo žetoną, trūkstamą apimtį, pakeistus metaduomenis ir atmestą sutikimą.
Niekada neįklijuokite tikrų žetonų į šaltinio kodą, bloknotus, bandymų duomenis ar pranešimų tekstą.

Norėdami atlikti vietinį patikrinimą, dar kartą peržiūrėkite OAuth pavyzdžio `mvn clean verify` komandą.
Jo testai turėtų baigtis `BUILD SUCCESS` ir parodyti su ištekliumi susietą
autorizavimą be Entra nuomotojo. Jei vietinis patikrinimas nepavyksta, prieš tęsdami vadovaukitės Maven
klaida ir OAuth pamokos trikčių šalinimo veiksmais.

## Pasitikrinkite, ką išmokote

Ar galiojantis jūsų nuomotojo žetonas automatiškai suteikia teisę naudoti kiekvieną MCP įrankį?
Ne. Serveris taip pat turi patikrinti numatytą auditoriją ir kiekvienai operacijai reikalaujamas apimtis
arba vaidmenis. Vietinis pratimas nepatikrina veikiančio Entra diegimo.
ir nepatikrina veikiančio Entra diegimo.

## Nuorodos

- [MCP autorizavimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP saugumo geriausios praktikos](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft tapatybės platforma](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry autentifikavimas per Entra](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Kas toliau

**Ankstesnė:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Kita:** [MCP diegimų testavimas,](../../03-GettingStarted/08-testing/README.md),
o tada – diegimas.
Dar kartą peržiūrėkite [Foundry agento integravimą](../mcp-foundry-agent-integration/README.md)
5 etape.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->