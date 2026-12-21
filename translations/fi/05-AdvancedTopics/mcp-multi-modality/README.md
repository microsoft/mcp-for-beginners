# Palauta multimodaalista MCP-sisältöä

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17** ja `mcp` **2.3.0**, lukittuna tiedostossa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, lukuun ottamatta asennusta, latauksia
ja pilvipalveluiden käyttöönottoa. Suorita [Moduuli 09](../../09-CaseStudy/README.md),
ja valmistele sitten [paikallinen testiympäristö](../README.md#run-and-validate).
Multimodaalinen sisältö yhdistää esimerkiksi tekstiä, kuvia ja ääntä.
MIME-tyyppi tunnistaa sisältömuodon, kuten `image/png`.
Palvelinpuolen pyyntöjen väärentäminen (SSRF) saa palvelimen hakemaan odottamattomasta
verkko-osoitteesta.
Pulssikoodimodulaatio (PCM) esittää äänen digitaalisina näytteinä.

## Oppimistavoitteet

- Erota kuvan ja/äänen siirtäminen mallin analyysistä tai generoinnista.
- Palauta yhdestä työkalusta useita tyypitettyjä sisältölohkoja.
- Säilytä MIME-tyypit ja validoi hyötykuorman koko sekä alkuperä.
- Suunnittele saavutettava tekstivastine muulle kuin tekstimuotoiselle tulosteelle.

## Suorita esimerkki

Tämä `media_preview` työkalu tiedostossa [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
palauttaa todellisen `CallToolResult` joka sisältää tekstiä, base64-koodatun PNG-kuvan ja
lyhyen PCM WAV -tiedoston. SDK sarjallistaa `mimeType` ja tarvittavan
`resultType: "complete"` kentän.

Media on nimenomaisesti **synteettistä**: yhden pikselin kuva ja 0,1 sekuntia
hiljaisuutta. Tämä ei ole väite kuvan ymmärtämisestä, puheentunnistuksesta tai reaaliaikaisesta
palveluntarjoajan generoinnista. Mukana oleva teksti kuvaa tarkasti palautetun sisällön.

Suorita `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_advanced.py -q
```

Virallinen SDK-asiakas kutsuu työkalua; testi purkaa palautetun kuvan
ja WAV-tiedoston, tarkistaa PNG-allekirjoituksen ja lukee äänikehysten määrän. Jos haluat tutkia
palvelinta vuorovaikutteisesti, määritä MCP-isäntä käynnistämään
`samples\advanced_server.py` se samassa Python-ympäristössä.
Odota pytestin/onnistumis-/epäonnistumisyhteenvetoa; testin läpäisy vahvistaa tämän testiaineiston
hyötykuormat, ei sitä, että malli ymmärtää ne. Jos `mcp` ei voida tuoda,
aktivoi ympäristö moduulin [asennusohjeiden mukaisesti](../README.md#run-and-validate).

## Analyysin ja generoinnin rajat

MCP-sisältölohkot siirtävät tyypitettyä dataa. Palveluntarjoajan on silti suoritettava kuvan
analyysi, transkriptio tai synteesi. Käytä määritettyä käyttöönottoa, joka
tukee kyseistä modaliteettia ja sen dokumentoitua ohjelmointirajapintaa. Älä oleta, että mikään chat- tai
Responses-malli tukee äänen tai kuvien generointia.

Oppitunti [suorasta palveluntarjoajasta](../mcp-sampling/README.md) osoittaa tunnistetietojen
eristämisen ja palveluntarjoajan injektoinnin testatulla tekstintuotantotyökalulla. Noudata
näitä rajoja lisätessäsi mediapalveluntarjoajan: testaa täsmällinen pyyntömuoto,
mallin/käyttöönottoratkaisun kyvykkyys, vastauksen muunnos ja virhetilanne. Paikallinen
esimerkki ei testaa todellista kuvan tai äänen analysointia eikä generointia; nämä
edellyttävät määritettyä palveluntarjoajaa.

## Tietoturva ja käytettävyys

Lisää tuetut MIME-tyypit sallittujen listalle ja pura/sekä validoi hyötykuormat ennen käsittelyä.
Aseta rajat koodatulle koolle, puretuille mitoille, äänen kestolle ja palveluntarjoajan
kustannuksille. Älä lataa mielivaltaisia polkuja tai seuraa mallin tarjoamia media-URL-osoitteita ilman
käyttöoikeuksien tarkistusta ja SSRF-suojauksia. Tarkista tai eristä epäluotettavat koodekit tarpeen mukaan
käyttöympäristössäsi.

Käsittele upotettua tekstiä ja litteroitua puhetta epäluotettavana syötteenä. Ne voivat sisältää
ohjeita, mutta nämä ohjeet eivät syrjäytä sovelluksen käytäntöjä.
Pidä arkaluonteinen media poissa lokeista ja hanki suostumus ennen sen lähettämistä ulkoiselle palveluntarjoajalle. Palauta mielekäs tekstivastine ja säilytä lähteen
Palauta mielekäs tekstivastine ja säilytä lähteen
attribuutio ja aikaleimat soveltuvin osin.

## Harjoitus

Korvaa synteettinen kuva sallitulla paikallisella testiaineistolla. Lisää kokoraja
ja testit virheelliselle hyötykuormalle ja MIME-tyypille. Suunnittele sitten
palveluntarjoajaan perustuva litterointityökalu, jossa on selkeät tietojen säilytys- ja hyväksyntävaatimukset; älä merkitse sitä varmennetuksi, ennen kuin testaat toimivaa
APIa.

## Tarkista ja kertaa

Tarkoittaako PNG-sisältölohkon vastaanottaminen, että malli tulkitsi kuvan? Ei.
MCP siirtää tyypitetyn sisällön; erillinen malli tai palveluntarjoaja suorittaa
analyysin. Testiaineisto sisältää yhden synteettisen pikselin, hiljaisuutta ja niitä kuvailevan
tekstivastineen.

## Mitä seuraavaksi

**Edellinen:** [integrointi](../mcp-integration/README.md) ·
**Seuraava:** [eksplisiittinen konteksti](../mcp-root-contexts/README.md).
Kertaa valtuutusta tutustumalla uudelleen [Vaiheen 3 OAuth-oppituntiin](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->