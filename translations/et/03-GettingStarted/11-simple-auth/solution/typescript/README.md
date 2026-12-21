# Kohalik JWT autoriseerimine

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita kohalik server, mis kontrollib allkirjastatud õppetokenit ja selle ulatust.

## Mida õpid

Loo token, kutsu kaitstud tööriista ja uuri tagasilükatud ulatust.

## Eeldused

Kasuta Node.js 26.14.0 LTS-i. See kohalik HS256-harjutus õpetab tokenite valideerimist ja
ulatuse kontrollimist, mitte tootmiskeskkonna OAuthi. Ära avalda seda avalikult ega kasuta selle
õppetokeneid uuesti.
Vaata kõigepealt üle [autentimise õppetund](../../README.md) .

## Seadistamine ja käivitamine

Installi selles kataloogis sõltuvused ja koosta projekt:

```sh
npm ci
npm run build
```

Loo PowerShellis allkirjastamise saladus ja seejärel lühiajaline token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generaator salvestab tokeni Gitist välja jäetud `.env.token` faili, ilma et
seda väljastaks või muudaks `.env`. `.env.token`.
Ära jaga tokenit ega lisa faili versioonihaldusse. Piira faili kasutusõigusi oma
operatsioonisüsteemi õigustega. Token aegub ühe tunni pärast.
POSIX-süsteemides seab generaator enne kirjutamist omanikule ainuõigused,
ka olemasoleva faili asendamisel. Windowsis seadista faili ACL ise;
POSIX-i õigusebitid ei paku Windowsi ACL-kaitset.
Käivita selles kataloogis teises terminalis `npm run client`. Klient loeb
seda tokenit ja fikseerib `2026-07-28`;
server kontrollib iga päringu korral HS256 allkirja, aegumist, väljastajat, sihtrühma, kasutajat ja `User.Read` ulatust
igas päringus. Määra serveri taaskäivitamisel sama `JWT_SECRET` .

Server seob end aadressiga `127.0.0.1:8000/mcp`ja lükkab tagasi ebausaldusväärse Host-/Origin-väärtused;
samuti ei halda see seansitransporte. `process-files` saab oma failide
loendi selgesõnaliselt, selle asemel et salvestada peidetud seansipõhist olekut. Klient
teatab `Files processed: 3`: näites loendatakse antud nimesid; neid faile ei
loeta. Muuda failis `src/server.ts`väärtuseks `User.Read`
väärtuseks `User.Write`, koosta projekt uuesti ja taaskäivita server, et näha `403`. Taasta algne
ulatus ja koosta projekt pärast lõpetamist uuesti.

## Mõisted

JSON-veebitoken (JWT) sisaldab väiteid, näiteks väljastaja ja sihtrühma kohta.
HS256 allkirjastab tokeni jagatud saladuse abil; ulatus tähistab õigust.
See kohalik harjutus ei ole OAuthi autoriseerimisserver.

## Tõrkeotsing

Kui klient või tokeni kontrollimise skript annab teada `Run npm run generate first`,
käivita `npm run generate` sellest kataloogist, et luua `.env.token`, seejärel proovi uuesti.

Kui klient saab vastuseks `401`, loo uus token sama `JWT_SECRET`
abil, mida kasutab töötav server. Kui ühendus tagasi lükatakse, kontrolli, kas server
töötab.

## Käivita regressioonitestid

Käivita `npm test` selles kataloogis tokeni genereerimise ja tokenifaili
regressioonitestide jaoks. Ühine JavaScripti valideerimiskomplekt käivitab samuti need testid.
POSIX-i õiguste test jäetakse Windowsis vahele ega valideeri Windowsi ACL-e.

## Kontrolli arusaamist

Kas kehtiv allkiri üksi annab juurdepääsu? Ei. See server kontrollib ka
tokeni väiteid ja nõutavat ulatust.

## Kokkuvõte

Server kontrollib tokeni allkirja, väiteid ja nõutavat ulatust.

## Järgmiseks

Jätka teemaga [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->