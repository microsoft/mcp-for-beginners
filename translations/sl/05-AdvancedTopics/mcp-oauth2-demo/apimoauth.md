# Načrtujte uvedbo MCP-ja, zaščiteno z OAuthom, z Azure

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps gosti vsebnik; Azure API Management (APIM) je
prehod pred njegovo končno točko MCP.

**5. stopnja · Napredno · Predvideno 60–120 minut**, brez upoštevanja namestitve, prenosov,
in zagotavljanja virov v oblaku. Najprej dokončajte [varnostni modul 02](../../02-Security/README.md),
tudi [lekcijo o lokalnem OAuth](README.md), ter [modul 09](../../09-CaseStudy/README.md).
APIM je prehod, ki lahko preverja pristnost zahtev in jih usmerja, preden dosežejo
vaše zaledje; ne nadomešča preverjanj avtorizacije v zaledju.
Skupna raba virov med izvori (CORS) določa, kateri izvori brskalnika lahko berejo
odzive; ni nadomestilo za avtorizacijo.
OpenID Connect (OIDC) je identitetna plast, zgrajena na OAuth.

> [!IMPORTANT]
> Ta dodatek je kontrolni seznam za načrtovanje uvedbe, ne pa preizkušen Azure
> recept za uvedbo. Nespremenjeni lokalni demo ni
> pripravljen za javni dostop. Container App, pravilnik APIM, zunanji ponudnik identitete
> ali poverilnice za oblak niso bili preizkušeni v lokalnih testih.

## Kaj se boste naučili

- Identificirajte javni vir MCP in izdajatelja strežnika za avtorizacijo.
- Opišite preverjanja, ki so potrebna na prehodu in v zalednem sistemu.
- Načrtujte sprejemne teste, preden uvedbo označite kot pripravljeno za produkcijo.

## Ciljne različice in preizkušena izvorna koda

| Komponenta | Cilj |
|---|---|
| Specifikacija MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Glejte [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Začnite z [lokalno nastavitvijo in navodili za Inspector](README.md). Dejanska
implementacija, ne pa drugi primer konfiguracije, je referenca:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registrira
  orodje za pozdravljanje in Host povratne zanke/sezname dovoljenih vrednosti Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  loči filtre strežnika za avtorizacijo in strežnika virov, objavi
  metapodatke zaščitenega vira ter preverja izdajatelja, ciljno publiko vira in obseg.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) določa
  lokalnega izdajatelja, vir in vrata.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  preizkuša lokalno izdajanje žetonov, metapodatke, overjene klice MCP in
  primere zavrnitve prenosa.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  preverja konfiguracijo odjemalca ter zavrača napačne izdajatelje in ciljne publike JWT.

Ti testi ne dokazujejo, da prehod ohranja enako vedenje.
Ta vaja ne zagotavlja pravilnika APIM, ki bi ga bilo mogoče uvesti.

## Izberite javni vir in izdajatelja

Ta **izdajatelj** označuje avtorizacijski strežnik, ki podpisuje žetone.
Ciljna **publika vira** označuje API, do katerega lahko dostopa žeton. ID odjemalca
označuje klicno aplikacijo; to ni ciljna publika vira MCP.

Na primer, naslednje so nadomestni elementi zasnove in ne uvedene končne točke:

| Nastavitev | Primer | Zahtevano ujemanje |
|---|---|---|
| Javni vir MCP | `https://mcp.example.com/mcp` | Odjemalčev `resource` parameter, ciljna skupina JWT, preverjanje ciljne skupine APIM in preverjanje ciljne skupine zalednega sistema |
| Izdajatelj avtorizacijskega strežnika | `https://login.example.com/tenant` | Metapodatki ponudnika, izdajatelj JWT, zaupanje APIM in zaupanje zalednega sistema |
| Zahtevano dovoljenje | `mcp.access` | Dovoljenja žetona in pravila avtorizacije obeh prehodov/zalednega sistema |
| Metapodatki zaščitenega vira | Javni URL HTTPS, naveden v izzivu MCP | Metapodatkov `resource` je javni vir MCP; `authorization_servers` določa zaupanja vrednega izdajatelja |

Uporabite javni URI vira MCP kot ciljno občinstvo, tudi kadar APIM dostopa do
drugega zasebnega gostiteljskega imena zaledja. Te vrednosti ohranite usklajene, namesto da
bi oslabili preverjanje in sprejeli ID odjemalca ali žeton nepovezanega API-ja.

