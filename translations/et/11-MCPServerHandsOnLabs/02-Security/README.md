# Turvalisus ja mitme rentniku tugi

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasutage CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Lugege kehtivaid [autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [turvalisuse parimaid tavasid](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
koos [käivitatava rakendusega](../solution/README.md).
Arvestage 45–90 minutiga, seadistamise ja allalaadimiste aeg välja arvatud. Lugege esmalt
[arhitektuurilabor](../01-Architecture/README.md) ; reaalajas isolatsiooni
kontrollimiseks on vaja ka spetsiaalset andmebaasi laborist [lab 04](../04-Database/README.md).

## Õpieesmärgid

- Rakendage ja kontrollige RLS-i mitme rentniku andmete isoleerimiseks.
- Kavandage autentimine ja autoriseerimine Microsoft Entra ID abil.
- Seadistage sobiva andmekaitsega auditilogimine.
- Rakendage kaitset mitmel tasandil nii rakenduses kui ka andmebaasis.
- Kontrollige turvameetmeid süstemaatiliste testidega.
- Jälgige turvasündmusi ja määratlege reageerimisprotseduur.

## Määratlege usalduspiir

Tarnitav rakendus on **ainult stdio-põhine**. Selle usaldatud kohalik operaator annab
`DATABASE_URL` ja `ALLOWED_STORES`. Tööriista argumendid, esilekutsumise vastused,
kliendi metaandmed ja hangitud tootetekst on usaldamatud. Miski neist ei saa lisada poodi
põhikasutaja lubatud loendisse. Kasutage iga kohaliku turvapiiri jaoks eraldi protsessi ja piiratud andmebaasi
mandaati.

`Principal.authorize` käivitatakse iga tööriistatoimingu korral enne andmebaasi/pakkuja
juurdepääsu. MRTR hangib puuduva poevaliku; see ei anna kunagi juurdepääsu.
Helistaja võib saata suvalise esilekutsumise vastuse, seega käivitatakse autoriseerimine
pärast valikut uuesti. Ükski varasem tööriistakutse, avastamisvastus ega ühendus
ega läbipaistmatu jätkuolek pole identiteeditõend.

## Rakendage andmebaasikontrolle kihtidena

Vaadake üle [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ja
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Kasutage käitusaja sisselogimist, mis pole omanik ega superkasutaja ning pärib `mcp_reader`,
   millel puudub `BYPASSRLS`ning millel puuduvad kirjutamis- ja skeemi loomise õigused.
1. Lülitage RLS sisse ja jõustage see igas rentnikule kuuluvas tabelis, sealhulgas manustes
   ja ridadel. Liitvõõrvõtmed sisaldavad rentniku võtit.
1. Kasutage SELECT-poliitikaid, mille puhul puuduva/poe säte nurjub turvaliselt.
1. Avage enne konteksti seadistamist kirjutuskaitstud tehing, kasutades
   `set_config('app.store_id', $1, true)`.
1. Siduge kõik päringu väärtused. Avaldage nimega toiminguid, mitte helistaja SQL-i ega suvalisi
   tabeli- või/veeruidentifikaatoreid.
1. Piirake kuupäevavahemikku, tulemuste arvu, ühenduste kogumi suurust ja täitmisaega.

Kohandatud PostgreSQL-i säte **ei ole autentimismehhanism**. Igaüks, kellel on
andmebaasi sisselogimisõigus, võib seda määrata. Rakendus peab hoidma oma
andmebaasimandaadi salajas, lükkama tagasi autoriseerimata poed ega pakkuma suvalist
SQL-i marsruuti. Tugevamaks kaitseks rikutud rakenduse vastu kasutage
eraldi rentniku mandaate,/andmebaase või andmebaasis jõustatud identiteedivastendust.

`FORCE ROW LEVEL SECURITY` ei piira superkasutajaid ega `BYPASSRLS` rolle.
Varustamine ja andmete sissevõtt kasutavad eraldi operaatoriõigusi. Ärge pange neid
mandaate MCP hosti konfiguratsiooni. Näidis loeb ainult sünteetilisi kliendinimesid;
PII lisamine eeldab andmete klassifitseerimise ja säilitamise ülevaatust.

## Kavandage kaugühenduse HTTP-autoriseerimispiir

Kohalikust põhikasutajast ei piisa Azure Container Appsi ega jagatud HTTP
serveri jaoks. OAuth delegeerib juurdepääsu tokenite abil; **väljastaja** loob tokeni ja
selle **sihtrühm** määrab soovitud adressaadi. Proof Key for Code
Exchange (PKCE) seob autoriseerimiskoodi selle taotlenud kliendiga.
Saitidevaheline päringuvõltsimine (CSRF) meelitab brauserit tegema soovimatut päringut;
serveripoolne päringuvõltsimine (SSRF) meelitab serverit soovimatut sihtkohta
pärima. DNS-i taasühendamine muudab nimelahenduse tulemusi, et suunata
päring soovimatu aadressi juurde. Transpordikihi turbeprotokoll (TLS) kaitseb
võrguliiklust. Rakendage need kontrollid enne lõpp-punkti avalikustamist:

| Valdkond | Nõutav lahendus |
| --- | --- |
| Kaitstud ressursi tuvastamine | Avaldage RFC 9728 metaandmed ja kasulik `WWW-Authenticate` väljakutse; kliendid tuvastavad usaldatud autoriseerimisserveri metaandmed RFC 8414 või OpenID Connecti tuvastuse kaudu. |
| Autoriseerimiskoodi voog | Kasutage OAuth 2.1, S256-ga PKCE-d, täpset ümbersuunamise URI vastet, CSRF-kaitset ja ühekordset lühiajalist olekut. |
| Ressursiindikaatorid | Lisage RFC 8707 `resource` nii autoriseerimis- kui ka tokenitaotlustesse, määrates kanoonilise MCP-serveri URI. |
| Tokeni kontrollimine | Kontrollige iga päringu puhul allkirja/algoritmi, usaldatud väljastajat, MCP-serveri sihtrühma, aegumist/mitte-varasemat aega ja toimingupõhiseid skoobialasid; vastendage kontrollitud identiteet serveripoolselt poodidega. |
| Väljastaja vastuse kontrollimine | Salvestage PKCE päringuga valideeritud eeldatav väljastaja. Võrrelge iga olemasolevat `iss` täpselt, ka veavastuste korral, enne koodi tokeni lõpp-punkti saatmist. Puuduva korral lükake `iss` see tagasi, `authorization_response_iss_parameter_supported=true`kui metaandmed seda sisaldavad; kui seda pole metaandmetes märgitud ja see puudub, lubab spetsifikatsioon jätkata. Ärge normaliseerige väljastaja stringi. |
| Kliendi registreerimine | Eelistage Client ID Metadata Documentsi (CIMD) või eelregistreerimist, kui see on toetatud. Dünaamiline kliendi registreerimine on aegunud ega ole uue näidise vaikevalik. Käsitlege hangitud metaandmeid usaldamatutena ning kaitske end SSRF-i ja DNS-i taasühendamise eest. |
| Allavoolu mandaadid | Ärge edastage kliendi MCP juurdepääsutokenit PostgreSQL-i ega Foundryle. Hankige eraldi, sobiva skoobiga allavoolu token või/mandaat. |
| Võrgupiir | Kasutage TLS-i, kontrollige Host- ja Origin-päiseid selgesõnaliste lubatud loendite alusel, lükake sobimatu Origin tagasi, kaitske DNS-i lahendamist ja hoidke kohalikud kuulajad loopback-aadressil. Puuduv Origin ei tõenda autentimist. |
| Nõusolek ja ulatus | Taotlege vähimaid õigusi ning suurendage neid ainult käimasoleva toimingu jaoks. Puhverserver vajab enne kolmanda osapoole autoriseerimist iga kliendi kasutajanõusolekut. |

Kasutage SDK praegust olekuta Streamable HTTP tuge ja praeguse protokolli
kliente. Toored HTTP-päringud peavad sisaldama vastavaid marsruutimispäiseid (`Mcp-Method`,
ja `Mcp-Name` nimetatud toimingute jaoks), versiooni metaandmeid ning Authorization-päist
igas päringus. Ärge lisage uuesti käepigistust, seansi ID-d, pärand-SSE lõpp-punkti
ega püsivat `logging/setLevel` sätet.

See õppetund kirjeldab kaugühenduse piiri; rakendus ei sisalda tokeni
kontrollijat ega pilve lõpp-punkti. Testige autoriseerimisserveri, lüüsi ja Entra
koostalitlust tegelikus juurutuses, sealhulgas negatiivsete testidega.

## Auditeerige ja valideerige

Säilitage operaatori auditikirjed autoriseerimisest keeldumiste, tööriista tulemuse, kestuse
ja mittetundliku korrelatsiooniidentifikaatori kohta. Piirake juurdepääsu ja säilitusaega.
Ärge logige kandjatokeneid, ühendusstringe, täielikke argumente, tootemanuseid
ega kliendiandmeid. Logisõnum on uurimise tõendusmaterjal,
mitte tõend selle kohta, et PostgreSQL keeldus juurdepääsust.

Käivitage [võrguühenduseta testid](../solution/README.md#run-without-external-services)
keelatud poodide ja MRTR-i tühistamise kontrollimiseks. Käivitage
[reaalajas andmebaasitest](../solution/README.md#verify-real-postgresql-isolation)
tegeliku RLS-i, ühenduste taaskasutuse, tagasivõtmise ja kirjutuskaitstud õiguste kontrollimiseks. Mockid testivad ainult
rakenduse lepingut; SQL-i parsimise testid ainult süntaksit.

## Koostage

ohutabel, milles on usaldamatu tööriistakutsuja, rikutud host, pahatahtlik
tootekirjeldus, lekkinud andmebaasimandaat ja ekslik operaatorroll.
Määrake igaühe puhul ennetus, tuvastamine, jääkrisk ja vastutaja.

Kaugautoriseerimise puhul lisage negatiivsete testide plaanid vale sihtrühma, aegunud
tokeni, vale väljastaja, olemasoleva, kuid sobimatu `iss`väärtuse, puuduva reklaamitud `iss`,
väärtuse, usaldamatu Origini, tühistatud poejurdepääsu ja rentnikevahelise käepideme taaskasutuse kohta. Kirjeldage
eeldatavat HTTP/protokolli viga ja kinnitage, et allavoolu päringut ei tehtud.

Kontrollige ohutabelit: lekkinud käitusaja andmebaasimandaat on jääkrisk,
sest andmebaasisäte üksi ei autendi poodi. Keelatud
tööriistakutse ei tohiks jõuda hoidlasse ega pakkujani.

Intsidenti lahendades piirake juurdepääsu, säilitage puhastatud tõendid, tühistage mõjutatud
mandaadid/ja käepidemed kinnitatud protsessi kaudu, kontrollige rentnike piire
ning järgige hoidla [turvapoliitikat](../../SECURITY.md). Ärge avaldage
avastamata haavatavuse üksikasju avalikult.

## Mida õppisite

Autentimine tuvastab helistaja; autoriseerimine piirab toiminguid;
RLS pakub täiendavat andmebaasikontrolli.
[Eelmine: arhitektuur](../01-Architecture/README.md) |
[Järgmine: keskkonna seadistamine](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->