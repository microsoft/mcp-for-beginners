# Autorizácia Microsoft Entra ID a MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
V lokálnych cvičeniach v Pythone sa používa Python **3.13.17**, `mcp` **2.3.0**, a
`azure-identity` **1.27.0**. Chránený
[príklad v Jave](../mcp-oauth2-demo/README.md) používa Javu **25.0.5.1+2**,
Spring AI **2.1.0**, a MCP Java SDK **2.2.0**.

**3. fáza · stredne pokročilí · odhadovaný čas 60–120 minút**, bez započítania nastavenia,
sťahovania a zriaďovania cloudových zdrojov. Najskôr dokončite [Modul 02 – zabezpečenie](../../02-Security/README.md),
[jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md),
a [lokálnu lekciu o OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID je poskytovateľ identity. Vydáva tokeny, ktoré môže samostatne
nakonfigurovaný server MCP overiť; samotná registrácia aplikácie
chráni koncový bod.

Nižšie uvedený postup používa tieto pojmy:

| Pojem | Význam |
| --- | --- |
| Vydavateľ | Autorizačný server, ktorý vydal token |
| Cieľová skupina | Prostriedok, pre ktorý je token určený |
| Rozsah alebo rola | Oprávnenie požadované alebo udelené na vykonanie operácie |
| JWT | Webový token JSON obsahujúci podpísané deklarácie, napríklad vydavateľa a cieľovú skupinu |
| OIDC | OpenID Connect, vrstva identity postavená na OAuth |
| SSRF | Falšovanie požiadaviek na strane servera, pri ktorom je server prinútený načítať nežiaduce cieľové umiestnenie |
| PKCE | Proof Key for Code Exchange, ktorý viaže autorizačný kód na klienta, ktorý si ho vyžiadal |
| CIMD | Dokumenty metadát ID klienta, spôsob zverejňovania informácií o registrácii klienta |
| DCR | Dynamická registrácia klienta, zastaraný mechanizmus registrácie v aktuálnej špecifikácii MCP |

## Ciele vzdelávania

- Rozlišovať verejných a dôverných klientov OAuth od serverov MCP.
- Naplánovať registrácie Entra pre vzdialený prostriedok MCP.
- Pri každej operácii overovať cieľovú skupinu, vydavateľa, rozsahy a roly aplikácie.
- Oddeľovať autorizáciu MCP od poverení pre nadväzujúce služby Foundry.
- Pred nasadením závislým od poverení otestovať hranice lokálnej autorizácie.

## Roly a postup

Server MCP je chránený prostriedok. Klient MCP získa prístupový token
pre tento prostriedok. Entra ID je externý poskytovateľ identity a
autorizácie; model nie je žiadnou z týchto súčastí.

Desktopová alebo webová aplikácia je zvyčajne **verejný klient**, bez ohľadu na to, či je jej
server MCP lokálny alebo vzdialený. Nemôže bezpečne uchovávať tajný kľúč klienta.
Démon s chránenými povereniami je **dôverný klient**. Samotné
umiestnenie servera neurčuje typ klienta.

Pre interaktívneho klienta HTTP:

1. Prečítajte si výzvu servera 401 a metadáta chráneného prostriedku podľa RFC 9728.
2. Objavte vybraný autorizačný server pomocou overených metadát OAuth/a OIDC.
3. Použite vopred zaregistrovaného klienta alebo CIMD, ak ich poskytovateľ podporuje.
4. Vyžiadajte si autorizačný kód s PKCE S256, ochranou stavu a
   RFC 8707 `resource` indikátorom pre tento prostriedok MCP.
5. Pred výmenou kódu porovnajte každú prítomnú hodnotu odpovede na autorizáciu
   `iss` presne so zaznamenaným vydavateľom. Ak metadáta uvádzajú podporu vydavateľa, odmietnite aj chýbajúcu hodnotu
   a odmietnite aj chýbajúci `iss` indikátor.
6. V požiadavke na token uveďte rovnaký indikátor prostriedku.
7. Pri každej požiadavke HTTP na MCP odošlite prístupový token viazaný na cieľovú skupinu.

Pred porovnaním nenormalizujte vydavateľa v odpovedi na autorizáciu.
Ukladajte poverenia pod autorizačným serverom, ktorý ich vydal, nie iba pod
zobrazovaným názvom servera. DCR je zastarané; ak ho zachovávate z dôvodov kompatibility,
použite správnu `application_type` registráciu viazanú na vydavateľa.

Registrácie aplikácií Entra a podporované parametre tokenov závisia od vášho
nájomníka a zvoleného postupu. Overte integráciu podľa aktuálnych pokynov
pre Entra a MCP; netvrďte, že implementácia vyhovuje protokolu, len preto, že funguje
všeobecný nosný token OAuth.

## Vzdialený prostriedok konfigurujte zámerne

Zaregistrujte aplikáciu prostriedku a sprístupnite úzko vymedzené delegované
oprávnenia a/alebo roly aplikácie. Klienta zaregistrujte samostatne ako
príslušný verejný/alebo dôverný typ a zadajte presné URI presmerovania. Použite
dôveryhodného vydavateľa špecifického pre nájomníka, pokiaľ ste výslovne neimplementovali a
neotestovali politiku dôveryhodnosti pre viacerých nájomníkov.

Server prostriedku musí overiť podpis JWT pomocou dôveryhodných kľúčov vydavateľa,
vydavateľa, očakávanú cieľovú skupinu, časové deklarácie a rozsahy alebo roly
požadované pre každý nástroj. Prijatie ľubovoľného tokenu od známeho nájomníka
nestačí. Kľúče ukladajte do vyrovnávacej pamäte bezpečne a podporujte ich rotáciu; pri zlyhaní načítania metadát
nevypínajte overovanie podpisu ani platnosti tokenu.

Zverejnite správne metadáta chráneného prostriedku a užitočnú výzvu prostredníctvom
svojej aplikácie MCP alebo brány. Samotná registrácia aplikácie Entra
nezverejňuje metadáta podľa RFC 9728 pre váš koncový bod MCP.

## Ovládacie prvky prenosu a aplikácie

Vzdialené koncové body poskytujte cez HTTPS. Pri lokálnom HTTP sa viažte na `127.0.0.1` a
overujte hlavičky Host a Origin podľa výslovného zoznamu povolených hodnôt, aby ste zmiernili útoky pomocou opätovného naviazania DNS. Načítavanie metadát OAuth
považujte za hranicu SSRF, vrátane/metadát CIMD a kontrol
presmerovaní a opätovného rozlíšenia DNS.

Neposielajte prichádzajúci token Foundry ani Graph ďalej do MCP a neposielajte
token MCP bez zmeny ďalej nadväzujúcemu prostriedku. Získajte samostatné autorizované
poverenie pre nadväzujúcu službu. Ak fungujete ako proxy OAuth, pred tokom smerom k poskytovateľovi
vynúťte súhlas používateľa pre každého klienta; existujúci súhlasový súbor cookie poskytovateľa nestačí.

MCP je bezstavový: metadáta klienta nie sú identitou. Keď aplikácia uchováva
stav medzi požiadavkami, viažte prístup na overeného volajúceho a pri každom použití znova skontrolujte
autorizáciu. Kontrolný zoznam zabezpečenia v 5. fáze [zabezpečenia](../mcp-security/README.md)
sa podrobnejšie venuje identifikátorom a požiadavkám s viacerými výmenami.

## Precvičte si hranice autorizácie

Použite [pozdrav MCP chránený protokolom OAuth](../mcp-oauth2-demo/README.md) a naučte sa pracovať s metadátami,
tokenmi viazanými na prostriedok, vynucovaním/vydavateľa a cieľovej skupiny a modernými volaniami nástrojov.
Autorizačný server spustený v tom istom procese je lokálny testovací nástroj pre komunikáciu medzi strojmi,
**nie Microsoft Entra ID**, a neimplementuje PKCE v prehliadači ani CIMD.

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
používa `DefaultAzureCredential` na samostatné cloudové pripojenie a
oficiálneho moderného klienta MCP pre lokálny podproces. Jeho testy simulujú Foundry
a overujú hranice schvaľovania a čistenia bez poverení.

Lokálne cvičenie nepokrýva živé prihlásenie do Entra, súhlas nájomníka, zisťovanie externého
autorizačného servera ani nasadenie v Azure. Na to sú potrebné
nakonfigurovaný nájomník a prostriedky. Tieto testy dokončite skôr, než budete
nasadenie označovať za zabezpečené pomocou Entra ID.

## Cvičenie

Zdokumentujte zamýšľaného vydavateľa, URI prostriedku MCP,/cieľovú skupinu, delegované rozsahy alebo
roly aplikácie, URI presmerovania a typ klienta. Otestujte nesprávneho vydavateľa, nesprávnu
cieľovú skupinu, expirovaný token, chýbajúci rozsah, zmenené metadáta a zamietnutý súhlas.
Nikdy nevkladajte skutočné tokeny do zdrojového kódu, poznámkových blokov, testovacích prípravkov ani textu hlásenia.

Pri lokálnej kontrole sa vráťte k `mvn clean verify` príkazu
v ukážke OAuth. Jej testy by sa mali skončiť stavom `BUILD SUCCESS` a demonštrovať autorizáciu viazanú na prostriedok
bez nájomníka Entra. Ak lokálna kontrola zlyhá, pred pokračovaním si pozrite chybu
Maven a postupy riešenia problémov v lekcii o OAuth.

## Overte si porozumenie

Udeľuje platný token z vášho nájomníka automaticky oprávnenie na použitie každého nástroja MCP?
Nie. Server musí tiež overiť zamýšľanú cieľovú skupinu a skontrolovať rozsahy
alebo roly požadované pre každú operáciu. Lokálne cvičenie neoveruje
živé nasadenie Entra.

## Referencie

- [Autorizácia MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Najlepšie postupy zabezpečenia MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platforma Microsoft Identity](https://learn.microsoft.com/entra/identity-platform/)
- [Overovanie Entra vo Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Čo ďalej

**Predchádzajúce:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Ďalej:** [testovanie implementácií MCP](../../03-GettingStarted/08-testing/README.md),
a potom nasadenie.
Vráťte sa k [integrácii agenta Foundry](../mcp-foundry-agent-integration/README.md)
v 5. fáze.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->