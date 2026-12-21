# Zabezpečte pokročilou aplikaci MCP

Tato lekce je zaměřena na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Příklady v Pythonu používají **3.13.17** a `mcp` **2.3.0**. Zabezpečená ukázka v Javě
používá Javu **25.0.5.1+2**, Spring AI **2.1.0**, a MCP Java SDK **2.2.0**.
Viz [uzamčené verze balíčků Pythonu](../../../../05-AdvancedTopics/requirements.txt) a
[ukázka OAuth](../mcp-oauth2-demo/README.md) pro úplné nastavení.

**Fáze 5 · Pokročilá · Odhadovaná doba 60–120 minut**, bez započtení nastavení, stahování,
a zřizování cloudu. Nejprve dokončete [zabezpečení modulu 02](../../02-Security/README.md),
[jednoduché ověřování](../../03-GettingStarted/11-simple-auth/README.md),
a [OAuth](../mcp-oauth2-demo/README.md) a
[Entra ID](../mcp-security-entra/README.md) lekce ve fázi 3.

Rozhodnutí o autorizaci zjišťuje, zda ověřený volající může provést
operaci. Souhlas zaznamenává svolení osoby; nenahrazuje
kontrolu autorizace na straně serveru. Falšování požadavků na straně serveru (SSRF) nastává
když útočník přiměje server načíst nezamýšlený síťový cíl.
Falšování požadavků mezi weby (CSRF) oklamává prohlížeč, aby odeslal nežádoucí
požadavek s použitím stávajících přihlašovacích údajů uživatele.
Požadavek s několika koly komunikace (MRTR) umožňuje serveru vyžádat si vstup, než klient
operaci zopakuje s odpovědí.

## Cíle učení

- Oddělte autentizaci, autorizaci, souhlas a bezpečnost modelu.
- Uplatněte aktuální požadavky na zjišťování OAuth a tokeny vázané na prostředek.
- Zabraňte chování zmateného zástupce, předávání tokenů, SSRF a zneužití handle.
- Omezte spouštění nástrojů a s pokyny získanými z externích zdrojů zacházejte jako s nedůvěryhodnými daty.
- Naplánujte provozní monitorování a kontroly dodavatelského řetězce, aniž byste nadhodnocovali pokrytí.

## Určete hranice důvěry

Hostitel MCP obsahuje klientské komponenty, které komunikují se servery. Model může
navrhnout volání nástroje, ale za zásady nadále odpovídají hostitel a server.
Popisy nástrojů, prompty a anotace výstupu nejsou autorizací.
Ověřte volajícího, zkontrolujte oprávnění k operaci a ověřte její
argumenty, získejte požadovaný souhlas a teprve poté ji proveďte.

U stdio hostitel spustí místní proces a předá přihlašovací údaje prostřednictvím
jeho prostředí nebo mechanismu pro tajné údaje. Toky OAuth přes HTTP nejsou
mechanismem ověřování stdio. Místní proces stále potřebuje izolaci souborového systému,
minimální oprávnění a prověřenou konfiguraci spuštění.

## Kontrolní seznam autorizace HTTP

