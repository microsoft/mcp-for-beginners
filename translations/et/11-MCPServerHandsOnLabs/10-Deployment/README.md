# Juurutamisstrateegiad

See õppetund lähtub spetsifikatsioonist [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythoni **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Selles etapis pakendatakse [ühine kohalik rakendus](../solution/README.md), seejärel
määratletakse eraldi kaugjuurutuse vastuvõtutest.
Arvesta 45–90 minutiga, millele ei lisandu seadistamine ega ressursside loomine. Loe kõigepealt
[testimise kohta](../08-Testing/README.md) . Valikulise tõmmise loomine nõuab
Dockerit; tegelik juurdepääs andmebaasile eeldab laborit 04. Kaugjuurutus on kavandamise
ülesanne, mis nõuab täiendavat teostust ja heakskiidetud Azure’i ressursse.

## Õpieesmärgid

- Pakenda server mitmeastmelise konteinerijärguga.
- Kavanda Azure Container Appsi juurutus turvalise võrgundusega.
- Seadista PostgreSQL-i käideldavus ja taaste.
- Kavanda juurutustorud ja väljalaskeetapid.
- Skaleeri mõõdetud ressursipiirangute alusel.
- Seira juurutusi ja harjuta tagasipööramist.

## Paki stdio-rakendus

Loe faile [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ja
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Järg kasutab CPython 3.13.17,
paigaldab järgu virtuaalkeskkonda fikseeritud versioonidega otsesed sõltuvused
ning kopeerib lõplikku, mittejuurkasutajana töötavasse tõmmisesse ainult käitusaja lähtekoodi. Välja jäetakse `.env`,
testifailid, vahemälud ja kohalik virtuaalkeskkond.

Käivita `solution`, arvutis, kuhu otsustasid Dockeri paigaldada:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Teine käsk käivitab stdio-protsessi, mis ootab MCP-klienti. See ei
avalda porti ega loo HTTP-teenust. Lase ühilduval hostil see käivitada
`docker run --rm --interactive` keskkonnamuutujate edastamisega või saada sellele päringuid
testkliendi kaudu. Ära kasuta pseudo-TTY-d, mis võib stdio raamimise rikkuda.

Andmebaasi marsruut peab olema konteinerist **kättesaadav**; konteiner
`localhost` ei pääse ligi hosti PostgreSQL-i kuulajale. Kasuta heakskiidetud privaatset
ühendust ja korrektset TLS-i seadistust. Ära ava jagatud andmebaasi kõigile
võrguliidestele vaid selleks, et näide ühenduse saaks.

Müügi/skeemi/tervise kontrolli tööriistad ei vaja teenusepakkuja mandaate. Konteineri
otsing vajab lisaks heakskiidetud mitteinteraktiivset Entra mandaati või
sobivas hostis hallatavat identiteeti. Arendaja hostis olev Azure CLI sisselogimine
ei kandu automaatselt tõmmisesse. Ära kunagi lisa mandaate tõmmise kihtidesse.

Koosta, käivita ja skanni konteinerit oma keskkonnas. Süntaktiliselt korrektne
Dockerfile ei tõenda, et baastõmmis, binaarsed rattad või konteinerivõrk
töötavad igal platvormil.

## Kavanda kaugjuurutus Container Appsis

Azure Container Apps eeldab sissetuleva liikluse/kuulajaga töökoormust; stdio-protsess
ei ole võrguserver. Ära juuruta seda tõmmist avaliku sissetuleva liikluse taha ega
väida, et see on toimiv MCP-lõpp-punkt. **Sissetulev liiklus** on marsruut, mille kaudu võrgu
päringud teenusesse sisenevad; **kuulaja** võtab need päringud pordis vastu.

Kaugühenduse laienduse ülesande jaoks teosta ja testi kõigepealt
[HTTP autoriseerimispiir](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Kasuta ametliku SDK praegust olekuta Streamable HTTP rakendust koos päringu ulatuses
määratud identiteediga. Hoia autoriseerimise metaandmed nõutud viisil avalikud, kaitse tööriistade marsruute
ning valideeri Host- ja/Origin-päised sobivas kihis. Ära kasuta ühenduse
kleepuvust, seansiküpsist ega eksemplariülest rentniku muutujat autoriseerimisõiguse edastamiseks.

Heakskiidetud Azure’i tööriistu ja üle vaadatud taristumalli kasutades:

1. Vali sihtotstarbeline tellimus,/ressursirühm, regioon, privaatvõrk,
   register ja eelarve. Vaata kavandatud muudatused enne ressursside loomist üle.
1. Koosta/autenditud HTTP-laienduse tõmmis ja skanni see; talleta selle muutumatu
   räsi, sõltuvuste lahendus, lähtekoodi versioon ja protokolli tõendid.
1. Loo PostgreSQL Flexible Server privaatse ühenduse ja TLS-iga,
   luba heakskiidetud versiooniga pgvectori laiendus ning eralda ettevalmistamise,
   andmete laadimise ja kirjutuskaitstud käitusaja identiteedid.
1. Seadista Azure OpenAI jaoks hallatav identiteet ja allesjäänud mandaatide jaoks
   salajaste väärtuste viited. Ära salvesta ühendusstringe lähtekoodihoidlasse.
1. Seadista Container Appsi kuulaja,/sihtport ja selgesõnaline sissetuleva liikluse poliitika,
   päringute ajalõpud, ressursipiirangud ja autoriseerimisserveri metaandmed.
1. Juuruta piiratud lavastuskeskkonda ning käivita protokolli, tokeni,
   Origin-päise,/Host-päise, rentnike eraldatuse, tühistamise ja sõltuvuste tõrgete testid.
1. Vii muudatus edasi alles pärast kontrollide läbimist; säilita eelmine tõmmis ja/seadistus
   tagasipööramiseks. Eemalda kasutamata ülesande ressursid heakskiidetud protsessi järgi.

Need on operaatori juhendamisel tehtavad ülesanded, mitte käivitatud taristu loomise käsud ega
tootmisvalmis taristumall. Vaikimisi laboritestid ei loo Azure’i ressursse ega
tasulist juurutust.

## Piira skaleerimist ja taga käideldavus

Arvuta võimalike ühenduste koguarv valemiga **koopiate arv korda ühendusekogumi maksimumsuurus,**,
jättes ruumi haldustoimingutele, migratsioonidele ja andmete laadimisele. Skaleeri mõõdetud samaaegse töökoormuse, ühendusekogumi ooteaja, latentsuse ja teenusepakkuja kvoodi järgi,
mitte üksnes protsessori kasutuse alusel. Väldi korduspäringute tulva pärast teenusepakkuja päringupiirangut või andmebaasi tõrkesiiret.
Ära skaleeri ainult protsessorituumade arvu põhjal. Väldi korduspäringute tulva pärast teenusepakkuja päringupiirangut või andmebaasi tõrkesiiret.

Luba organisatsiooni nõutud PostgreSQL-i kõrge käideldavus ((HA),),
ajahetketaaste,
hooldusaken ja varukoopiate säilitamine. Testi taastamist ja tõrkesiiret tegeliku teenusetaseme puhul;
kõrge käideldavus ei taga rakenduse
korrektsust. Kirjutuskaitstud rakendustehingud vajavad endiselt ohutuid korduskatsete ja
tühistamise põhimõtteid.

## Määra juurutustorustik

Kasuta CI-d rakenduse paigaldamiseks,/testimiseks, SQL-i/seadistuse parsimiseks ning
tõmmise koostamiseks, skannimiseks ja muutumatu artefakti avaldamiseks. Hoia juurutamine kaitstud etapis,
kus on selgesõnaline keskkonnaheakskiit, piiratud õigustega identiteet ja tagasipööramise kriteeriumid.
Ära edasta kaitstud saladusi töid käivitavatele ülesannetele, mis töötlevad usaldamata koodi.

Pärast juurutamist jälgi tööriistade veamäära, p95-latentsust, andmebaasi ühendusekogumi ooteaega,
teenusepakkuja päringupiiranguid ja andmehoidla eraldatuse keelamisi. Kontrolli protokolli versiooni
uuesti tegelikus sissetuleva liikluse punktis; kohalik SDK test ei tõenda lüüsi käitumist.

## Harjutus

Koosta lavastuskeskkonna juurutuse vastuvõtudokument: lähtekoodi versioon, tõmmise
räsi, teenuse seaded, autentimise väljastaja,/sihtrühm,/ulatuse, andmebaasi rolli, koopiate
ja ühenduste piirangud, käivitatud negatiivsed testid, taastamise tõendid ning tagasipööramise eest vastutaja. Ära nimeta juurutust tootmisvalmiks enne, kui nõutud
kontrollid on
lõpetatud.

Kontrolli arusaamist: antud tõmmis kasutab stdio-t ega sisalda HTTP-kuulajat.
Ainuüksi avalik sissetulev liiklus ei saa muuta seda autenditud MCP-serveriks.

## Valikuline: käivita sama päring kahel päris koopial

[Käivita sama päring kahel päris koopial](two-replicas/README.md) (45–60 min)
käivitab ümarlülitava puhverserveri taga kaks eraldi serveriprotsessi, millel on üks
ühine andmehoidla. Taaskäivitad järjestuse keskel ühe koopia, kordad toimingu turvaliselt
toiminguvõtmega, jälgid üht W3C jälge mõlemas koopias ning teisendad mõõdetud
arvud kulude sisendandmeteks. Azure Container Appsi mall on valikuline ja
eelarvega piiratud; hinnatavad kontrollid käivitatakse kohapeal.

## Mida õppisid

Pakendamine, võrguteenuse pakkumine, autentimine ja pilve haldamine on eri
ülesanded. [Eelmine: VS Code’i integratsioon](../09-VS-Code/README.md) |
[Järgmine: seire](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->