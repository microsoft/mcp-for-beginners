# Zabezpečenie a viacnájomnosť

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Prečítajte si aktuálne [požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [osvedčené postupy zabezpečenia](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
spolu so [spustiteľnou aplikáciou](../solution/README.md).
Vyhraďte si 45 až 90 minút, bez započítania nastavenia a sťahovania. Najprv si prečítajte
[laboratórium architektúry](../01-Architecture/README.md) ; živá kontrola izolácie
vyžaduje aj vyhradenú databázu z [laboratória 04](../04-Database/README.md).

## Ciele vzdelávania

- Implementovať a overiť RLS na zabezpečenie izolácie údajov medzi nájomníkmi.
- Navrhnúť autentifikáciu a autorizáciu pomocou Microsoft Entra ID.
- Nakonfigurovať protokolovanie auditu s primeranou ochranou údajov.
- Uplatňovať hĺbkovú obranu v aplikácii aj databáze.
- Overovať kontroly systematickými testami.
- Monitorovať bezpečnostné udalosti a stanoviť postup reakcie.

## Vymedzenie hranice dôvery

Dodaná aplikácia používa výhradne **stdio**. Dôveryhodný miestny operátor poskytuje
`DATABASE_URL` a `ALLOWED_STORES`. Argumenty nástrojov, odpovede na vyžiadanie,
metadáta klienta a načítaný text o produktoch sú nedôveryhodné. Nič z toho nemôže pridať obchod
do zoznamu povolených obchodov hlavného používateľa. Pre každú miestnu hranicu zabezpečenia použite samostatný proces a obmedzené prihlasovacie údaje
databázy.

`Principal.authorize` sa vykonáva pri každej operácii nástroja pred prístupom k databázovému/poskytovateľovi
. MRTR získa iba chýbajúcu voľbu obchodu; nikdy neudeľuje prístup.
Volajúci môže odoslať ľubovoľnú odpoveď na vyžiadanie, preto sa autorizácia vykoná
znova po výbere. Žiadne predchádzajúce volanie nástroja, odpoveď na zisťovanie, pripojenie
ani nepriehľadný stav pokračovania nie sú dôkazom identity.

## Vrstvenie databázových kontrol

Skontrolujte [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) a
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Použite prihlasovacie konto pre beh aplikácie, ktoré nie je vlastníkom ani superpoužívateľom a nededí oprávnenia z `mcp_reader`,
   nemá `BYPASSRLS`a nemá oprávnenie zapisovať ani vytvárať schému.
1. Zapnite RLS a vynúťte ju na každej tabuľke vlastnenej nájomníkom vrátane vložených vektorov
   a položiek riadkov. Zložené cudzie kľúče zahŕňajú kľúč nájomníka.
1. Použite politiky SELECT s bezpečným zamietnutím pri chýbajúcom/nastavení prázdneho obchodu.
1. Pred nastavením kontextu otvorte transakciu iba na čítanie pomocou
   `set_config('app.store_id', $1, true)`.
1. Každú hodnotu dotazu odovzdávajte ako parameter. Sprístupnite pomenované operácie, nie SQL od volajúceho ani ľubovoľné identifikátory
   tabuliek/a stĺpcov.
1. Obmedzte časový rozsah, počet výsledkov, veľkosť fondu pripojení aj čas vykonávania.

Vlastné nastavenie PostgreSQL **nie je mechanizmom autentifikácie**. Každý držiteľ
prihlasovacích údajov databázy ho môže nastaviť. Aplikácia musí uchovávať svoje
prihlasovacie údaje databázy v tajnosti, odmietať neoprávnené obchody a nesprístupňovať ľubovoľnú
trasu SQL. Na lepšiu ochranu pred napadnutou aplikáciou použite
samostatné prihlasovacie údaje nájomníkov,/databázy alebo mapovanie identity vynucované databázou.

`FORCE ROW LEVEL SECURITY` neobmedzuje superpoužívateľov ani `BYPASSRLS` roly.
Zriaďovanie a prijímanie údajov používajú samostatné oprávnenia operátora. Nikdy nevkladajte tieto
prihlasovacie údaje do konfigurácie hostiteľa MCP. Ukážka číta iba syntetické mená zákazníkov; pridanie osobných údajov si vyžaduje klasifikáciu údajov
a kontrolu ich uchovávania.

## Návrh hranice autorizácie pre vzdialené HTTP

Miestna identita hlavného používateľa nestačí pre Azure Container Apps ani zdieľaný HTTP
server. OAuth deleguje prístup pomocou tokenov; **vydavateľ** vytvára token a
jeho **publikum** určuje zamýšľaného príjemcu. Proof Key for Code
Exchange (PKCE) naviaže autorizačný kód na klienta, ktorý oň požiadal.
Falšovanie požiadaviek medzi lokalitami (CSRF) oklamáva prehliadač, aby vykonal neželanú požiadavku;
falšovanie požiadaviek na strane servera (SSRF) oklamáva server, aby načítal neželaný
cieľ. Opätovné naviazanie DNS mení výsledky prekladu názvov a presmeruje
požiadavku na neplánovanú adresu. Transport Layer Security (TLS) chráni
sieťovú komunikáciu. Pred sprístupnením koncového bodu dokončite tieto kontroly:

| Oblasť | Požadovaný návrh |
| --- | --- |
| Zisťovanie chráneného prostriedku | Zverejnite metadáta RFC 9728 a užitočnú `WWW-Authenticate` výzvu; klienti zisťujú metadáta dôveryhodného autorizačného servera cez zisťovanie RFC 8414 alebo OpenID Connect. |
| Tok autorizačného kódu | Použite OAuth 2.1, PKCE so S256, presnú zhodu URI presmerovania, ochranu pred CSRF a krátkodobý stav použiteľný iba raz. |
| Indikátory prostriedku | Zahrňte RFC 8707 `resource` do autorizačných aj tokenových požiadaviek a uveďte v nich kanonické URI servera MCP. |
| Overovanie tokenov | Pri každej požiadavke overte podpis,/algoritmus, dôveryhodného vydavateľa, publikum servera MCP, platnosť/časové obmedzenia a rozsahy oprávnení pre danú operáciu; overenú identitu namapujte na obchody na strane servera. |
| Overovanie odpovede vydavateľa | Uložte očakávaného overeného vydavateľa spolu s požiadavkou PKCE. Porovnajte každú prítomnú hodnotu `iss` presne, aj v chybových odpovediach, ešte pred odoslaním kódu na koncový bod tokenu. Ak chýba `iss` a metadáta ju uvádzajú `authorization_response_iss_parameter_supported=true`, odmietnite požiadavku; ak nie je uvedená a chýba, špecifikácia povoľuje pokračovať. Reťazec vydavateľa nenormalizujte. |
| Registrácia klienta | Uprednostnite dokumenty metadát klienta (CIMD) alebo predbežnú registráciu, ak je podporovaná. Dynamická registrácia klienta je zastaraná a nie je predvolenou voľbou novej ukážky. Na načítané metadáta sa pozerajte ako na nedôveryhodné a chráňte sa pred SSRF aj opätovným naviazaním DNS. |
| Následné prihlasovacie údaje | Nikdy nepreposielajte prístupový token klienta MCP do PostgreSQL ani Foundry. Získajte samostatný token pre následnú službu s primeraným rozsahom oprávnení/prihlasovacie údaje. |
| Hranica siete | Používajte TLS, overujte Host a Origin voči výslovným zoznamom povolených hodnôt, odmietajte neplatné originy, chráňte preklad DNS a miestne listenery viažte iba na loopback. Chýbajúci Origin nie je autentifikáciou. |
| Súhlas a rozsah oprávnení | Žiadajte iba nevyhnutné oprávnenia a zvýšenie úrovne vyžadujte len pre aktuálnu operáciu. Proxy potrebuje pred autorizáciou tretej strany súhlas používateľa pre každého klienta. |

Používajte aktuálnu bezstavovú podporu Streamable HTTP v SDK a klientov
aktuálneho protokolu. Nespracované HTTP požiadavky vyžadujú zodpovedajúce smerovacie hlavičky (`Mcp-Method`,
a `Mcp-Name` pre pomenované operácie), metadáta verzie a hlavičku Authorization
pri každej požiadavke. Nezavádzajte späť nadviazanie spojenia, ID relácie, zastaraný koncový bod SSE
ani trvalé `logging/setLevel` nastavenie.

Táto lekcia opisuje vzdialenú hranicu; aplikácia neobsahuje overovač tokenov
ani cloudový koncový bod. V skutočnom nasadení otestujte interoperabilitu autorizačného servera, brány a Entra
vrátane negatívnych testov.

## Audit a overovanie

Uchovávajte auditné udalosti operátora týkajúce sa zamietnutia autorizácie, výsledku nástroja, trvania
a nekritického identifikátora korelácie. Obmedzte prístup k záznamom aj dobu ich uchovávania.
Nezaznamenávajte nosné tokeny, pripájacie reťazce, úplné argumenty, produktové
vložené vektory ani údaje zákazníkov. Záznam je dôkazom pri vyšetrovaní,
nie dôkazom, že PostgreSQL zamietol prístup.

Spustite [offline testy](../solution/README.md#run-without-external-services)
zamietnutých obchodov a zrušenia MRTR. Spustite
[test živej databázy](../solution/README.md#verify-real-postgresql-isolation)
na overenie skutočnej RLS, opätovného použitia fondu, vrátenia zmien a oprávnení iba na čítanie. Falošné objekty testujú iba zmluvu aplikácie; testy analýzy SQL overujú iba syntax.
Falošné objekty testujú iba zmluvu aplikácie; testy analýzy SQL overujú iba syntax.

## Precvičte si

Vytvorte tabuľku hrozieb, ktorá zahŕňa nedôveryhodného volajúceho nástroja, napadnutého hostiteľa, škodlivý
opis produktu, uniknuté prihlasovacie údaje databázy a nesprávne pridelenú rolu operátora.
Pri každej hrozbe určite prevenciu, detekciu, zvyškové riziko a zodpovednú osobu.

Pri vzdialenej autorizácii pridajte plány negatívnych testov pre nesprávne publikum, uplynutý
token, nesprávneho vydavateľa, prítomnú, ale nezhodnú hodnotu `iss`, chýbajúcu inzerovanú hodnotu `iss`,
nedôveryhodný Origin, odvolaný prístup k obchodu a opätovné použitie identifikátora naprieč nájomníkmi. Zaznamenajte
očakávané zlyhanie protokolu HTTP/a potvrďte, že nedošlo k volaniu následnej služby.

Skontrolujte tabuľku hrozieb: únik prihlasovacích údajov databázy používanej za behu predstavuje zvyškové
riziko, pretože samotné nastavenie databázy neautentifikuje obchod. Zamietnuté
volanie nástroja nesmie dosiahnuť úložisko ani poskytovateľa.

Pri incidente obmedzte prístup, uchovajte sanitizované dôkazy, zneplatnite dotknuté
prihlasovacie údaje/a identifikátory podľa schváleného postupu, overte hranice nájomníkov
a postupujte podľa pravidiel [zabezpečenia](../../SECURITY.md). Nezverejňujte
verejne podrobnosti o neoznámených zraniteľnostiach.

## Čo ste sa naučili

Autentifikácia určuje, kto volá; autorizácia obmedzuje operácie;
RLS poskytuje ďalšiu databázovú kontrolu.
[Predchádzajúce: architektúra](../01-Architecture/README.md) |
[Nasledujúce: nastavenie prostredia](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->