# Planirajte implementaciju MCP-a zaštićenu OAuthom uz Azure

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps ugošćuje spremnik; Azure API Management (APIM) je
pristupnik ispred svoje MCP krajnje točke.

**Faza 5 · Napredno · Procijenjeno 60–120 minuta**, ne računajući postavljanje, preuzimanja,
i konfiguriranje oblaka. Najprije dovršite [sigurnosni modul 02](../../02-Security/README.md),
tu [lekciju o lokalnom OAuthu](README.md), i [modul 09](../../09-CaseStudy/README.md).
APIM je pristupnik koji može autentificirati i usmjeravati zahtjeve prije nego što stignu do
vašeg pozadinskog sustava; ne zamjenjuje provjere autorizacije pozadinskog sustava.
Dijeljenje resursa s različitih izvora (CORS) određuje kojim je izvorima preglednika dopušteno čitati
odgovore; nije zamjena za autorizaciju.
OpenID Connect (OIDC) je identitetski sloj izgrađen na OAuthu.

> [!IMPORTANT]
> Ovaj je dodatak kontrolni popis za dizajn implementacije, a ne isprobani Azure
> recept za implementaciju. Nepromijenjeni lokalni demo nije
> spreman za javni ulazni promet. Nisu testirani Container App, APIM policy ni vanjski pružatelj identiteta
> ni vjerodajnice za oblak u lokalnim testovima.

## Što ćete naučiti

- Identificirajte javni MCP resurs i izdavatelja poslužitelja autorizacije.
- Opišite provjere potrebne na pristupniku i pozadinskom sustavu.
- Planirajte prihvatne testove prije nego što implementaciju proglasite spremnom za produkciju.

## Ciljne verzije i testirani izvor

