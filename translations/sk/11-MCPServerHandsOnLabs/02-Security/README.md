# Bezpečnosť a viacnásobná nájomnosť

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľne Inspector **2.18.0**.
Prečítajte si aktuálne [požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [odporúčané bezpečnostné postupy](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
spolu so [spustiteľnou aplikáciou](../solution/README.md).
Vyhraďte si 45 až 90 minút bez času na nastavenie a sťahovanie. Najprv si prečítajte
[laboratórne cvičenie o architektúre](../01-Architecture/README.md) ; kontrola izolácie
v živom prostredí vyžaduje aj vyhradenú databázu z [laboratórneho cvičenia 04](../04-Database/README.md).

## Vzdelávacie ciele

- Implementovať a overiť RLS na izoláciu údajov medzi nájomníkmi.
- Navrhnúť autentifikáciu a autorizáciu pomocou Microsoft Entra ID.
- Nakonfigurovať auditné protokolovanie s primeranou ochranou údajov.
- Uplatniť viacvrstvovú ochranu v aplikácii aj databáze.
- Overiť ochranné opatrenia systematickými testami.
- Monitorovať bezpečnostné udalosti a definovať postup reakcie.

## Stanovte hranicu dôvery

Dodaná aplikácia používa **iba stdio**. Jej dôveryhodný lokálny operátor poskytuje
`DATABASE_URL` a `ALLOWED_STORES`. Argumenty nástrojov, odpovede na vyžiadanie údajov,
metadáta klienta a získaný text o produktoch nie sú dôveryhodné. Žiadny z nich nemôže pridať predajňu
do zoznamu povolených predajní subjektu. Pre každú lokálnu bezpečnostnú hranicu použite samostatný proces a obmedzený databázový
prihlasovací údaj.

`Principal.authorize` sa vykonáva pri každej operácii nástroja pred prístupom k databáze/poskytovateľovi
. MRTR iba získa chýbajúci výber predajne; nikdy neudeľuje prístup.
Volajúci môže odoslať ľubovoľnú odpoveď na vyžiadanie údajov, preto sa autorizácia vykonáva
znova po výbere. Žiadne predchádzajúce volanie nástroja, odpoveď na zisťovanie, spojenie
ani nepriehľadný stav pokračovania nie sú dôkazom identity.

## Vrstvite databázové ochranné opatrenia

Preštudujte si [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) a
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Použite prihlasovací účet aplikácie, ktorý nie je vlastníkom ani superpoužívateľom, dedí `mcp_reader`,
   nemá `BYPASSRLS`a nemá oprávnenie zapisovať ani vytvárať schémy.
1. Zapnite a vynúťte RLS na každej tabuľke patriacej nájomníkovi vrátane embeddingov
   a položiek. Zložené cudzie kľúče obsahujú kľúč nájomníka.
1. Použite politiky SELECT, ktoré pri chýbajúcom/prázdnom nastavení predajne bezpečne odmietnu prístup.
1. Pred nastavením kontextu otvorte transakciu iba na čítanie pomocou
   `set_config('app.store_id', $1, true)`.
1. Každú hodnotu dotazu odovzdajte ako parameter. Sprístupnite pomenované operácie, nie SQL od volajúceho ani ľubovoľné
   identifikátory tabuliek/stĺpcov.
1. Obmedzte rozsah dátumov, počet výsledkov, veľkosť fondu pripojení a čas vykonávania.

Vlastné nastavenie PostgreSQL **nie je autentifikačný mechanizmus**. Každý držiteľ
databázových prihlasovacích údajov ho môže nastaviť. Aplikácia musí svoje
databázové prihlasovacie údaje uchovávať v tajnosti, odmietať neautorizované predajne a nesprístupňovať ľubovoľné
SQL rozhranie. Na silnejšiu ochranu pred kompromitovanou aplikáciou použite
samostatné prihlasovacie údaje pre nájomníkov/databázy alebo mapovanie identity vynucované databázou.

`FORCE ROW LEVEL SECURITY` neobmedzuje superpoužívateľov ani roly `BYPASSRLS` .
Zriaďovanie a ingestia používajú samostatné oprávnenia operátora. Tieto
prihlasovacie údaje nikdy neukladajte do konfigurácie hostiteľa MCP. Ukážka číta iba syntetické mená
zákazníkov; pridanie osobných údajov vyžaduje preskúmanie klasifikácie a uchovávania údajov.

## Navrhnite hranicu autorizácie pre vzdialený HTTP prístup

Lokálny subjekt nestačí pre Azure Container Apps ani pre zdieľaný HTTP
server. OAuth deleguje prístup pomocou tokenov; **vydavateľ** vytvorí token a
jeho **cieľová skupina** určuje zamýšľaného príjemcu. Proof Key for Code
Exchange (PKCE) viaže autorizačný kód ku klientovi, ktorý oň požiadal.
Cross-site request forgery (CSRF) prinúti prehliadač vykonať nechcenú požiadavku;
server-side request forgery (SSRF) prinúti server načítať nechcený
cieľ. DNS rebinding mení výsledky prekladu názvov, aby presmeroval
požiadavku na nechcenú adresu. Transport Layer Security (TLS) chráni
sieťovú prevádzku. Pred sprístupnením koncového bodu zaveďte tieto opatrenia:

| Oblasť | Požadovaný návrh |
| --- | --- |
| Zisťovanie chráneného zdroja | Zverejnite metadáta podľa RFC 9728 a užitočnú výzvu `WWW-Authenticate` ; klienti zisťujú dôveryhodné metadáta autorizačného servera pomocou RFC 8414 alebo zisťovania OpenID Connect. |
| Postup s autorizačným kódom | Použite OAuth 2.1, PKCE s S256, presnú zhodu URI presmerovania, ochranu proti CSRF a jednorazový krátkodobý stav. |
| Indikátory zdroja | Zahrňte `resource` podľa RFC 8707 do autorizačných aj tokenových požiadaviek a určte kanonické URI servera MCP. |
| Overovanie tokenov | Pri každej požiadavke overte podpis/algoritmus, dôveryhodného vydavateľa, cieľovú skupinu servera MCP, koniec platnosti/začiatok platnosti a rozsahy oprávnení špecifické pre operáciu; overenú identitu mapujte na predajne na strane servera. |
| Overenie odpovede vydavateľa | Pri požiadavke PKCE zaznamenajte overeného očakávaného vydavateľa. Každú prítomnú hodnotu `iss` presne porovnajte, aj pri chybových odpovediach, pred odoslaním kódu na tokenový koncový bod. Odmietnite chýbajúcu hodnotu `iss` ak metadáta uvádzajú `authorization_response_iss_parameter_supported=true`; ak ju neuvádzajú a hodnota chýba, špecifikácia umožňuje pokračovať. Reťazec vydavateľa nenormalizujte. |
| Registrácia klienta | Uprednostnite Client ID Metadata Documents (CIMD) alebo predbežnú registráciu, ak je podporovaná. Dynamic Client Registration je zastaraná a nie je predvolenou možnosťou novej ukážky. Získané metadáta považujte za nedôveryhodné a chráňte sa pred SSRF a DNS rebindingom. |
| Prihlasovacie údaje pre nadväzujúce služby | Prístupový token klienta MCP nikdy neposielajte ďalej do PostgreSQL ani Foundry. Získajte samostatný token/prihlasovací údaj s primeraným rozsahom oprávnení. |
| Sieťová hranica | Použite TLS, overujte Host a Origin voči explicitným zoznamom povolených hodnôt, odmietajte neplatné pôvody, chráňte preklad DNS a lokálne načúvacie rozhrania ponechajte na loopbacku. Chýbajúci Origin nie je autentifikácia. |
| Súhlas a rozsah oprávnení | Vyžadujte minimálne potrebné oprávnenia a zvyšujte ich iba pre aktuálnu operáciu. Proxy potrebuje pred autorizáciou treťou stranou súhlas používateľa pre každého klienta. |

Použite aktuálnu bezstavovú podporu Streamable HTTP v SDK a klientov
aktuálneho protokolu. Priame HTTP požiadavky vyžadujú zodpovedajúce smerovacie hlavičky (`Mcp-Method`,
a `Mcp-Name` pre pomenované operácie), metadáta verzie a Authorization pri
každej požiadavke. Nezavádzajte znova handshake, ID relácie, starší koncový bod SSE
ani trvalé nastavenie `logging/setLevel` .

Táto lekcia opisuje vzdialenú hranicu; aplikácia neobsahuje overovač
tokenov ani cloudový koncový bod. V skutočnom nasadení otestujte interoperabilitu autorizačného servera, brány a Entra
vrátane negatívnych testov.

## Audit a overovanie

Uchovávajte auditné záznamy operátora o zamietnutiach autorizácie, výsledku nástroja, trvaní
a necitlivom korelačnom identifikátore. Obmedzte prístup a dobu uchovávania.
Nezaznamenávajte bearer tokeny, reťazce pripojenia, úplné argumenty, produktové
embeddingy ani údaje zákazníkov. Záznam v logu je podkladom na vyšetrovanie,
nie dôkazom, že PostgreSQL zamietol prístup.

Spustite [offline testy](../solution/README.md#run-without-external-services)
pre zamietnuté predajne a zrušenie MRTR. Spustite
[test živej databázy](../solution/README.md#verify-real-postgresql-isolation)
na overenie skutočného RLS, opätovného použitia fondu pripojení, vrátenia transakcie a oprávnení iba na čítanie. Imitácie testujú iba
kontrakt aplikácie; testy parsovania SQL overujú iba syntax.

## Cvičenie

Vytvorte tabuľku hrozieb zahŕňajúcu nedôveryhodného volajúceho nástroja, kompromitovaného hostiteľa, škodlivý
opis produktu, uniknuté databázové prihlasovacie údaje a nesprávne pridelenú rolu operátora.
Pri každej určte prevenciu, detekciu, zvyškové riziko a zodpovednú osobu.

Pre vzdialenú autorizáciu pridajte plány negatívnych testov pre nesprávnu cieľovú skupinu, token s uplynutou
platnosťou, nesprávneho vydavateľa, prítomnú, ale nezhodnú hodnotu `iss`, chýbajúcu oznámenú hodnotu `iss`,
, nedôveryhodný Origin, odvolaný prístup k predajni a opätovné použitie handle medzi nájomníkmi. Zaznamenajte
očakávané zlyhanie HTTP/protokolu a potvrďte, že nedošlo k volaniu nadväzujúcej služby.

Skontrolujte tabuľku hrozieb: uniknuté databázové prihlasovacie údaje aplikácie predstavujú zvyškové
riziko, pretože samotné databázové nastavenie neautentifikuje predajňu. Zamietnuté
volanie nástroja by sa nemalo dostať k repozitáru ani poskytovateľovi.

Pri incidente obmedzte prístup, zachovajte očistené dôkazy, odvolajte dotknuté
prihlasovacie údaje/handle schváleným postupom, overte hranice medzi nájomníkmi
a postupujte podľa [bezpečnostných pravidiel](../../SECURITY.md)repozitára. Nezverejňujte
podrobnosti o doteraz nezverejnených zraniteľnostiach.

## Čo ste sa naučili

Autentifikácia určuje, kto volá; autorizácia obmedzuje operácie;
RLS poskytuje ďalšie databázové ochranné opatrenie.
[Predchádzajúce: architektúra](../01-Architecture/README.md) |
[Nasledujúce: nastavenie prostredia](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->