Vzorec uporablja lokalni tok poverilnic odjemalca, register odjemalcev v pomnilniku
in podpisne ključe, ustvarjene ob zagonu. Spreminjanje `DEMO_OAUTH_ISSUER` ali
`DEMO_OAUTH_RESOURCE` spremeni demonstracijske naslove; ne integrira zunanjega
ponudnika identitete, ne shranjuje trajno ključev in ne konfigurira zaupanja za produkcijsko okolje.

Za produkcijsko okolje implementirajte in preverite namensko avtorizacijsko-strežniško
integracijo z vztrajno rotacijo ključev in upravljanjem poverilnic pred
uvedbo. Interaktivni odjemalci zahtevajo avtorizacijsko kodo OAuth 2.1 z
PKCE, preverjanje izdajatelja odgovora za avtorizacijo in upoštevanje trenutnih zahtev za registracijo odjemalcev,
pri čemer dajte prednost CIMD pred zastarelim DCR. Lokalni prikaz za komunikacijo med stroji
ne implementira teh interaktivnih tokov. Upoštevajte
[trenutne zahteve MCP glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pripravite mejo aplikacije Container App

Za ta strežnik Java po meri uporabite samostojno aplikacijo za vsebnike. Gostovanje vsebnika
ne doda ali nadgradi samodejno avtorizacije MCP.

1. Projekt lokalno zgradite in preverite z uporabo [README](README.md), nato
   zgradite [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) v okolju z Dockerjem. Izvajanje vsebnika
   ni zajeto v lokalnih testih Maven.
2. Načrtujte ciljni vhodni port **8081**, ki ustreza temu vzorcu. Njegov privzeti
   `SERVER_ADDRESS=127.0.0.1` ni dosegljiv prek posredovanja vrat vsebnika.
   Povezava znotraj vsebnika z `SERVER_ADDRESS=0.0.0.0` je potrebna za
   vhodni promet, vendar aplikacije ne pripravi za javno uporabo.
3. Ohranite validator glav SDK-ja. Njegove lokalne sezname dovoljenih zamenjajte z
   pregledanimi in izrecnimi vrednostmi zalednega prehoda/za Host ter odobrenimi izvori brskalnika (Origins)
   za izbrano topologijo. Ne odstranite preverjanja in ne uporabljajte neomejenih
   nadomestnih znakov za omogočanje usmerjanja. Posredovanim glavam zaupajte samo od
   prehodnega strežnika, ki ga nadzorujete.
4. Dajte prednost zasebnemu zaledju, dosegljivemu prek APIM, ali omejite vhodni promet v zaledje na
   predvideno omrežje prehoda. Aplikacije Container App ne omogočite javno
   dosegljive zgolj zato, da bi poenostavili konfiguracijo prehoda.
5. Na javni meji zahtevajte HTTPS in preverjajte potrdila TLS zaledja.
   Poverilnice shranjujte v upravljanih skrivnostih ali v Key Vault, ne v plasteh slike,
   ukazih ali izvornih datotekah.
6. Pred dodajanjem replik razrešite vprašanje trajne hrambe ključev in integracije ponudnika.
   Nespremenjeni demo uporablja ključe za podpisovanje za vsak proces posebej; ti niso storitev skupne identitete
   in se spremenijo ob ponovnem zagonu.

Za podprte možnosti gostovanja in vhodnega prometa glejte
[MCP v storitvi Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
in [vhodni promet storitve Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurirajte mejo APIM

Uporabite APIM za zaščito in usmerjanje obstoječe končne točke MCP HTTP. Ne predpostavljajte
da omogočanje upravljane funkcije MCP nadgradi protokol zalednega sistema.

**Preverjajte na obeh mejah.** Konfigurirajte ustrezno validacijsko
politiko, ki preverja zaupanja vreden podpis, izdajatelja, potek veljavnosti in javno ciljno občinstvo MCP
ter zahtevano dovoljenje, preden usmerite zahteve za orodja. Uskladite ponudnikovo
dejansko obliko zahtevka za scope ali dovoljenje aplikacije. Preverjanje zalednega JWT-ja in
dovoljenj naj ostane omogočeno, tudi kadar APIM preverja isto zahtevo.

APIM-jev `validate-jwt` lahko uporabi ponudnikovo odkrivanje OpenID Connect
dokument za iskanje podpisnih ključev. Uporabite dejanske metapodatke, ki jih podpira ponudnik
in konfiguracijo rotacije ključev. Ta predstavitev ne omogoča odkrivanja OIDC:
ne predpostavljajte `/.well-known/openid-configuration` obstaja in ne zamenjujte
odkrivanja avtorizacijskega strežnika z metapodatki zaščitenega vira MCP.

**Ohranite dosegljivost odkrivanja.** Usmerjajte metapodatke zaščitenega vira, ne da bi
zahtevali dostopni žeton, ki ga odjemalci poskušajo pridobiti. Ohranite izziv 401
`WWW-Authenticate` izziv in njegov `resource_metadata` URL. Izziv
in metapodatki morajo vsebovati dosegljive javne URL-je HTTPS, ne naslovov povratne zanke ali
zasebnih naslovov vsebnikov. Če APIM zavrne zahtevo, preden ta doseže
zaledni sistem, mora lastni odgovor 401 v APIM vsebovati ustrezen izziv z metapodatki.
Odkrivanje avtorizacijskega strežnika in končne točke žetonov naj bodo zunaj poti orodij MCP
zahteve po dostopnem žetonu; končna točka žetonov še vedno zahteva
odjemalsko avtentikacijo svojega ponudnika.

Združeni lokalni demo ustvari svoj izziv metapodatkov na podlagi lokalnega izdajatelja
ker si obe vlogi delita isti izvor. Ločitev avtorizacijskega strežnika
od vira MCP zahteva prilagoditev te logike in njeno preizkušanje prek
prehodnika; samo spreminjanje lastnosti naslovov ne zadostuje.

**Ohranite protokol.** Posredujte POST `/mcp`, telo JSON, vključno z
za posamezno zahtevo `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ter
zahtevanimi glavami za pogajanje o vsebini. Ohranite napake JSON-RPC in pretočne
odgovore POST, ne da bi jih nadomeščali s prijavnim HTML-jem ali zadrževali napredek v medpomnilniku do
dokončanja ali uveljavljali neprimeren časovni limit. Ne dodajajte začetnega rokovanja,
glave seje ali nadaljujočega se GET-prenosa. Ne predpomnite v skupnem predpomnilniku overjenih
rezultatov MCP med klicatelji.

**Ne posredujte nepovezanih žetonov.** Isti žeton nosilca, vezan na vir MCP
se lahko prek APIM posreduje njegovemu lastnemu zaledju MCP, kjer se znova preveri.
To je posredovanje prek prehoda za en logični vir, ne pa dovoljenje za sprejemanje
žetona, izdanega za drug API, ali za njegovo posredovanje nadaljnji storitvi. Pridobite
ločeno pooblaščene poverilnice, pravilno namenjene za klice nadaljnjih storitev.
Nikoli ne onemogočite preverjanja v zaledju ali ne nadomeščajte preverjanj ciljne publike, da bi žeton
sprejeli.

Glejte [zavarovanje dostopa MCP v APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
in [referenca pravilnika validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Kontrolni seznam za prevzem uvedbe

Te preveritve izvedite prek javnega prehoda in zabeležite dejanske ukaze
in izhode, preden uvedbo opišete kot delujočo:

- Manjkajoči žeton vrne status 401 z dosegljivimi metapodatki o zaščitenem viru
  izziv; metapodatki določajo javni vir in zaupanja vrednega izdajatelja.
- Napačen izdajatelj, ciljna skupina, dovoljenja, potekli žetoni in neveljavni podpisi
  so zavrnjeni tako v APIM kot v zalednem sistemu. Nobena alternativna pot ne zaobide preverjanj.
- Pooblaščeni odjemalec, ki uporablja trenutni protokol, odkrije strežnik, izpiše seznam in pokliče
  `hello`, in prek APIM prejme pričakovani pozdrav.
- Neobdelani odgovori ohranijo `resultType`; nepodprte različice so zavrnjene;
  Origin/zaščita Host in vedenje, omejeno na POST, ostajata učinkovita.
- Pretakanje, kjer se uporablja, ohrani napredek in dokončanje. Predpomnjenje prehoda,
  CORS, pravilniki za napake in časovne omejitve ne spreminjajo pogodbe MCP.
- Preizkusi ponovnega zagona, rotacije podpisnih ključev in replik ohranjajo predvideno
  vedenje avtorizacije, ne da bi razkrivali žetone v dnevnikih.

Lokalni rezultati Java in Inspector veljajo samo za lokalni vzorec; ne
potrjujejo delovanja uvedbe v Azure. Preverite vire Azure, usmerjanje, pravilnike,
zaupanje v ponudnika in stroške uvedbe glede na uvedbo, ki ste jo konfigurirali.

## Preverjanje in naslednji korak

Če prehod preveri žeton, ali lahko zaledni sistem preskoči lastna preverjanja ciljne publike in
preverjanja dovoljenj? Ne. Avtorizacijo uveljavljajte in preverjajte na obeh mejah.
Ta dodatek je oblikovalska vaja, ne navodilo za uvedbo. Vrnite se na
[kazalo naprednih tem](../README.md) in izberite drugo temo 5. stopnje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->