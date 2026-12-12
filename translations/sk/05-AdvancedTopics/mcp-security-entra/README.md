# Autorizácia Microsoft Entra ID a MCP

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Miestne cvičenia v Pythone používajú Python **3.13.17**, `mcp` **2.3.0**, a
`azure-identity` **1.27.0**. Chránený
[príklad v Jave](../mcp-oauth2-demo/README.md) používa Javu **25.0.5.1+2**,
Spring AI **2.1.0**, a MCP Java SDK **2.2.0**.

**Fáza 3 · Stredne pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez započítania nastavenia,
sťahovania a zriaďovania cloudových zdrojov. Najprv dokončite [Modul 02: zabezpečenie](../../02-Security/README.md),
[jednoduchú autentifikáciu](../../03-GettingStarted/11-simple-auth/README.md),
a [miestnu lekciu o OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID je poskytovateľ identity. Vydáva tokeny, ktoré môže samostatne
nakonfigurovaný server MCP overiť; samotná registrácia aplikácie
koncový bod nechráni.

V nasledujúcom postupe sa používajú tieto pojmy:

| Pojem | Význam |
| --- | --- |
| Vydavateľ | Autorizačný server, ktorý vydal token |
| Cieľová skupina | Prostriedok, pre ktorý je token určený |
| Rozsah alebo rola | Oprávnenie požadované alebo udelené na vykonanie operácie |
| JWT | Webový token JSON obsahujúci podpísané tvrdenia, napríklad vydavateľa a cieľovú skupinu |
| OIDC | OpenID Connect, vrstva identity postavená na OAuth |
| SSRF | Falšovanie požiadaviek na strane servera, pri ktorom je server prinútený načítať neželaný cieľ |
| PKCE | Dôkazový kľúč na výmenu kódu, ktorý spája autorizačný kód s klientom, ktorý oň požiadal |
| CIMD | Dokumenty metadát ID klienta, spôsob zverejňovania informácií o registrácii klienta |
| DCR | Dynamická registrácia klientov, zastaraný mechanizmus registrácie v aktuálnej špecifikácii MCP |

## Ciele vzdelávania

- Rozlišovať medzi verejnými a dôvernými klientmi OAuth a servermi MCP.
- Naplánovať registrácie Entra pre vzdialený prostriedok MCP.
- Pri každej operácii overovať cieľovú skupinu, vydavateľa, rozsahy a roly aplikácie.
- Oddeliť autorizáciu MCP od prihlasovacích údajov pre Foundry, ktoré sa používajú následne.
- Pred nasadením závislým od prihlasovacích údajov otestovať hranice miestnej autorizácie.

## Roly a postup

Server MCP je chránený prostriedok. Klient MCP získa prístupový token
pre tento prostriedok. Entra ID je externý poskytovateľ identity a
autorizácie; model nie je žiadnou z týchto súčastí.

Desktopová alebo prehliadačová aplikácia je zvyčajne **verejným klientom**, bez ohľadu na to, či je jej
server MCP miestny alebo vzdialený. Nemôže bezpečne uchovávať tajný kľúč klienta.
Démon s chránenými prihlasovacími údajmi je **dôverným klientom**. Samotné
umiestnenie servera neurčuje typ klienta.

Pre interaktívneho klienta HTTP:

1. Prečítajte si výzvu servera 401 a metadáta chráneného prostriedku podľa RFC 9728.
2. Zistite vybraný autorizačný server prostredníctvom overených metadát/OAuth/OIDC.
3. Použite vopred zaregistrovaného klienta alebo CIMD, ak ich poskytovateľ podporuje.
4. Vyžiadajte autorizačný kód s PKCE S256 a ochranou state, spolu s
   indikátorom podľa RFC 8707 `resource` pre tento prostriedok MCP.
5. Pred výmenou kódu porovnajte prípadnú hodnotu v odpovedi na autorizáciu
   `iss` presne so zaznamenaným vydavateľom. Ak metadáta uvádzajú podporu parametra vydavateľa,
   odmietnite aj chýbajúci parameter `iss` tiež.
6. V požiadavke na token uveďte rovnaký indikátor prostriedku.
7. Pri každej požiadavke HTTP MCP odošlite prístupový token viazaný na cieľovú skupinu.

Pred porovnaním nenormalizujte vydavateľa v odpovedi na autorizáciu.
Ukladajte prihlasovacie údaje podľa autorizačného servera, ktorý ich vydal, nie iba podľa
zobrazovaného názvu servera. DCR je zastarané; ak ho zachovávate z dôvodu kompatibility,
použite správnu `application_type` registráciu, ktorá je viazaná na vydavateľa.

Registrácie aplikácií Entra a podporované parametre tokenov závisia od vášho
nájomníka a zvoleného postupu. Overte integráciu podľa aktuálnych pokynov
pre Entra a MCP; netvrďte, že protokol je v súlade so špecifikáciou len preto, že
funguje všeobecný nosný token OAuth.

## Zámerne nakonfigurujte vzdialený prostriedok

Zaregistrujte aplikáciu prostriedku a sprístupnite úzko vymedzené delegované
oprávnenia a/alebo roly aplikácie. Zaregistrujte klienta osobitne ako
príslušný verejný/alebo dôverný typ a zadajte presné URI presmerovania. Použite
dôveryhodného vydavateľa špecifického pre nájomníka, pokiaľ ste výslovne neimplementovali a
neotestovali politiku dôvery pre viacerých nájomníkov.

Server prostriedku musí overiť podpis JWT pomocou dôveryhodných kľúčov vydavateľa,
vydavateľa, očakávanú cieľovú skupinu, časové tvrdenia a rozsahy alebo roly
vyžadované jednotlivými nástrojmi. Nestačí akceptovať ľubovoľný token zo známeho nájomníka.
Kľúče bezpečne ukladajte do vyrovnávacej pamäte a podporujte ich rotáciu; nevypínajte overovanie podpisu
ani platnosti, keď sa nepodarí načítať metadáta.

Zverejnite správne metadáta chráneného prostriedku a zmysluplnú výzvu prostredníctvom
aplikácie MCP alebo brány. Samotná registrácia aplikácie Entra nezverejňuje metadáta podľa RFC 9728 pre váš
koncový bod MCP.

## Ovládacie prvky prenosu a aplikácie

Vzdialené koncové body poskytujte cez HTTPS. Pri miestnom HTTP ich naviažte na `127.0.0.1` a
overujte Host a Origin podľa výslovných zoznamov povolených hodnôt, aby ste zmiernili útoky opätovného naviazania DNS. Načítavanie metadát OAuth
CIMD považujte za hranicu SSRF vrátane kontrol/presmerovaní a opätovného prekladu DNS.
a

Neposielajte ďalej prichádzajúci token Foundry alebo Graph do MCP ani nezmenený token MCP
do následného prostriedku. Získajte samostatné autorizované prihlasovacie údaje pre následný systém.
Ak fungujete ako proxy OAuth, pred tokom k upstream systému vynúťte súhlas používateľa
pre každého klienta; existujúci súhlasový súbor cookie upstream systému nestačí.

MCP je bezstavový: metadáta klienta nepredstavujú identitu. Keď aplikácia uchováva
stav medzi požiadavkami, viažte prístup na overeného volajúceho a opätovne kontrolujte
autorizáciu pri každom použití. V 5. fáze sa v [kontrolnom zozname zabezpečenia](../mcp-security/README.md)
podrobnejšie rozoberajú identifikátory a požiadavky s viacerými kolami.

## Precvičte si hranice autorizácie

Použite [pozdrav MCP chránený pomocou OAuth](../mcp-oauth2-demo/README.md) na oboznámenie sa s metadátami,
tokenmi viazanými na prostriedok, vynucovaním vydavateľa/a cieľovej skupiny a modernými volaniami nástrojov.
Jeho autorizačný server spustený v tom istom procese je miestna ukážka komunikácie medzi strojmi,
**nie Entra ID**, a nepodporuje PKCE v prehliadači ani CIMD.

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
používa `DefaultAzureCredential` na samostatné cloudové pripojenie a
oficiálneho moderného klienta MCP pre miestny podproces. Jeho testy simulujú Foundry
a overujú hranice schvaľovania a čistenia bez prihlasovacích údajov.

Miestne cvičenie nepokrýva živé prihlásenie do Entra, súhlas nájomníka, zisťovanie externého
autorizačného servera ani nasadenie v Azure. Na to sú potrebné
nakonfigurovaný nájomník a prostriedky. Dokončite tieto testy skôr, než označíte
nasadenie za zabezpečené pomocou Entra ID.

## Cvičenie

Zdokumentujte zamýšľaného vydavateľa, URI prostriedku MCP/a cieľovú skupinu, delegované rozsahy alebo
roly aplikácie, URI presmerovania a typ klienta. Otestujte nesprávneho vydavateľa, nesprávnu
cieľovú skupinu, uplynutú platnosť tokenu, chýbajúci rozsah, zmenené metadáta a zamietnutý súhlas.
Nikdy nevkladajte skutočné tokeny do zdrojového kódu, notebookov, testovacích prípravkov ani textu hlásení.

Pri miestnej kontrole si znovu pozrite príkaz `mvn clean verify` ukážky OAuth.
Jej testy by sa mali skončiť `BUILD SUCCESS` a mali by preukázať autorizáciu viazanú na prostriedok
bez nájomníka Entra. Ak miestna kontrola zlyhá, pred pokračovaním použite chybu Maven
a postup riešenia problémov z lekcie o OAuth.

## Overte si porozumenie

Oprávňuje platný token od vášho nájomníka automaticky na používanie každého nástroja MCP?
Nie. Server musí overiť aj zamýšľanú cieľovú skupinu a skontrolovať rozsahy
alebo roly požadované pre každú operáciu. Miestne cvičenie neoveruje
živé nasadenie Entra.

## Referencie

- [Autorizácia MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Osvedčené postupy zabezpečenia MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platforma Microsoft Identity](https://learn.microsoft.com/entra/identity-platform/)
- [Autentifikácia Foundry pomocou Entra](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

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