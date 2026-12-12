# Prípadová štúdia: Publikovanie na sociálne siete z agenta s vzdialeným MCP serverom

> **Vyhlásenie:** Viaceré služby a open-source projekty dokážu publikovať na sociálne siete a tím môže tiež priamo integrovať každé API siete. Nižšie uvedený scenár slúži ako jeden príklad, ako možno navrhnúť a používať **zapisovateľný vzdialený MCP server**. Publora je komerčná služba s bezplatnou úrovňou; tu popísané vzory platia pre akýkoľvek MCP server, ktorý vykonáva nevratné akcie v mene používateľa.

## Prehľad

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút, bez započítania nastavenia účtu.
Vypracujte [dokumentačnú prípadovú štúdiu](./docs-mcp/README.md) a preštudujte si
[bezpečnosť](../02-Security/README.md). Ide o cvičenie založené na papierových materiáloch; nevyžaduje
účet Publora ani prístup k sociálnej sieti.

Nástroj *umožňujúci zápis* mení údaje alebo vykonáva externú akciu. Návrh predstavuje
niečo iné než vynútená schvaľovacia brána. *Idempotencia* znamená, že opakovanie
tej istej požiadavky má zamýšľaný účinok iba raz podľa zdokumentovaného kontraktu.
OAuth je spôsob, ako môže používateľ udeliť aplikácii obmedzený prístup bez
zdieľania hesla. PKCE (Dôkazový kľúč na výmenu kódu) pomáha chrániť OAuth
autorizačný kód pred zachytením.

## Ciele vzdelávania

- Rozlíšiť návrh od schvaľovacej hranice vynucovanej serverom.
- Určiť bezpečné správanie, keď je výsledok požiadavky na zverejnenie neistý.

