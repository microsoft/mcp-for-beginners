# Naplánujte nasadenie MCP chránené protokolom OAuth v Azure

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hostí kontajner; Azure API Management (APIM) je
bránou pred jeho koncovým bodom MCP.

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania,
a zriaďovania cloudu. Najprv dokončite [modul zabezpečenia 02](../../02-Security/README.md),
aj [lekciu o lokálnom OAuth](README.md), a [modul 09](../../09-CaseStudy/README.md).
APIM je brána, ktorá môže overovať požiadavky a smerovať ich ešte predtým, ako dorazia na
váš backend; nenahrádza autorizačné kontroly backendu.
Zdieľanie zdrojov medzi rôznymi pôvodmi (CORS) určuje, ktoré pôvody prehliadača môžu čítať
odpovede; nenahrádza autorizáciu.
OpenID Connect (OIDC) je vrstva identity postavená na OAuth.

> [!IMPORTANT]
> Táto príloha je kontrolným zoznamom návrhu nasadenia, nie otestovaným
> postupom nasadenia Azure. Neupravená lokálna ukážka nie je
> pripravená na verejné sprístupnenie. V lokálnych testoch sa netestovala žiadna aplikácia Container App, politika APIM, externý poskytovateľ identity
> ani cloudové poverenia.

## Čo sa naučíte

- Identifikujte verejný zdroj MCP a vydavateľa autorizačného servera.
- Opíšte kontroly požadované na bráne a v backende.
- Naplánujte akceptačné testy predtým, ako nasadenie označíte za pripravené na produkciu.

## Cieľové verzie a testovaný zdroj

