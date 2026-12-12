# Naplánujte nasadenie MCP chránené protokolom OAuth v Azure

Táto lekcia sa zameriava na [špecifikáciu MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hostí kontajner; Azure API Management (APIM) je
bránou pred jeho koncovým bodom MCP.

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových služieb. Najprv dokončite [zabezpečenie modulu 02](../../02-Security/README.md),
túto [miestnu lekciu OAuth](README.md), a [modul 09](../../09-CaseStudy/README.md).
APIM je brána, ktorá dokáže overovať a smerovať požiadavky skôr, než sa dostanú do
vášho backendu; nenahrádza autorizačné kontroly backendu.
Zdieľanie prostriedkov medzi zdrojmi (CORS) určuje, ktoré zdroje prehliadača môžu čítať
odpovede; nejde o náhradu autorizácie.
OpenID Connect (OIDC) je vrstva identity postavená na OAuth.

> [!IMPORTANT]
> Tento dodatok je kontrolný zoznam návrhu nasadenia, nie otestovaný Azure
> recept na nasadenie. Neupravená lokálna ukážka nie je
> pripravená na verejný prístup. Lokálne testy neoverili žiadnu Container App, politiku APIM ani externého poskytovateľa identity
> ani cloudové poverenia.

## Čo sa naučíte

- Identifikujte verejný zdroj MCP a vydavateľa autorizačného servera.
- Opíšte kontroly požadované na bráne a v backende.
- Naplánujte akceptačné testy predtým, ako nasadenie označíte za pripravené na produkciu.

## Cieľové verzie a testované zdroje

| Komponent | Cieľ |
|---|---|
| Špecifikácia MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Pozri [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Začnite s [lokálnym nastavením a pokynmi k nástroju Inspector](README.md). Skutočná
implementácia, nie druhý príklad konfigurácie, je smerodajná:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registruje
  nástroj greeting a zoznamy povolených hodnôt hlavičky Host/Origin
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  oddeľuje filtre autorizačného servera a servera zdrojov, zverejňuje
  metadáta chráneného zdroja a overuje vydavateľa, audienciu zdroja a rozsah oprávnení.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definuje
  lokálneho vydavateľa, zdroj a port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testuje lokálne vydávanie tokenov, metadáta, autentifikované volania MCP a
  prípady odmietnutia prenosu.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontroluje konfiguráciu klienta a odmieta nesprávnych vydavateľov JWT a audiencie.

Tieto testy nepreukazujú, že brána zachováva rovnaké správanie.
Toto cvičenie neposkytuje nasaditeľnú politiku APIM.

## Vyberte verejný zdroj a vydavateľa

Pole **vydavateľa** identifikuje autorizačný server, ktorý podpisuje tokeny.
Pole **cieľového publika zdroja** identifikuje API, ku ktorému môže token pristupovať. ID klienta
identifikuje volajúcu aplikáciu; nejde o cieľové publikum MCP zdroja.

Napríklad, nasledujúce položky sú zástupné označenia v návrhu, nie nasadené koncové body:

| Nastavenie | Príklad | Požadovaná zhoda |
|---|---|---|
| Verejný zdroj MCP | `https://mcp.example.com/mcp` | Klientov `resource` parameter, publikum JWT, kontrola publika v APIM a kontrola publika v backende |
| Vydavateľ autorizačného servera | `https://login.example.com/tenant` | Metadáta poskytovateľa, vydavateľ JWT, dôveryhodnosť v APIM a dôveryhodnosť backendu |
| Požadované oprávnenie | `mcp.access` | Oprávnenia tokenu a pravidlá autorizácie brány/backendu |
| Metadáta chráneného zdroja | Verejná URL HTTPS oznámená vo výzve MCP | Pole metadát `resource` je verejným zdrojom MCP; `authorization_servers` označuje dôveryhodného vydavateľa |

Ako hodnotu audience použite verejné URI prostriedku MCP, aj keď APIM pristupuje k
inému názvu hostiteľa súkromného backendu. Udržujte tieto hodnoty konzistentné namiesto toho, aby ste
oslabovali validáciu a akceptovali ID klienta alebo token nesúvisiaceho API.

Ukážka používa lokálny grant typu client-credentials, register klientov v pamäti
a podpisovacie kľúče vygenerované pri spustení. Zmena `DEMO_OAUTH_ISSUER` alebo
`DEMO_OAUTH_RESOURCE` mení demo adresy; neintegruje však externého
poskytovateľa identity, neukladá kľúče ani nekonfiguruje dôveryhodnosť pre produkčné prostredie.

V produkčnom prostredí implementujte a overte vyhradenú integráciu autorizačného servera
s trvalou rotáciou kľúčov a správou poverení pred
nasadením. Interaktívni klienti vyžadujú autorizačný tok OAuth 2.1 s
PKCE, validáciu vydavateľa v autorizačnej odpovedi a aktuálne požiadavky na registráciu klientov,
pričom sa uprednostňuje CIMD pred zastaraným DCR. Lokálna ukážka komunikácie medzi strojmi
neimplementuje tieto interaktívne toky. Riaďte sa
[aktuálnymi požiadavkami MCP na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pripravte hranice aplikácie Container App

Pre tento vlastný server Java použite samostatnú kontajnerovú aplikáciu. Prevádzka kontajnera
automaticky nepridáva ani neaktualizuje autorizáciu MCP.

1. Zostavte a lokálne overte projekt pomocou [README](README.md), potom
   zostavte [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) v prostredí s Dockerom. Spúšťanie kontajnera
   sa netestuje v rámci lokálnych testov Maven.
2. Naplánujte cieľový port ingressu **8081**, zodpovedajúci tejto ukážke. Jeho predvolená adresa
   `SERVER_ADDRESS=127.0.0.1` nie je dostupná cez presmerovanie portov kontajnera.
   Naviazanie vo vnútri kontajnera na `SERVER_ADDRESS=0.0.0.0` je potrebné na sprístupnenie cez
   ingress, ale aplikácia tým nie je pripravená na verejné použitie.
3. Ponechajte validátor hlavičiek SDK. Jeho zoznamy povolených hodnôt, určené iba pre lokálne prostredie, nahraďte
   preverenými, explicitnými backendovými/hodnotami Host brány a schválenými Origins prehliadača
   pre zvolenú topológiu. Neodstraňujte validáciu ani nepoužívajte neobmedzené
   zástupné znaky, aby fungovalo smerovanie. Dôverujte preposlaným hlavičkám iba od
   brány, ktorú ovládate.
4. Uprednostnite súkromný backend dostupný pre APIM alebo obmedzte vstupnú prevádzku do backendu na
   určenú sieť brány. Nesprístupňujte aplikáciu Container App verejne
   len preto, aby ste zjednodušili konfiguráciu brány.
5. Vyžadujte HTTPS na verejnej hranici a overujte certifikáty TLS backendu.
   Ukladajte prihlasovacie údaje do spravovaných tajomstiev alebo do Key Vaultu, nie do vrstiev obrazu,
   príkazov ani zdrojových súborov.
6. Vyriešte perzistenciu kľúčov a integráciu poskytovateľa pred pridaním replík.
   Podpisové kľúče v jednotlivých procesoch nezmeneného dema nie sú zdieľanou službou identity
   a menia sa pri reštarte.

Informácie o podporovaných možnostiach hostingu a ingressu nájdete v
[MCP v Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
a [ingress v Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Nakonfigurujte hranicu APIM

Použite APIM na ochranu a smerovanie existujúceho koncového bodu MCP HTTP. Nepredpokladajte
že povolenie spravovanej funkcie MCP inovuje protokol backendu.

**Overenie na oboch hraniciach.** Nakonfigurujte vhodnú politiku overovania tokenov
na kontrolu dôveryhodného podpisu, vydavateľa, expirácie a cieľovej skupiny verejného MCP
a požadovaného oprávnenia pred smerovaním požiadaviek na nástroje. Zohľadnite skutočný
formát nároku poskytovateľa na rozsah alebo aplikačné oprávnenie. Ponechajte overovanie JWT a
overovanie oprávnení v backende zapnuté, aj keď APIM overuje tú istú požiadavku.

APIM-ova `validate-jwt` politika môže používať dokument poskytovateľa na zisťovanie OpenID Connect
na vyhľadanie podpisových kľúčov. Použite skutočne podporované metadáta poskytovateľa
a konfiguráciu rotácie kľúčov. Táto ukážka nepovoľuje zisťovanie OIDC:
nepredpokladajte, že `/.well-known/openid-configuration` existuje, a nezamieňajte si
zisťovanie autorizačného servera s metadátami chráneného prostriedku MCP.

**Zachovajte dostupnosť discovery.** Sprístupnite metadáta chráneného zdroja bez
vyžadovania prístupového tokenu, ktorý sa klienti snažia získať. Zachovajte odpoveď 401
`WWW-Authenticate` výzvu a jej `resource_metadata` URL. Výzva
aj metadáta musia obsahovať dostupné verejné adresy URL HTTPS, nie adresy loopback ani súkromné adresy kontajnerov. Ak APIM odmietne požiadavku skôr, než sa dostane
na backend, vlastná odpoveď 401 od APIM musí obsahovať príslušnú výzvu s metadátami.
Ponechajte objavovanie autorizačného servera a koncové body tokenov mimo
požiadavky na prístupový token na trase nástroja MCP; koncový bod tokenov stále vyžaduje klientske overenie svojho
poskytovateľa.
.

Kombinovaná lokálna ukážka vytvára výzvu metadát zo svojho lokálneho vydavateľa
pretože obe roly zdieľajú jeden pôvod. Oddelenie autorizačného servera
od prostriedku MCP si vyžaduje úpravu tejto logiky a jej testovanie cez
bránu; samotná zmena vlastností adries nestačí.

**Zachovajte protokol.** Preposielajte POST `/mcp`, telo JSON vrátane
pre každú požiadavku `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, a
požadované hlavičky na vyjednávanie obsahu. Zachovajte chyby JSON-RPC a streamované
odpovede POST bez nahrádzania prihlasovacím HTML, zhromažďovania priebehu do vyrovnávacej pamäte až do
dokončenia ani nastavovania nevhodného časového limitu. Nepridávajte úvodné nadviazanie spojenia,
hlavičku relácie ani obnoviteľný prenos GET. Neukladajte do zdieľanej vyrovnávacej pamäte autentifikované
výsledky MCP medzi volajúcimi.

**Neposielajte ďalej nesúvisiace tokeny.** Rovnaký bearer token viazaný na zdroj MCP
môže prejsť cez APIM do vlastného backendu MCP, kde sa znova overí.
Ide o presmerovanie cez bránu pre jeden logický zdroj, nie o oprávnenie prijímať
token vydaný pre iné API ani ho preposielať nadväzujúcej službe. Získajte
samostatné, správne autorizované poverenia vhodne zacielené na volania nadväzujúcich služieb.
Nikdy nevypínajte overovanie na backende ani nenahrádzajte kontroly audience, aby bol token
prijatý.

Pozrite si [zabezpečenie prístupu k MCP v APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
a [referenciu k politike validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Kontrolný zoznam na prevzatie nasadenia

Spustite tieto kontroly voči verejnej bráne a zaznamenajte skutočné príkazy
a výstupy, než označíte nasadenie za funkčné:

- Chýbajúci token vracia stav 401 spolu s dostupnými metadátami chráneného zdroja
  výzvy; metadáta identifikujú verejný zdroj a dôveryhodného vydavateľa.
- Nesprávny vydavateľ, publikum, oprávnenia, expirované tokeny a neplatné podpisy
  odmietajú APIM aj backend. Žiadna alternatívna cesta neobchádza kontroly.
- Autorizovaný klient používajúci aktuálny protokol objaví server, vypíše a zavolá
  `hello`, a cez APIM dostane očakávaný pozdrav.
- Surové odpovede zachovávajú `resultType`; nepodporované verzie sa odmietajú;
  Origin/ochrana Host a správanie obmedzené na požiadavky POST zostávajú účinné.
- Streamovanie, ak sa používa, zachováva priebeh aj dokončenie. Ukladanie do vyrovnávacej pamäte brány,
  CORS, pravidlá spracovania chýb a časové limity nemenia zmluvu MCP.
- Reštartovanie, rotácia podpisovacích kľúčov a testy replík zachovávajú zamýšľané
  správanie autorizácie bez toho, aby sa tokeny odhaľovali v protokoloch.

Lokálne výsledky Java a Inspector sa vzťahujú iba na lokálnu vzorku; nepotvrdzujú
správanie nasadenia v Azure. Overte prostriedky Azure, smerovanie, politiky,
dôveryhodnosť poskytovateľa a náklady na nasadenie podľa vlastného nakonfigurovaného nasadenia.

## Kontrola a ďalší krok

Ak brána overí token, môže backend vynechať vlastné kontroly publika a
oprávnení? Nie. Autorizáciu uplatňujte a overujte na oboch hraniciach.
Táto príloha je návrhové cvičenie, nie návod na nasadenie. Vráťte sa do
[indexu pokročilých tém](../README.md) a vyberte si ďalšiu tému 5. fázy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->