Nižšie uvedené možnosti produktu sa pripisujú súboru
[README dodávateľa pri revízii baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Zdrojová snímka a hostovaná služba sa líšia. Protokol hostovanej služby, publikovanie,
opakovanie pokusov a správanie pri testovaní tu neboli overené; ani
jedna z verzií tu nie je potvrdená ako implementácia MCP 2026-07-28.

Agent môže pripraviť príspevok pre viacero sietí, pričom každá má vlastné API a
pravidlá pre médiá. Publikačný nástroj môže vykonať ďalší krok, ale chybným volaním
sa môže obsah zverejniť. Tento prípad sa zameriava na ochranné opatrenia pri tomto zápise.

## Scenár

Malý tím správy vývojárov vytvára príspevky v agente (Claude, VS Code, Cursor — klient nie je podstatný). Chcú, aby agent:

- videl, ktoré sociálne účty má tím pripojené,
- vytvoril návrh príspevku a uchoval ho ako návrh na schválenie človekom,
- pripojil obrázok,
- naplánoval ho do viacerých sietí na zvolený čas,
- a neskôr hlásil, ako fungoval.

Kľúčové je, že chcú, aby agent *nemohol* omylom publikovať, kým stále skúšajú.

## Použité nástroje

- [Publora MCP Server](https://github.com/publora/mcp-server) — dodávateľ
  dokumentuje hostovanú službu Streamable HTTP s nástrojmi na publikovanie, plánovanie,
  médiá a nástroje účtov. Jeho aktuálny súbor README uvádza, že analytika LinkedIn
  je dostupná prostredníctvom jeho REST API, **nie** cez hostované MCP. Záznamy v registroch a
  názvy nástrojov nie sú dôkazom zhody s protokolom ani bezpečnosti autorizácie.

## Koncepčný pracovný postup

Nasledujúca postupnosť opisuje zamýšľaný pracovný postup, nie overené vykonávanie v hostovanom
prostredí. Predtým, než sa budete spoliehať na akúkoľvek operáciu, skontrolujte aktuálne schémy nástrojov a oprávnenia.
V tejto lekcii nepripájajte účet ani nezverejňujte príspevok.

1. **Pripojte server.** Poskytovateľ dokumentuje prihlasovanie cez prehliadač pre podporované
   klienty OAuth a kľúče API pre ostatné prostredia. Bezhlavé spúšťanie samo osebe neznamená
   že OAuth nie je podporované. Overte skutočné možnosti klienta a
   servera; neukladajte prihlasovacie údaje do verzovanej konfigurácie.
2. **Vypíšte pripojenia.** Agent zavolá `list_connections` a dostane pripojené účty spolu s ich identifikátormi.
3. **Vytvorte koncept.** Agent zavolá `create_post` *bez* naplánovaného času. Príspevok sa uloží ako koncept — nič sa nezverejní.
4. **Priložte médiá.** Verejné adresy URL obrázkov sa odovzdajú v tom istom volaní; server ich stiahne a overí.
5. **Naplánujte.** Po schválení človekom `update_post` nastaví stav na naplánované a priradí čas vo formáte ISO 8601.
6. **Merajte.** Zistite, ktoré štatistické nástroje sú dostupné pre vašu sieť.
   Poskytovateľ dokumentuje `post_stats` pre podporované účty Mastodon a Bluesky;
   pri analytike LinkedIn použite jeho dokumentáciu k REST API namiesto predpokladu,
   že starší `linkedin_post_stats` nástroj MCP je na hostovanej službe stále dostupný.

## Príklad promptu

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid diagram toku

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Technická implementácia

Nasledujúce lekcie sú požiadavky na návrh, ktoré treba vyhodnotiť v integrácii umožňujúcej zápis
nie tvrdenia, že neoverené správanie dodávateľa bolo overené.

### Otvorené zisťovanie, autentifikované vykonanie

Implementácia môže zverejniť schémy nástrojov a zároveň vyžadovať autorizáciu
na ich vykonávanie alebo môže chrániť oboje. Nepredpokladajte, že Publora povoľuje
anonymný prístup `tools/list`: zverejnená snímka zdrojového kódu kontroluje kľúč API pred spracovaním
požiadaviek MCP
([zdroj](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Pri implementácii aktuálneho protokolu používajte metadáta pre každú požiadavku a
`server/discover`, nie `initialize` nadviazanie spojenia. V prípade operácií chránených protokolom OAuth,
riaďte sa aktuálnou špecifikáciou týkajúcou sa `401` výzvy, metadát chráneného prostriedku,
a požiadaviek na zisťovanie autorizačného servera. Otvorené zisťovanie je voľbou nasadenia
voľbou, nie povolením na vyvolanie nástroja.

### Registrácia: dynamická registrácia klienta a čo ju nahrádza

Dodávateľ dokumentuje prihlasovanie cez OAuth v prehliadači, ale hostované metadáta, PKCE,
správanie obnovovacích tokenov ani mechanizmy registrácie tu neboli overené.
Skontrolujte skutočné metadáta chráneného zdroja a súvisiaci autorizačný
server pred výberom toku registrácie.

Dynamická registrácia klienta (DCR) umožňuje klientovi zaregistrovať sa na autorizačnom
serveri. V MCP 2026-07-28 ju považujte za zastarané správanie z dôvodu spätnej kompatibility.
Odporúčanou alternatívou je dokument metadát ID klienta (CIMD): klient
hosťuje svoje metadáta na adrese URL s HTTPS, ktorá slúži ako jeho `client_id`.
Podporuje sa aj predregistrácia. Klienti overujú vydavateľa odpovede na autorizáciu, používajú PKCE,
a žiadajú o tokeny pre zamýšľaný zdroj. Skôr než to predpokladáte, overte si, či skutočný server
podporuje CIMD.

### Anotácie nástrojov nie sú dekorácia

Pre svoju implementáciu dajte nástrojom užitočné názvy a vhodné pokyny:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, a `openWorldHint`.

Klienti môžu tieto tipy použiť pri zobrazovaní možností potvrdenia. Sú to
nedôveryhodné tipy, nie mechanizmus na presadzovanie autorizácie ani schválenia; server musí presadzovať
vlastné pravidlá. Skontrolujte aktuálne požiadavky na revíziu v adresári každého konektora
namiesto predpokladu, že platí univerzálna politika.

### Urobiť identifikátory neuhádnuteľné

Skopírujte identifikátory platformy z `list_connections` namiesto hádania.
Na svojom serveri overte tieto identifikátory a ich vlastníctvo pred úpravou
alebo zverejnením príspevku. Správanie pri odmietnutí na strane dodávateľa tu nebolo overené.

Odmietnite neznáme alebo neoprávnené identifikátory namiesto konania na základe odhadnutej hodnoty.

### Zlyhať pred publikovaním s konateľnou správou

Niektoré siete vyžadujú médiá. Overte požiadavky špecifické pre platformu pred
plánovaním a vráťte chybu, ktorá identifikuje chýbajúcu požiadavku.

Napríklad „Instagram vyžaduje médiá — priložte obrázok alebo video“ je viac
praktické než všeobecné `400` chybové hlásenie.

### Urobiť opakovania bezpečnými

Nepredpokladajte, že `create_post` alebo `update_post` prijíma alebo vynucuje
idempotentný kľúč: ich správanie v hostovanom prostredí nebolo overené. Zistite aktuálne
schémy a prečítajte si pravidlá poskytovateľa týkajúce sa opakovaných pokusov. Ak po uplynutí časového limitu zostane výsledok zverejnenia
neistý, pred opakovaným pokusom skontrolujte existujúci príspevok namiesto vytvorenia
ďalšieho.

Pri serveri, ktorý máte pod kontrolou, prijímajte idempotentný kľúč, viažte ho na volajúceho a
požiadavku, odmietajte konfliktné opätovné použitie a pri totožných
opakovaniach vracajte zaznamenaný výsledok. Otestujte duplicitné a súbežné požiadavky pomocou injektovaného poskytovateľa publikovania
skôr, než sa na túto záruku spoľahnete.

### Poskytnúť spôsob testovania, ktoré nič nepublikuje


Pri testovaní zápisových ciest použite sandbox zdokumentovaný poskytovateľom alebo injektovaný publikátor
. Vymyslený cieľový reťazec nie je bezpečnostná hranica; nepredpokladajte, že
zabráni publikovaniu.

V prípade servera, ktorý máte pod kontrolou, oddeľte testovacie prihlasovacie údaje a cieľové miesta od
produkcie, otestujte schvaľovanie a spracovanie duplicitných požiadaviek a overte, že
vydavateľ nedostal žiadnu požiadavku týkajúcu sa skutočného účtu. Nespúšťajte mutačné sondy len
na zistenie, či existuje nezdokumentovaná operácia bez účinku.

## Precvičovanie a kontrola

Na základe vyššie uvedeného scenára navrhnite postup v troch krokoch: ukážte návrh a
cieľové miesto človeku, zaznamenajte schválenie a potom naplánujte schválený obsah.
Teraz predpokladajme, že volanie na naplánovanie vyprší. Neodosielajte naslepo druhý zápis:
najprv skontrolujte existujúci príspevok a pravidlá poskytovateľa pre opakovanie požiadaviek. Samotná výzva
nevynucuje schválenie; vrstva pravidiel alebo samostatné prihlasovacie údaje ho musia
vynucovať.

Ak požiadavka na zisťovanie v režime iba na čítanie zlyhá, skontrolujte autentifikáciu poskytovateľa a
dokumentáciu protokolu. Neoverujte oprávnenia zverejnením na skutočnom
účte. Ak nie je zdokumentované sandboxové prostredie, vykonajte toto cvičenie iba teoreticky.

## Zhrnutie

- Krok publikovania sa presunul z prehliadača do tej istej konverzácie, v ktorej sa píše obsah, a zvyk začínať konceptom udržiava človeka v procese. Buďme presní: koncept je konvencia, nie hranica. Rovnaké poverenie umožňuje naplánovať alebo zverejniť príspevok, takže každý, kto potrebuje skutočnú schvaľovaciu bránu, ju musí vynútiť mimo rozhrania nástroja — pomocou oddelených poverení alebo vrstvy zásad pred serverom.
- Rozdiely medzi sieťami — požiadavky na médiá, vlákna, ovládanie odpovedí — sa riešia raz na serveri namiesto toho, aby ich riešil každý agent, ktorý s ním komunikuje.
- Dodávateľ dokumentuje viacero integrácií klientov. Či konkrétna
  integrácia podporuje zisťovanie aktuálneho protokolu alebo CIMD, treba overiť
  samostatne; ani jedno sa tu neoverovalo.

## Referencie

- [Server Publora MCP (zdroj)](https://github.com/publora/mcp-server)
- [Dokumentácia Publora API a MCP](https://docs.publora.com)
- [Záznam v registri MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Špecifikácia MCP — Autorizácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Špecifikácia MCP — Nástroje a anotácie](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Čo ďalej

- Predchádzajúci voliteľný prípad: [API Management](./apimsample.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)
- Po prípadoch: [Pokročilé témy](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->