| Komponent | Cieľ |
|---|---|
| Špecifikácia MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Pozrite si [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js pre Inspector | 26.14.0 |

Začnite s [lokálnym nastavením a pokynmi pre Inspector](README.md). Skutočná
implementácia, nie druhý príklad konfigurácie, je referenciou:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registruje
  nástroj greeting a hlavičku Host pre loopback/zoznamy povolených hodnôt Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  oddeľuje filtre autorizačného servera a servera prostriedkov, zverejňuje
  metadáta o chránenom prostriedku a overuje vydavateľa, publikum prostriedku a rozsah oprávnení.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definuje
  lokálneho vydavateľa, prostriedok a port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testuje lokálne vydávanie tokenov, metadáta, autentifikované volania MCP a
  prípady odmietnutia na úrovni prenosu.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontroluje konfiguráciu klienta a odmieta nesprávnych vydavateľov a publiká JWT.

Tieto testy nedokazujú, že brána zachováva rovnaké správanie.
Toto cvičenie neposkytuje nasaditeľnú politiku APIM.

## Vyberte verejný zdroj a vydavateľa

Tento **vydavateľ** identifikuje autorizačný server, ktorý podpisuje tokeny.
Toto **cieľové publikum zdroja** identifikuje API, ku ktorému môže token pristupovať. ID klienta
identifikuje volajúcu aplikáciu; nejde o cieľové publikum zdroja MCP.

Napríklad nasledujúce položky sú zástupné hodnoty návrhu, nie nasadené koncové body:

| Nastavenie | Príklad | Požadovaný súlad |
|---|---|---|
| Verejný zdroj MCP | `https://mcp.example.com/mcp` | Klientov `resource` parameter, audiencia JWT, kontrola audiencie v APIM a kontrola audiencie v backende |
| Vydavateľ autorizačného servera | `https://login.example.com/tenant` | Metadáta poskytovateľa, vydavateľ JWT, dôveryhodnosť v APIM a dôveryhodnosť v backende |
| Požadované oprávnenie | `mcp.access` | Oprávnenia tokenu a pravidlá autorizácie brány/backendu |
| Metadáta chráneného zdroja | Verejná adresa HTTPS uvádzaná vo výzve MCP | V metadátach `resource` je verejným zdrojom MCP; `authorization_servers` označuje dôveryhodného vydavateľa |

Ako audience použite verejné URI prostriedku MCP, aj keď APIM pristupuje k
inému názvu hostiteľa súkromného backendu. Udržujte tieto hodnoty konzistentné namiesto toho, aby ste
oslabovali validáciu tak, aby akceptovala ID klienta alebo token nesúvisiaceho API.

Ukážka používa lokálny grant poverení klienta, register klientov v pamäti
a podpisovacie kľúče generované pri spustení. Zmena `DEMO_OAUTH_ISSUER` alebo
`DEMO_OAUTH_RESOURCE` mení ukážkové adresy; neintegruje externého
poskytovateľa identity, neuchováva kľúče ani nekonfiguruje dôveru pre produkčné prostredie.

Pre produkčné nasadenie implementujte a overte vyhradenú integráciu s autorizačným serverom
s trvalou rotáciou kľúčov a správou poverení pred
nasadením. Interaktívni klienti vyžadujú autorizačný tok OAuth 2.1 s autorizačným kódom a
PKCE, validáciu vydavateľa autorizačnej odpovede a aktuálne požiadavky na registráciu klientov,
pričom sa uprednostňuje CIMD pred zastaraným DCR. Lokálna ukážka komunikácie medzi strojmi
tieto interaktívne toky neimplementuje. Postupujte podľa
[aktuálnych požiadaviek na autorizáciu MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pripravte hranicu aplikácie Container App

Pre tento vlastný server Java použite samostatnú kontajnerovú aplikáciu. Hostovanie kontajnera
automaticky nepridáva ani neaktualizuje autorizáciu MCP.

1. Zostavte a overte projekt lokálne pomocou [súboru README](README.md), potom
   zostavte [súboru Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) v prostredí s Dockerom. Spúšťanie kontajnera
   nie je pokryté lokálnymi testami Maven.
2. Naplánujte cieľový port ingressu **8081**, zodpovedajúci tejto ukážke. Jeho predvolená adresa
   `SERVER_ADDRESS=127.0.0.1` nie je dostupná cez presmerovanie portov kontajnera.
   Naviazanie vo vnútri kontajnera na `SERVER_ADDRESS=0.0.0.0` je nevyhnutné pre
   prístup cez ingress, ale aplikácia tým nie je pripravená na verejné použitie.
3. Ponechajte validátor hlavičiek SDK. Nahraďte jeho zoznamy povolených hodnôt obmedzené na lokálne prostredie
   posúdenými explicitnými hodnotami Host backendovej/brány a schválenými Origins prehliadača
   pre zvolenú topológiu. Neodstraňujte validáciu ani nepoužívajte neobmedzené
   zástupné znaky, aby ste zaistili funkčné smerovanie. Hlavičkám s preposlanými údajmi dôverujte iba od
   brány, ktorú spravujete.
4. Uprednostnite súkromný backend dostupný z APIM alebo obmedzte ingress backendu na
   zamýšľanú sieť brány. Nesprístupňujte Container App verejne
   len preto, aby sa zjednodušila konfigurácia brány.
5. Vyžadujte HTTPS na verejnom rozhraní a overujte certifikáty TLS backendu.
   Ukladajte prihlasovacie údaje do spravovaných tajomstiev alebo Key Vault, nie do vrstiev obrazu,
   príkazov ani zdrojových súborov.
6. Vyriešte uchovávanie kľúčov a integráciu poskytovateľa ešte pred pridaním replík.
   Podpisovacie kľúče nezmeneného dema, ktoré sú samostatné pre každý proces, nepredstavujú zdieľanú službu identity
   a menia sa pri reštarte dema.

Informácie o podporovaných možnostiach hostingu a ingressu nájdete v
[MCP v Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
a [ingresse služby Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Nakonfigurujte hranicu APIM

Použite APIM na ochranu a smerovanie existujúceho koncového bodu MCP HTTP. Nepredpokladajte
že povolenie spravovanej funkcie MCP aktualizuje protokol back-endu.

**Overujte na oboch hraniciach.** Nakonfigurujte vhodnú politiku na overovanie tokenov
na kontrolu dôveryhodného podpisu, vydavateľa, platnosti, verejného publika MCP
a požadovaného oprávnenia pred smerovaním požiadaviek na nástroje. Zodpovedajú skutočnému formátu claimu poskytovateľa
scope alebo oprávnenia aplikácie. Ponechajte zapnuté overovanie JWT a oprávnení v backende, aj
keď APIM overuje tú istú požiadavku.

APIM-u `validate-jwt` politika môže použiť zisťovanie OpenID Connect poskytovateľa
dokument na vyhľadanie podpisových kľúčov.
Použite podporované metadáta skutočného poskytovateľa a konfiguráciu rotácie kľúčov. Táto ukážka nepovoľuje zisťovanie OIDC:
nepredpokladajte, že `/.well-known/openid-configuration` existuje a nezamieňajte si
zisťovanie autorizačného servera s metadátami chráneného prostriedku MCP.

**Zachovajte dostupnosť zisťovania.** Smerujte metadáta chráneného zdroja bez
vyžadovania prístupového tokenu, ktorý sa klienti snažia získať. Zachovajte odpoveď 401
`WWW-Authenticate` výzvu a jej `resource_metadata` URL. Výzva
a metadáta musia obsahovať dostupné verejné adresy HTTPS, nie adresy spätnej slučky ani súkromné adresy kontajnerov. Ak APIM odmietne požiadavku skôr, než sa dostane
na backend, vlastná odpoveď 401 APIM musí obsahovať príslušnú výzvu s metadátami.
Zachovajte zisťovanie autorizačného servera a koncové body tokenov mimo trasy nástroja MCP
mimo požiadavky na prístupový token pre trasu nástroja MCP; koncový bod tokenov stále vyžaduje klientsku autentifikáciu svojho
poskytovateľa.
poskytovateľa.

Kombinovaná lokálna ukážka vytvára výzvu metadát zo svojho lokálneho vydavateľa
pretože obe roly zdieľajú jeden origin. Oddelenie autorizačného servera
od prostriedku MCP si vyžaduje úpravu tejto logiky a jej testovanie cez
bránu; samotná zmena vlastností adries nestačí.

**Zachovajte protokol.** Preposielajte POST `/mcp`, telo JSON vrátane
pre každú požiadavku `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, a
požadované hlavičky na vyjednávanie obsahu. Zachovajte chyby JSON-RPC a streamované
odpovede POST bez nahrádzania prihlasovacím HTML, priebežného ukladania až do
dokončenia ani nastavenia nevhodného časového limitu. Nepridávajte úvodné podanie ruky,
hlavičku relácie ani prenos GET s možnosťou obnovenia. Neukladajte do zdieľanej vyrovnávacej pamäte autentifikované
výsledky MCP medzi volajúcimi.

**Nepreposielajte nesúvisiace tokeny.** Ten istý bearer viazaný na zdroj MCP
token môže prejsť cez APIM do vlastného backendu MCP, kde sa znova overí.
Ide o preposielanie cez bránu pre jeden logický zdroj, nie o oprávnenie prijímať
token vydaný pre iné API ani ho preposielať nadväzujúcej službe. Získajte
samostatné, riadne autorizované poverenia určené pre volania nadväzujúcich služieb.
Nikdy nevypínajte overovanie v backende ani nenahrádzajte kontrolu príjemcu tokenu, aby bol token
prijatý.

Pozrite si [zabezpečenie prístupu MCP v APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
a [referenciu k politike validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Kontrolný zoznam na schválenie nasadenia

Spustite tieto kontroly voči verejnej bráne a zaznamenajte skutočné príkazy
a výstupy predtým, než nasadenie označíte za funkčné:

- Chýbajúci token vráti stav 401 spolu s dostupnými metadátami chráneného zdroja
  vo výzve; metadáta identifikujú verejný zdroj a dôveryhodného vydavateľa.
- Nesprávny vydavateľ, publikum, oprávnenia, expirované tokeny a neplatné podpisy
  odmietajú APIM aj backend. Žiadna alternatívna trasa neobchádza kontroly.
- Autorizovaný klient používajúci aktuálny protokol objaví server, vypíše zoznam a zavolá
  `hello`, pričom cez APIM dostane očakávaný pozdrav.
- Surové odpovede si zachovávajú `resultType`; nepodporované verzie sa odmietajú;
  Ochrana hlavičiek Origin/Host a správanie obmedzené iba na POST zostávajú účinné.
- Streamovanie, ak sa používa, zachováva priebeh aj dokončenie. Ukladanie do vyrovnávacej pamäte brány,
  CORS, pravidlá spracovania chýb a časové limity nemenia zmluvu MCP.
- Reštart, rotácia podpisového kľúča a testy replík zachovávajú zamýšľané
  správanie autorizácie bez odhaľovania tokenov v protokoloch.

Lokálne výsledky Java a Inspectoru sa vzťahujú iba na lokálnu ukážku; nepreukazujú
správanie nasadenia v Azure. Overte zdroje Azure, smerovanie, zásady,
dôveryhodnosť poskytovateľa a náklady na nasadenie podľa vlastného nakonfigurovaného nasadenia.

## Kontrola a ďalší krok

Ak brána overí token, môže backend vynechať vlastné kontroly publika a
oprávnení? Nie. Autorizáciu uplatňujte a overujte na oboch hraniciach.
Tento dodatok je návrhové cvičenie, nie návod na nasadenie. Vráťte sa do
[indexu pokročilých tém](../README.md) a vyberte si inú tému 5. fázy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->