Používejte normativní
[specifikaci autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
spolu s
[osvědčenými bezpečnostními postupy](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Hranice | Požadované chování implementace |
| --- | --- |
| Zjišťování prostředku | Metadata RFC 9728 a veřejná výzva 401 |
| Zjišťování vydavatele | Ověřit RFC 8414/metadata vydavatele OpenID Connect |
| Tok v prohlížeči | PKCE S256, state a přesné registrované URI pro přesměrování |
| Cílování tokenu | RFC 8707 `resource` pro kanonický prostředek MCP |
| Odpověď autorizace | Navázat na očekávaného vydavatele; ověřit přítomnost `iss` |
| Inzerovaná `iss` podpora | Odmítnout chybějící `iss` pokud je podpora inzerována |
| Ověření tokenu | Podpis, vydavatel, příjemce, platnost, obory nebo role |
| Ukládání přihlašovacích údajů | Izolovat přihlašovací údaje podle vydavatele autorizačního serveru |
| Registrace klienta | CIMD nebo předběžná registrace; DCR je zastaralé |

U interaktivních klientů používejte tok autorizačního kódu s PKCE S256. Odešlete
RFC 8707 `resource` v požadavcích na autorizaci i token. Zaznamenejte
očekávaného vydavatele spolu s transakcí PKCE a porovnejte jakoukoli přítomnou hodnotu v odpovědi
`iss` přesným porovnáním řetězců před uplatněním kódu. Pokud metadata nastavují
`authorization_response_iss_parameter_supported: true`, odmítněte chybějící
`iss` také. Ověřujte token a oprávnění specifická pro danou operaci u každého
požadavku na prostředek, nejen během zjišťování.

Upřednostňujte dokumenty metadat ID klienta (CIMD) pokud jsou podporovány, nebo
předběžnou registraci. Po změně vydavatele znovu nepoužívejte přihlašovací údaje klienta.

CIMD nezajišťuje bezpečnost libovolných metadat HTTPS. Omezte velikost a dobu stahování,
ověřujte přesměrování, překládejte a znovu ověřujte cílové adresy a blokujte
cíle v privátních, loopbackových a link-local adresních rozsazích i cíle metadat cloudových služeb, pokud nejsou výslovně
povoleny samostatnými zásadami pro místní vývoj. Stejnou ochranu proti SSRF uplatňujte na metadata zdrojů, metadata vydavatele a načítání URL iniciované nástroji.
opatření proti SSRF uplatňujte také na metadata zdrojů, metadata vydavatele a načítání URL iniciované nástroji.

Veřejní klienti nemohou uchovávat tajný klíč klienta. Důvěrní klienti musí chránit
své přihlašovací údaje, nejlépe prostřednictvím spravované identity nebo zabezpečeného úložiště přihlašovacích
údajů. Nepovažujte schopnost modelu zopakovat tajný údaj za ověření.

## Žádné předávání tokenů

Server MCP musí odmítat tokeny, které nebyly vydány pro publikum jeho vlastního prostředku.
Nepřijímejte token určený pro Microsoft Graph nebo Foundry a nepřeposílejte jej
beze změny. Získejte samostatný přihlašovací údaj pro navazující službu prostřednictvím výslovně
schválené výměny, delegovaného toku nebo identity úlohy. Vynucujte jak
autorizaci operace MCP, tak autorizaci navazujícího rozhraní API.

Při vystupování jako proxy OAuth si vyžádejte **souhlas pro každého klienta před** zahájením
nadřazeného toku. Souhlas svažte s uživatelem, ID klienta, rozsahy oprávnění a přesnou
URI pro přesměrování. Stávající souhlasový soubor cookie poskytovatele upstreamu neopravňuje
nově registrovaného klienta MCP. Používejte ochranu proti CSRF, jednorázový stav, zabezpečené
cookies a ochranu před vložením do rámce pro souhlas v prohlížeči.

## Bezstavovost neznamená, že systém nevyžaduje povolení

V současném jádře neexistuje žádná protokolová relace ani inicializační handshake.
Každý požadavek obsahuje verzi a schopnosti v `_meta`; směrování HTTP používá
`Mcp-Method` a `Mcp-Name` v případě potřeby. Tato pole jsou nedůvěryhodná metadata,
nikoli identitu. Nikdy neautorizujte podle názvu klienta, ID připojení ani zapamatované
relace.

Tento [příklad kontextu](../../../../05-AdvancedTopics/samples/advanced_server.py) ukazuje explicitní
identifikátory vydané serverem s dobou platnosti, možností odvolání a kontrolami vlastnictví. Jejich vazba na uživatele operačního systému
platí pouze pro místní stdio. Vzdálený server musí identifikátory vázat na
ověřený subjekt a při každém použití znovu ověřit oprávnění vůči sdílenému úložišti. Samotná odolnost proti uhodnutí
není autorizací.

MRTR `requestState` je při vrácení klientem pod kontrolou útočníka.
Chraňte stav ovlivňující obchodní logiku vazbou na integritu, subjekt, operaci,
parametr a dobu platnosti. U jednorázových akcí přidejte vynucování použití pouze jednou na straně serveru.
Nevykládejte vyžádání údajů ve formuláři jako náhradu za
ověření identity nebo schválení vedlejšího účinku.

## Ovládací prvky místní dopravy

Tento [testovací HTTP server](../../../../05-AdvancedTopics/samples/http_server.py) naslouchá na `127.0.0.1`
a umožňuje explicitní seznamy povolených hodnot Host a Origin. Zpřístupňuje pouze aritmetiku
a **není** zabezpečeným produkčním koncovým bodem. Kontroly loopbacku a Originu
omezují DNS rebinding; nenahrazují ověřování.

Použijte [uvítání OAuth](../mcp-oauth2-demo/README.md) pro chráněný místní
tok komunikace mezi stroji. Jeho testy ověřují skutečné vydávání tokenů a odmítnutí nesprávného
zdroje, kontroly vydavatele a cílové skupiny a volání nástrojů oficiálního SDK.
Nejde o produkční autorizační server ani o implementaci přihlašování v prohlížeči.

## Bezpečnost modelů a nástrojů

Považujte úryvky z vyhledávání, dokumenty, výstupy nástrojů a argumenty agentů za
nedůvěryhodná data. Oddělujte instrukce, zachovávejte původ, povolujte pouze
nástroje a cíle a vyžadujte výslovné schválení citlivých akcí.
Omezte velikost vstupu i výstupu, souběžnost, dobu provádění a náklady poskytovatele.
Používejte izolaci procesů/kontejnerů pro spustitelné úlohy; nevystavujte neomezený
shell ani nástroj pro zápis do souborů bez omezení jako příklad pro začátečníky.

Microsoft Prompt Shields a Azure AI Content Safety mohou přidat signály pro detekci
signály; nejsou ochranou proti prompt injection ani autorizační hranicí.
hranici. Otestujte falešně pozitivní a falešně negativní výsledky, výpadky a požadavky na uchovávání dat, než je zapnete.
Netvrdíme zde, že je nasazena integrace Content Safety v
reálném provozu.

## Monitorování a dodavatelský řetězec

Zapisujte protokoly stdio do stderr a pro nasazení používejte OpenTelemetry nebo svůj schválený telemetrický
pipeline. Odstraňujte tokeny, klíče API v řetězcích dotazů, osobní
obsah a nezpracované výjimky poskytovatelů. Zaznamenávejte názvy operací, bezpečné stavové
kódy, doby trvání, identifikátory korelace a rozhodnutí o zásadách. Omezte
přístup k telemetrii a pečlivě nastavte dobu uchovávání.

Připínejte závislosti, kontrolujte upstreamová vydání a spouštějte nativní skenování závislostí,
a uchovávejte testované zamykací soubory, pokud je ekosystém používá. Úspěšný jednotkový test
neprokazuje rozsah pokrytí skenováním závislostí. Prověřujte nahlášená
bezpečnostní zjištění prostřednictvím soukromého bezpečnostního procesu repozitáře.

## Cvičení a důkazy

Z `05-AdvancedTopics`, spusťte:

```powershell
python -m pytest tests -q
```

Prověřte cílené testy nesprávného vlastníka/vypršených handle, neplatného Host a
Origin, chyb verzí protokolu, selhání poskytovatele a výslovného schválení Foundry. Spusťte samostatné testy ukázkové aplikace Java z jejího adresáře podle dokumentace.
Spusťte samostatné testy ukázkové aplikace Java z jejího adresáře podle dokumentace.
Jde o kontroly chování, nikoli o penetrační test nebo bezpečnostní prověrku.
Tyto kontroly neprověřují živé prostředí Entra, externí OAuth, nasazení Azure ani
volání bezpečnostní služby; ta vyžadují nakonfigurované prostředky a přihlašovací údaje.

## Kontrola a rekapitulace

Stačí k volání tohoto prostředku MCP token OAuth určený pro jiné API? Ne.
Ověřte cílovou skupinu tokenu a oprávnění pro každou operaci.
Metadata zjišťování a identifikátor poskytnutý klientem nejsou důkazem identity.

## Co dál

**Předchozí:** [škálování](../mcp-scaling/README.md) ·
**Následující:** [vyhledávání na webu](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->