# Naplánujte nasazení MCP chráněné protokolem OAuth v Azure

Tato lekce se zaměřuje na [Specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hostuje kontejner; Azure API Management (APIM) je
bránou před jeho koncovým bodem MCP.

**Fáze 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minut**, bez započítání nastavení, stahování,
a zřizování cloudových prostředků. Nejprve dokončete [zabezpečení modulu 02](../../02-Security/README.md),
dále [lekci místního OAuth](README.md)a [modul 09](../../09-CaseStudy/README.md).
APIM je brána, která může ověřovat požadavky a směrovat je, než dorazí
do vašeho backendu; nenahrazuje autorizační kontroly backendu.
Sdílení prostředků mezi různými zdroji (CORS) určuje, které původy v prohlížeči mohou číst
odpovědi; nejde o náhradu autorizace.
OpenID Connect (OIDC) je vrstva identity postavená na OAuth.

> [!IMPORTANT]
> Tento dodatek je kontrolní seznam návrhu nasazení, nikoli ověřený Azure
> postup nasazení. Neupravená místní ukázka není
> připravena na veřejný příchozí provoz. Žádná Container App, zásada APIM, externí poskytovatel identity
> ani cloudové přihlašovací údaje nebyly ověřeny místními testy.

## Co se naučíte

- Určete veřejný zdroj MCP a vydavatele autorizačního serveru.
- Popište kontroly vyžadované na bráně a v backendu.
- Naplánujte akceptační testy, než nasazení označíte za připravené pro produkční prostředí.

## Cílové verze a testovaný zdroj

| Komponenta | Cíl |
|---|---|
| Specifikace MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Viz [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Začněte s [místním nastavením a pokyny k Inspectoru](README.md). Skutečná
implementace, nikoli druhý příklad konfigurace, je směrodatným zdrojem:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registruje
  nástroj greeting a seznamy povolených položek pro loopback Host a/Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  odděluje filtry autorizačního serveru a serveru prostředků, zveřejňuje
  metadata chráněného prostředku a ověřuje issuer, audience prostředku a scope.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definuje
  místní issuer, prostředek a port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testuje místní vydávání tokenů, metadata, ověřená volání MCP a
  případy odmítnutí přenosu.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontroluje konfiguraci klienta a odmítá nesprávné issuers a audiences JWT.

Tyto testy nedokládají, že brána zachovává stejné chování.
Toto cvičení neposkytuje nasaditelnou zásadu APIM.

## Vyberte veřejný zdroj a vydavatele

Pole **vydavatele** označuje autorizační server, který podepisuje tokeny.
Pole **cílové skupiny prostředku** označuje API, ke kterému může token přistupovat. ID klienta
označuje volající aplikaci; nejde o cílovou skupinu prostředku MCP.

Například následující položky jsou zástupné symboly v návrhu, nikoli nasazené koncové body:

| Nastavení | Příklad | Požadovaná shoda |
|---|---|---|
| Veřejný prostředek MCP | `https://mcp.example.com/mcp` | Klientský `resource` parametr, publikum JWT, kontrola publika v APIM a kontrola publika v backendu |
| Vydavatel autorizačního serveru | `https://login.example.com/tenant` | Metadata poskytovatele, vydavatel JWT, důvěryhodnost v APIM a důvěryhodnost v backendu |
| Požadované oprávnění | `mcp.access` | Oprávnění tokenu a pravidla autorizace obou bran/a backendu |
| Metadata chráněného prostředku | Veřejná adresa HTTPS uvedená ve výzvě MCP | Pole metadat `resource` je veřejným prostředkem MCP; `authorization_servers` označuje důvěryhodného vydavatele |

Jako audience použijte veřejné URI prostředku MCP, i když APIM dosáhne na
jiný název hostitele soukromého backendu. Udržujte tyto hodnoty konzistentní, místo abyste
oslabovali validaci a přijímali ID klienta nebo token nesouvisejícího rozhraní API.

Ukázka používá místní grant typu client credentials a registr klientů uložený v paměti
a podpisové klíče generované při spuštění. Změna `DEMO_OAUTH_ISSUER` nebo
`DEMO_OAUTH_RESOURCE` mění demo adresy; neintegruje externího
poskytovatele identity, neuchovává klíče ani nekonfiguruje důvěru pro produkční prostředí.

Pro produkční nasazení implementujte a ověřte specializovanou integraci s autorizačním serverem
s trvalou rotací klíčů a správou přihlašovacích údajů před
nasazením. Interaktivní klienti vyžadují autorizační tok OAuth 2.1 s
PKCE, validaci vydavatele autorizační odpovědi a aktuální požadavky na registraci klientů
s upřednostněním CIMD před zastaralým DCR. Místní demo komunikace stroj–stroj
tyto interaktivní toky neimplementuje. Řiďte se
[aktuálními požadavky na autorizaci MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Připravte hranici aplikace Container App

Pro tento vlastní server v Javě použijte samostatnou kontejnerovou aplikaci. Hostování kontejneru
automaticky nepřidává ani neaktualizuje autorizaci MCP.

1. Sestavte a ověřte projekt lokálně podle [souboru README](README.md), poté
   sestavte [soubor Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) v prostředí s Dockerem. Spuštění kontejneru
   není pokryto místními testy Maven.
2. Naplánujte cílový port příchozího provozu **8081**, 8081, který odpovídá tomuto příkladu. Jeho výchozí nastavení
   `SERVER_ADDRESS=127.0.0.1` není dostupné prostřednictvím přesměrování portů kontejneru.
   Naslouchání uvnitř kontejneru na `SERVER_ADDRESS=0.0.0.0` je nezbytné pro
   příchozí provoz, ale nepřipraví aplikaci k veřejnému použití.
3. Zachovejte validátor hlaviček SDK. Jeho seznamy povolených hodnot omezené na místní prostředí nahraďte
   prověřenými explicitními hodnotami Host backendové/brány a schválenými hodnotami Origin prohlížeče
   pro zvolenou topologii. Neodstraňujte validaci ani nepoužívejte neomezené
   zástupné znaky, aby směrování fungovalo. Důvěřujte předávaným hlavičkám pouze od
   brány, kterou ovládáte.
4. Upřednostněte privátní backend dostupný z APIM nebo omezte příchozí provoz do backendu na
   zamýšlenou síť brány. Nezpřístupňujte Container App veřejně
   jen kvůli zjednodušení konfigurace brány.
5. Na veřejném rozhraní vyžadujte HTTPS a ověřujte certifikáty TLS backendu.
   Ukládejte přihlašovací údaje do spravovaných tajných klíčů nebo Key Vault, nikoli do vrstev obrazu,
   příkazů ani zdrojových souborů.
6. Vyřešte trvalé ukládání klíčů a integraci poskytovatele před přidáním replik.
   Podepisovací klíče nezměněné ukázkové aplikace pro jednotlivé procesy netvoří sdílenou službu identity
   a mění se při restartu.

Informace o podporovaných možnostech hostování a příjmu provozu najdete v tématech
[MCP v Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
a [Ingress v Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurace hranice APIM

Použijte APIM k zabezpečení a směrování stávajícího koncového bodu MCP HTTP. Nepředpokládejte
že povolení spravované funkce MCP upgraduje protokol backendu.

**Ověřujte na obou hranicích.** Nakonfigurujte vhodnou zásadu ověřování tokenů
pro kontrolu důvěryhodného podpisu, vydavatele, doby platnosti a cílové skupiny veřejného MCP
a požadovaného oprávnění před směrováním požadavků na nástroje. Použijte skutečný formát deklarace rozsahu nebo oprávnění aplikace poskytovatele.
Ponechte ověřování JWT a oprávnění v backendu zapnuté
i když APIM ověřuje stejný požadavek.

Zásada APIM `validate-jwt` může využívat zjišťovací dokument OpenID Connect poskytovatele
k vyhledání podpisových klíčů. Použijte metadata podporovaná skutečným poskytovatelem
a konfiguraci rotace klíčů. Tato ukázka nepovoluje zjišťování OIDC:
nepředpokládejte `/.well-known/openid-configuration` že existuje a nezaměňujte
zjišťování autorizačního serveru s metadaty chráněného prostředku MCP.

**Zajistěte dostupnost discovery.** Směrujte metadata chráněného prostředku bez
nutnosti přístupového tokenu, který se klienti snaží získat. Zachovejte odpověď 401
`WWW-Authenticate` výzvu a její `resource_metadata` URL. Výzva
a metadata musí obsahovat dostupné veřejné adresy HTTPS, nikoli adresy loopback ani soukromé adresy kontejnerů.
Pokud APIM odmítne požadavek dříve, než dorazí
na backend, vlastní odpověď 401 APIM musí obsahovat příslušnou výzvu s metadaty.
Udržujte discovery autorizačního serveru a koncové body tokenů mimo trasu nástroje MCP
požadavek této trasy na přístupový token; koncový bod tokenu stále vyžaduje ověření klienta svého
poskytovatele.

Kombinovaná lokální ukázka odvozuje výzvu metadat od svého lokálního vydavatele
protože obě role sdílejí jeden původ. Oddělení autorizačního serveru
od prostředku MCP vyžaduje úpravu této logiky a její otestování prostřednictvím
brány; samotná změna vlastností adres nestačí.

**Zachovejte protokol.** Přeposílejte POST `/mcp`, tělo JSON včetně
pro každý požadavek `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, a
požadované hlavičky pro vyjednávání obsahu. Zachovávejte chyby JSON-RPC a streamované
odpovědi POST, aniž byste je nahrazovali přihlašovacím HTML nebo ukládali průběh do vyrovnávací paměti až do
dokončení nebo nastavovali nevhodný časový limit. Nepřidávejte úvodní handshake,
hlavičku relace ani obnovitelný přenos GET. Nesdílejte mezipaměť ověřených
výsledků MCP mezi volajícími.

**Nepředávejte nesouvisející tokeny dál.** Tentýž bearer token vázaný na prostředek MCP
může projít přes APIM do vlastního backendu MCP, kde se znovu ověří.
Jde o předávání přes bránu pro jeden logický prostředek, nikoli o oprávnění přijmout
token vydaný pro jiné API nebo jej předávat navazující službě. Získejte
pověření pro volání navazujících služeb, která jsou autorizována samostatně a správně cílena.
Nikdy nevypínejte ověřování v backendu ani nenahrazujte kontroly audience, aby byl token
přijat.

Viz [zabezpečení přístupu MCP v APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
a [referenční dokumentaci zásady validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Kontrolní seznam pro převzetí nasazení

Proveďte tyto kontroly vůči veřejné bráně a zaznamenejte skutečné příkazy
a výstupy, než nasazení označíte za funkční:

- Chybějící token vrací stav 401 spolu s dostupnými metadaty chráněného prostředku
  pro výzvu; metadata identifikují veřejný prostředek a důvěryhodného vydavatele.
- Nesprávný vydavatel, cílová skupina, oprávnění, vypršené tokeny a neplatné podpisy
  jsou odmítnuty jak APIM, tak backendem. Žádná alternativní cesta kontroly neobchází.
- Autorizovaný klient používající aktuální protokol zjistí informace o serveru, vypíše seznam a zavolá
  `hello`, a přes APIM obdrží očekávaný pozdrav.
- Nezpracované odpovědi zachovávají `resultType`; nepodporované verze jsou odmítnuty;
  Hlavičky Origin/a Host a omezení požadavků pouze na POST zůstávají účinná.
- Streamování, pokud se používá, zachovává průběh a dokončení. Ukládání do mezipaměti brány,
  CORS, zásady zpracování chyb a časové limity nemění smlouvu MCP.
- Testy restartu, rotace podpisového klíče a replik zachovávají zamýšlené
  chování autorizace, aniž by došlo k vystavení tokenů v protokolech.

Výsledky Java a Inspector v místním prostředí se vztahují pouze na místní ukázku; ne
prokazují chování nasazení v Azure. Ověřte prostředky Azure, směrování, zásady,
důvěryhodnost poskytovatele a náklady na nasazení podle vlastního nakonfigurovaného nasazení.

## Kontrola a další krok

Pokud brána ověří token, může backend vynechat vlastní kontroly cílové skupiny a
oprávnění? Ne. Ověřujte autorizaci na obou hranicích.
Tento dodatek je návrhové cvičení, nikoli návod k nasazení. Vraťte se do
[rejstříku pokročilých témat](../README.md) a vyberte jiné téma fáze 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->