| Komponenta | Cilj |
|---|---|
| MCP specifikacija | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Pogledajte [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Započnite s [lokalnim postavljanjem i uputama za Inspector](README.md). Stvarna
implementacija, a ne drugi primjer konfiguracije, mjerodavna je:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registrira
  alat za pozdravljanje te/popise dopuštenih vrijednosti zaglavlja Origin za loopback Host.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  razdvaja filtre poslužitelja za autorizaciju i poslužitelja resursa, objavljuje
  metapodatke o zaštićenom resursu te provjerava izdavatelja, publiku resursa i opseg.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definira
  lokalnog izdavatelja, resurs i port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  ispituje lokalno izdavanje tokena, metapodatke, autentificirane MCP pozive i
  slučajeve odbijanja na transportnom sloju.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  provjerava konfiguraciju klijenta i odbija netočne izdavatelje i publike JWT tokena.

Ti testovi ne dokazuju da pristupnik zadržava isto ponašanje.
Ova vježba ne pruža APIM pravilo spremno za implementaciju.

## Odaberite javni resurs i izdavatelja

Taj **izdavatelj** identificira autorizacijski poslužitelj koji potpisuje tokene.
Ta **publika resursa** identificira API kojem token može pristupiti. ID klijenta
identificira aplikaciju koja šalje zahtjev; to nije publika resursa MCP-a.

Na primjer, sljedeće su rezervirana mjesta za dizajn, a ne implementirane krajnje točke:

| Postavka | Primjer | Obavezno podudaranje |
|---|---|---|
| Javni MCP resurs | `https://mcp.example.com/mcp` | Klijentov `resource` parametar, publika JWT-a, provjera publike u APIM-u i provjera publike u pozadinskom sustavu |
| Izdavatelj autorizacijskog poslužitelja | `https://login.example.com/tenant` | Metapodaci pružatelja, izdavatelj JWT-a, povjerenje u APIM i povjerenje u pozadinski sustav |
| Potrebna dozvola | `mcp.access` | Dozvole tokena te pravila autorizacije pristupnika/pozadinskog sustava |
| Metapodaci zaštićenog resursa | Javni HTTPS URL koji oglašava MCP izazov | Metapodatak `resource` je javni MCP resurs; `authorization_servers` označava pouzdanog izdavatelja |

Koristite javni URI MCP resursa kao publiku čak i kada APIM dosegne
drugi privatni naziv hosta pozadinske usluge. Održavajte te vrijednosti dosljednima umjesto da
oslabite provjeru kako biste prihvatili ID klijenta ili token nepovezanog API-ja.

Primjer upotrebljava lokalnu dodjelu vjerodajnica klijenta, registar klijenata u memoriji
i ključeve za potpisivanje generirane pri pokretanju. Promjena `DEMO_OAUTH_ISSUER` ili
`DEMO_OAUTH_RESOURCE` mijenja demonstracijske adrese; ne integrira vanjskog
davatelja identiteta, ne pohranjuje ključeve niti konfigurira povjerenje za produkciju.

Za produkciju implementirajte i validirajte namjensku integraciju s autorizacijskim poslužiteljem
s trajnom rotacijom ključeva i upravljanjem vjerodajnicama prije
uvođenja. Interaktivni klijenti zahtijevaju autorizacijski tok OAuth 2.1 s
PKCE-om, validaciju izdavatelja u odgovoru na autorizaciju i aktualne zahtjeve za registraciju klijenata,
uz prednost CIMD-a pred zastarjelim DCR-om. Lokalni primjer komunikacije između strojeva
ne implementira te interaktivne tokove. Slijedite
[aktualne zahtjeve za autorizaciju MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pripremite granicu aplikacije Container App

Upotrijebite samostalnu kontejnersku aplikaciju za ovaj prilagođeni Java poslužitelj. Ugošćivanje kontejnera
ne dodaje niti automatski nadograđuje MCP autorizaciju.

1. Izgradite i provjerite projekt lokalno pomoću [README](README.md), a zatim
   izgradite [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) u okruženju s Dockerom. Izvršavanje kontejnera
   nije obuhvaćeno lokalnim Maven testovima.
2. Planirajte ciljni ingress port **8081**, 8081, u skladu s ovim primjerom. Njegov zadani
   `SERVER_ADDRESS=127.0.0.1` nije dostupan putem prosljeđivanja portova kontejnera.
   Povezivanje unutar kontejnera s `SERVER_ADDRESS=0.0.0.0` potrebno je za
   ingress, ali ne čini aplikaciju spremnom za javnu upotrebu.
3. Zadržite SDK validator zaglavlja. Zamijenite njegove popise dopuštenih vrijednosti, ograničene na lokalno okruženje, s
   provjerenim i izričitim vrijednostima zaglavlja Host pozadinskog/pristupnika te odobrenim vrijednostima Origins preglednika
   za odabranu topologiju. Nemojte uklanjati provjeru ni upotrebljavati neograničene
   zamjenske znakove kako biste omogućili usmjeravanje. Vjerujte proslijeđenim zaglavljima samo od
   pristupnika kojim upravljate.
4. Dajte prednost privatnoj pozadinskoj usluzi dostupnoj putem APIM-a ili ograničite ulazni promet do pozadinske usluge na
   namijenjenu mrežu pristupnika. Nemojte učiniti Container App javno
   dostupnom samo da biste pojednostavnili konfiguraciju pristupnika.
5. Zahtijevajte HTTPS na javnoj granici i provjeravajte TLS certifikate pozadinske usluge.
   Pohranite vjerodajnice u upravljane tajne ili Key Vault, a ne u slojeve slike,
   naredbe ili izvorne datoteke.
6. Riješite trajnost ključeva i integraciju davatelja usluge prije dodavanja replika.
   Ključevi za potpisivanje po procesu u neizmijenjenom demonstracijskom primjeru nisu zajednička usluga identiteta
   i mijenjaju se pri ponovnom pokretanju.

Podržane mogućnosti hostinga i ulaznog prometa potražite u odjeljcima
[MCP na usluzi Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
i [ulazni promet usluge Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurirajte granicu APIM-a

Koristite APIM za zaštitu i usmjeravanje postojeće MCP HTTP krajnje točke. Nemojte pretpostavljati
da omogućavanje upravljane značajke MCP-a nadograđuje protokol pozadinskog sustava.

**Provjerite na obje granice.** Konfigurirajte odgovarajuću validacijsku
politiku za provjeru pouzdanog potpisa, izdavatelja, isteka, javne MCP publike
i potrebne dozvole prije usmjeravanja zahtjeva za alat. Uskladite format tvrdnje koju pružatelj
stvarno koristi za opseg ili dozvolu aplikacije. Zadržite provjeru JWT-a i dozvola u pozadinskom sustavu
uključenom čak i kada APIM provjerava isti zahtjev.

APIM-ovo `validate-jwt` pravilo može koristiti dokument za otkrivanje OpenID Connecta davatelja
za pronalaženje ključeva za potpisivanje. Upotrijebite metapodatke koje podržava stvarni davatelj
i konfiguraciju rotacije ključeva. Ovaj demo ne omogućuje otkrivanje OIDC-a:
nemojte pretpostaviti `/.well-known/openid-configuration` da postoji i nemojte brkati
otkrivanje autorizacijskog poslužitelja s metapodacima zaštićenog resursa MCP-a.

**Održavajte otkrivanje dostupnim.** Usmjerite metapodatke zaštićenih resursa bez
zahtijevanja pristupnog tokena koji klijenti pokušavaju dobiti. Sačuvajte 401
`WWW-Authenticate` izazov i njegov `resource_metadata` URL.
i metapodaci moraju sadržavati dostupne javne HTTPS URL-ove, a ne adrese loopbacka ili
privatne adrese spremnika. Ako APIM odbije zahtjev prije nego što stigne do
pozadinskog sustava, vlastiti odgovor 401 u APIM-u mora sadržavati odgovarajući izazov s metapodacima.
Držite otkrivanje poslužitelja za autorizaciju i krajnje točke tokena izvan zahtjeva za pristupnim tokenom na ruti MCP alata
; krajnja točka tokena i dalje zahtijeva klijentsku autentifikaciju svojeg
pružatelja.

Objedinjeni lokalni demo gradi svoj izazov za metapodatke na temelju lokalnog izdavatelja
jer obje uloge dijele isto izvorište. Odvajanje poslužitelja za autorizaciju
od MCP resursa zahtijeva prilagodbu te logike i testiranje putem
pristupnika; sama promjena svojstava adrese nije dovoljna.

**Očuvajte protokol.** Prosljeđujte POST `/mcp`, i JSON tijelo, uključujući
za svaki zahtjev `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, i
obvezna zaglavlja za pregovaranje o sadržaju. Očuvajte pogreške JSON-RPC-a i strujanje
POST odgovora bez zamjene HTML-om za prijavu, međuspremanja napretka do
dovršetka ili nametanja neprikladnog vremenskog ograničenja. Nemojte dodavati početno rukovanje,
zaglavlje sesije ni GET prijenos s mogućnošću nastavka. Nemojte dijeliti predmemorirane autentificirane rezultate
MCP-a između pozivatelja.

**Nemojte prosljeđivati nepovezane tokene.** Isti bearer token vezan uz MCP resurs
može proći kroz APIM do vlastitog MCP pozadinskog sustava, gdje se ponovno provjerava.
To je prosljeđivanje na pristupniku za jedan logički resurs, a ne dopuštenje za prihvaćanje
tokena izdanog za drugi API ili njegovo prosljeđivanje daljnjoj usluzi. Nabavite
zasebne vjerodajnice s odgovarajućim ovlaštenjima i ispravno usmjerene za pozive daljnjim uslugama.
Nikad nemojte onemogućiti provjeru u pozadinskom sustavu ni zamijeniti provjere publike kako biste token učinili
prihvatljivim.

Pogledajte [osiguravanje pristupa MCP-u u APIM-u](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
i [referencu pravilnika validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Kontrolni popis za prihvaćanje implementacije

Izvršite ove provjere prema javnom pristupniku i zabilježite stvarne naredbe
i njihove izlaze prije nego što implementaciju opišete kao funkcionalnu:

- Nedostajući token vraća 401 s dostupnim metapodacima zaštićenog resursa
  u izazovu; metapodaci identificiraju javni resurs i pouzdanog izdavatelja.
- Pogrešan izdavatelj, publika, dopuštenja, istekli tokeni i nevaljani potpisi
  odbijaju se i u APIM-u i u pozadinskom sustavu. Ne postoji alternativna ruta koja zaobilazi provjere.
- Ovlašteni klijent koji koristi trenutačni protokol otkriva poslužitelj, dohvaća popis i poziva
  `hello`, te putem APIM-a prima očekivani pozdrav.
- Sirovi odgovori zadržavaju `resultType`; nepodržane se verzije odbacuju;
  Origin/zaštite za Host i ponašanje ograničeno na POST i dalje su učinkoviti.
- Streaming, gdje se koristi, čuva napredak i dovršetak. Predmemoriranje pristupnika,
  CORS, pravila za pogreške i vremenska ograničenja ne mijenjaju MCP ugovor.
- Ponovno pokretanje, rotacija ključa za potpisivanje i testovi replika čuvaju predviđeno
  ponašanje autorizacije, a da se tokeni ne izlažu u zapisnicima.

Lokalni rezultati Java i Inspector vrijede samo za lokalni uzorak; oni ne
utvrđuju ponašanje implementacije u Azureu. Provjerite Azure resurse, usmjeravanje, pravila,
pouzdanost pružatelja i troškove implementacije u vlastitoj konfiguriranoj implementaciji.

## Provjera i sljedeći korak

Ako pristupnik provjerava token, smije li pozadinski sustav preskočiti vlastite provjere ciljne publike i
dopuštenja? Ne. Primijenite i provjerite autorizaciju na obje granice.
Ovaj je dodatak vježba osmišljavanja, a ne uputa za implementaciju. Vratite se na
[indeks naprednih tema](../README.md) kako biste odabrali drugu temu 5. faze.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->