# Tutustu allekirjoitettuihin JWT-väitteisiin

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Allekirjoita ja varmista paikallinen opetustunnus käynnistämättä MCP-palvelinta.

## Mitä opit

Tunnista yleiset JWT-väitteet ja selitä, mitä allekirjoitus varmentaa.

## Edellytykset

Käytä CPython-versiota **3.13.17** ja **PyJWT[crypto]==2.15.1**.
Muut tämän oppitunnin MCP-esimerkit käyttävät versiota **mcp==2.3.0**; mutta tässä esitietoharjoituksessa ei
tarjota MCP-päätepistettä.

## Määritä ja suorita

Suorita tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Aktivoi ympäristö macOS:ssä tai Linuxissa komennolla `source .venv/bin/activate`.
Ohjelma luo väliaikaisen RSA-avaimen, allekirjoittaa viiden minuutin RS256-JWT:n
ja varmentaa allekirjoituksen, myöntäjän, yleisön ja vanhenemisajan ennen väitteiden tulostamista.
Avainta ja tunnusta ei tallenneta levylle.

Tulosteena on Python-sanakirja, joka sisältää `iss` (myöntäjä), `aud` (tarkoitettu
yleisö), `sub` (aihe), `client_id`, `scope`, `iat` (myöntämisaika)ja
`exp` (vanhenemisaika). Ajat muuttuvat jokaisella suorituskerralla.

## Mitä opit

JSON-verkkotunnukset (JWT:t) sisältävät väitteitä: esimerkiksi sen, kuka tunnuksen on myöntänyt ja
kenelle se on tarkoitettu. RS256 on allekirjoitusalgoritmi, jossa yksityistä avainta käytetään allekirjoittamiseen
ja julkista avainta varmentamiseen. JWKS on julkaistu julkisten avainten joukko, jota
varmentaja voi käyttää allekirjoitusten tarkistamiseen.

JWT:n allekirjoittaminen osoittaa tietojen eheyden, ei OAuth-kirjautumista tai valtuutuspalvelinta.
Esimerkissä luotu avain on vain oppimista varten. Älä käytä tätä harjoitusta
suojatun palvelimen tunnusten luomiseen.
Sen sijaan [perus-MCP-palvelin](../../basic/python/README.md) luottaa
ulkoisen myöntäjän JWKS:ään ja edellyttää resurssiin sidottua käyttöoikeustunnusta.

Suorita [jaetut Python-testit](../../../../tests/python/README.md) tietovaraston
juuresta harjoituksen ja todellisen HTTP-varmentajan virhetapausten testaamiseksi.
Tässä harjoituksessa ei toteuteta vuorovaikutteista kirjautumista eikä PKCE:tä.

Viite: [PyJWT:n käyttö](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Vianmääritys

Jos Python ei pysty tuomaan `jwt` tai `cryptography`, aktivoi virtuaaliympäristö
ja suorita uudelleen `python -m pip install -r requirements.txt` tästä hakemistosta.

## Testaa ymmärrystäsi

Toteuttaako JWT:n allekirjoittaminen OAuth-kirjautumisen? Ei. Allekirjoittaminen osoittaa tietojen eheyden;
kirjautuminen ja valtuutus edellyttävät lisämekanismeja.

## Yhteenveto

JWT:n allekirjoitus suojaa väitteitä huomaamattomalta muuttamiselta; se ei
toteuta kirjautumista.

## Seuraavaksi

Jatka tutustumalla [perus-MCP-palvelimeen](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->