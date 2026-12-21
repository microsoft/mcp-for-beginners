# Paikallinen JWT-valtuutus

Tässä oppitunnissa käsitellään määritystä [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä paikallinen palvelin, joka tarkistaa allekirjoitetun opetustunnisteen ja sen käyttöoikeusalueen.

## Mitä opit

Luo tunniste, kutsu suojattua työkalua ja tutki hylättyä käyttöoikeusaluetta.

## Edellytykset

Käytä Node.js 26.14.0 LTS:ää. Tämä paikallinen HS256-harjoitus opettaa tunnisteiden tarkistamista ja
käyttöoikeusalueiden tarkistuksia, ei tuotantokäyttöön tarkoitettua OAuthia. Älä aseta sitä julkisesti saataville tai käytä sen
opetustunnisteita uudelleen.
Tutustu ensin [todennusta käsittelevään oppituntiin](../../README.md) .

## Määritä ja käynnistä

Asenna riippuvuudet ja käännä ohjelma tästä hakemistosta käsin:

```sh
npm ci
npm run build
```

Luo allekirjoitussalaisuus PowerShellissä ja sen jälkeen lyhytikäinen tunniste:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generaattori tallentaa tunnisteen ohitettuun `.env.token` tiedostoon tulostamatta sitä tai muuttamatta
tulostamatta sitä tai muuttamatta `.env`. Toisen tunnisteen luominen korvaa `.env.token`.
Älä jaa tunnistetta tai lisää tiedostoa versionhallintaan. Rajoita tiedoston käyttöoikeuksia
käyttöjärjestelmäsi asetuksilla. Tunniste vanhenee tunnin kuluttua.
POSIX-järjestelmissä generaattori asettaa ennen kirjoittamista käyttöoikeudet vain omistajalle,
myös silloin, kun olemassa oleva tiedosto korvataan. Määritä Windowsissa tiedoston ACL
itse; POSIX-käyttöoikeusbitit eivät suojaa Windowsin ACL-oikeuksia.
Suorita toisessa tämän hakemiston päätteessä `npm run client`. Asiakas lukee
tämän tunnisteen ja kiinnittää palvelimen `2026-07-28`;
tarkistaa jokaisessa pyynnössä HS256:n, vanhenemisajan, myöntäjän, kohdeyleisön, käyttäjän ja `User.Read` käyttöoikeusalueen
jokaisessa pyynnössä. Aseta sama `JWT_SECRET` käynnistäessäsi palvelimen uudelleen.

Palvelin kuuntelee osoitteessa `127.0.0.1:8000/mcp`ja hylkää epäluotetut Host- ja/Origin-arvot,
eikä ylläpidä istunnon siirtokanavia. `process-files` saa tiedostoluettelonsa
erikseen sen sijaan, että tallentaisi piilotettua istuntokohtaista tilaa. Asiakas
ilmoittaa `Files processed: 3`: esimerkki laskee annettujen nimien määrän; se ei
lue kyseisiä tiedostoja. Muuta tiedostossa `src/server.ts`vaadittu käyttöoikeusalue arvosta `User.Read`
arvoon `User.Write`, käännä ohjelma ja käynnistä se uudelleen, niin näet `403`. Palauta alkuperäinen
käyttöoikeusalue ja käännä ohjelma uudelleen, kun olet valmis.

## Käsitteet

JSON-verkkotunniste (JWT) sisältää väitteitä, kuten myöntäjän ja kohdeyleisön.
HS256 allekirjoittaa tunnisteen jaetulla salaisuudella; käyttöoikeusalue määrittää käyttöoikeuden.
Tämä paikallinen harjoitus ei ole OAuth-valtuutuspalvelin.

## Vianmääritys

Jos asiakas tai tunnisteen tarkistuskomentosarja ilmoittaa `Run npm run generate first`,
suorita `npm run generate` tästä hakemistosta luodaksesi `.env.token`, ja yritä sitten uudelleen.

Jos asiakas saa vastaukseksi `401`, luo uusi tunniste käyttäen samaa `JWT_SECRET`
kuin käynnissä oleva palvelin. Jos yhteys hylätään, tarkista, että palvelin on käynnissä.
hylätään.

## Suorita regressiotestit

Suorita `npm test` tästä hakemistosta tunnisteen luontiin ja tunnistetiedostoon liittyvien
regressioiden testaamiseksi. Myös yhteinen JavaScript-validointitestauspaketti suorittaa nämä testit.
POSIX-käyttöoikeustesti ohitetaan Windowsissa, eikä se tarkista Windowsin ACL-oikeuksia.

## Testaa ymmärrystäsi

Riittääkö kelvollinen allekirjoitus yksinään käyttöoikeuden saamiseen? Ei. Tämä palvelin tarkistaa myös
tunnisteen väitteet ja vaaditun käyttöoikeusalueen.

## Yhteenveto

Palvelin tarkistaa tunnisteen allekirjoituksen, väitteet ja vaaditun käyttöoikeusalueen.

## Seuraavaksi

Jatka aiheeseen [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->