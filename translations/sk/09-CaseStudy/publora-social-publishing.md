# Prípadová štúdia: Publikovanie na sociálne siete z agenta s vzdialeným MCP serverom

> **Vyhlásenie:** Viaceré služby a open-source projekty dokážu publikovať na sociálne siete a tím môže tiež priamo integrovať každé API siete. Nižšie uvedený scenár slúži ako jeden príklad, ako možno navrhnúť a používať **zapisovateľný vzdialený MCP server**. Publora je komerčná služba s bezplatnou úrovňou; tu popísané vzory platia pre akýkoľvek MCP server, ktorý vykonáva nevratné akcie v mene používateľa.

## Prehľad

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút bez započítania nastavenia účtu.
Vypracujte [prípadovú štúdiu dokumentácie](./docs-mcp/README.md) a skontrolujte
[zabezpečenie](../02-Security/README.md). Ide o cvičenie na papieri;
nevyžaduje účet Publora ani prístup k sociálnej sieti.

Nástroj *umožňujúci zápis* mení údaje alebo vykonáva externú akciu. Návrh je
nie je to isté ako vynútená schvaľovacia brána. *Idempotencia* znamená, že opakovanie
tej istej požiadavky má zamýšľaný účinok iba raz podľa zdokumentovanej zmluvy.
OAuth je spôsob, ako môže používateľ udeliť aplikácii obmedzený prístup bez
zdieľania hesla. PKCE (Proof Key for Code Exchange) pomáha chrániť autorizačný kód OAuth
pred zachytením.

## Vzdelávacie ciele

- Rozlišujte koncept od serverom vynucovanej hranice schvaľovania.
- Identifikujte bezpečné správanie v prípade, že výsledok požiadavky na publikovanie nie je istý.

Možnosti produktu uvedené nižšie sa pripisujú súboru
[README dodávateľa pri revízii baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Zdrojová snímka a hosťovaná služba sa líšia. Hosťovaný protokol, publikovanie,
správanie pri opakovaných pokusoch a testovaní tu nebolo overené; ani jedna
verzia tu nie je potvrdená ako implementácia MCP 2026-07-28.

Agent môže pripraviť príspevok pre viacero sietí, pričom každá má vlastné API a
pravidlá pre médiá. Publikačný nástroj môže vykonať ďalší krok, ale nesprávne volanie
môže zverejniť obsah. Tento prípad sa zameriava na ochranné opatrenia pri tomto zápise.

## Scenár

Malý tím správy vývojárov vytvára príspevky v agente (Claude, VS Code, Cursor — klient nie je podstatný). Chcú, aby agent:

- videl, ktoré sociálne účty má tím pripojené,
- vytvoril návrh príspevku a uchoval ho ako návrh na schválenie človekom,
- pripojil obrázok,
- naplánoval ho do viacerých sietí na zvolený čas,
- a neskôr hlásil, ako fungoval.

Kľúčové je, že chcú, aby agent *nemohol* omylom publikovať, kým stále skúšajú.

## Použité nástroje

- [Server Publora MCP](https://github.com/publora/mcp-server) — dodávateľ
  opisuje hosťovanú službu Streamable HTTP s nástrojmi na publikovanie, plánovanie,
  médiá a nástroje účtu. Jej aktuálny súbor README uvádza, že analytika LinkedIn
  je dostupná prostredníctvom REST API, **nie** hosťované MCP. Záznamy v registri a
  názvy nástrojov nie sú dôkazom zhody s protokolom ani bezpečnosti autorizácie.

## Koncepčný pracovný postup

Nasledujúca postupnosť opisuje zamýšľaný pracovný postup, nie overené hostované
vykonanie. Predtým, než sa na čokoľvek spoľahnete, skontrolujte aktuálne schémy nástrojov a oprávnenia.
V rámci tejto lekcie nepripájajte účet ani nezverejňujte príspevok.

1. **Pripojte server.** Dodávateľ dokumentuje prihlasovanie cez prehliadač pre podporovaných
   klientov OAuth a kľúče API pre iné prostredia. Bezhlavé spúšťanie samo osebe neznamená
   že OAuth nie je podporovaný. Overte klienta a
   skutočné možnosti servera; prihlasovacie údaje neukladajte do konfigurácie odovzdávanej do systému správy verzií.
2. **Zobrazte pripojenia.** Agent zavolá `list_connections` a dostane pripojené účty spolu s ich identifikátormi.
3. **Vytvorte koncept.** Agent zavolá `create_post` *bez* naplánovaného času. Príspevok sa uloží ako koncept — nič sa nezverejní.
4. **Priložte médiá.** Verejné URL adresy obrázkov sa odovzdajú v tom istom volaní; server ich stiahne a overí.
5. **Naplánujte.** Keď to človek schváli, `update_post` nastaví stav na naplánované a určí čas vo formáte ISO 8601.
6. **Merajte.** Zistite, ktoré nástroje na štatistiky sú dostupné pre vašu sieť.
   Dodávateľ dokumentuje `post_stats` pre podporované účty Mastodon a Bluesky;
   pri analytike LinkedIn použite jeho dokumentáciu k REST API namiesto predpokladu
   že starší `linkedin_post_stats` nástroj MCP je stále dostupný v hostovanej službe.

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

Nasledujúce ponaučenia sú požiadavky na návrh, ktoré treba vyhodnotiť v integrácii umožňujúcej zápis
, nie tvrdenia, že nevykonané správanie dodávateľa bolo overené.

### Otvorené zisťovanie, autentifikované vykonanie

Implementácia môže sprístupniť schémy nástrojov verejnosti a zároveň vyžadovať autorizáciu
na ich vykonanie alebo môže chrániť oboje. Nepredpokladajte, že Publora povoľuje
anonymné `tools/list`: zverejnená snímka zdrojového kódu kontroluje kľúč API pred spracovaním
požiadaviek MCP
([zdroj](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Pri implementácii aktuálneho protokolu používajte metadáta pre každú požiadavku a
`server/discover`, nie `initialize` nadviazanie spojenia. Pri operáciách chránených protokolom OAuth
dodržiavajte požiadavky aktuálnej špecifikácie na `401` výzvu, metadáta chráneného zdroja,
a požiadavky na zisťovanie autorizačného servera. Otvorené zisťovanie je pri nasadzovaní
voľbou, nie povolením na vyvolanie nástroja.

### Registrácia: dynamická registrácia klienta a čo ju nahrádza

Dodávateľ dokumentuje prihlásenie cez OAuth v prehliadači, ale hostované metadáta, PKCE,
správanie obnovovacích tokenov ani mechanizmy registrácie tu neboli overené.
Skontrolujte skutočné metadáta chráneného prostriedku a súvisiaci autorizačný
server pred výberom procesu registrácie.

Dynamická registrácia klienta (DCR) umožňuje klientovi zaregistrovať sa na autorizačnom
serveri. V MCP 2026-07-28 ju považujte za zastarané správanie zachované kvôli spätnej kompatibilite.
Odporúčanou alternatívou je dokument metadát ID klienta (CIMD): klient
sprístupňuje svoje metadáta na adrese HTTPS URL, ktorá slúži ako jeho `client_id`. Predbežná registrácia je
tiež podporovaná. Klienti overujú vydavateľa autorizačnej odpovede, používajú PKCE,
a žiadajú tokeny pre zamýšľaný prostriedok. Skôr než budete predpokladať, že podporuje CIMD, overte
konkrétny server.

### Anotácie nástrojov nie sú dekorácia

Pre svoju implementáciu dajte nástrojom užitočné názvy a relevantné pokyny:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, a `openWorldHint`.

Klienti môžu tieto tipy použiť pri zobrazovaní možností potvrdenia. Sú
nedôveryhodné tipy, nie mechanizmus vynucovania autorizácie alebo schválenia; server musí vynucovať
svoje vlastné pravidlá. Skontrolujte aktuálne požiadavky na kontrolu v každom adresári konektora
namiesto predpokladu, že existuje univerzálna politika.

### Urobiť identifikátory neuhádnuteľné

Skopírujte identifikátory platformy z `list_connections` namiesto toho, aby ste ich odhadovali.
Na serveri overte tieto identifikátory a ich vlastníctvo pred zmenou
alebo zverejnením príspevku. Správanie pri odmietnutí na strane dodávateľa tu nebolo overené.

Odmietnite neznáme alebo neoprávnené identifikátory namiesto toho, aby ste konali na základe odhadnutej hodnoty.

### Zlyhať pred publikovaním s konateľnou správou

Niektoré siete vyžadujú médiá. Pred naplánovaním overte požiadavky špecifické pre platformu
a vráťte chybu, ktorá označuje chýbajúcu požiadavku.

Napríklad, „Instagram vyžaduje médiá — priložte obrázok alebo video“ je viac
užitočná než všeobecná `400` chyba.

### Urobiť opakovania bezpečnými

Nepredpokladajte, že `create_post` alebo `update_post` akceptuje alebo vynucuje
idempotentný kľúč: ich správanie v hostovanom prostredí nebolo overené. Zistite aktuálne
schémy a prečítajte si podmienky poskytovateľa týkajúce sa opakovania pokusov. Ak po časovom limite zostane výsledok zverejnenia
neistý, pred opakovaním pokusu skontrolujte existujúci príspevok namiesto vytvárania
ďalšieho.

Ak spravujete server, prijmite kľúč idempotencie, naviažte ho na volajúceho a
požiadavku, odmietnite konfliktné opätovné použitie a pri identických
opakovaných požiadavkách vráťte zaznamenaný výsledok. Otestujte duplicitné a súbežné požiadavky s injektovaným poskytovateľom na publikovanie
skôr, než sa na túto záruku spoľahnete.

### Poskytnúť spôsob testovania, ktoré nič nepublikuje

Pri testovaní používajte sandbox zdokumentovaný poskytovateľom alebo injektovaný publikátor pre zápisové
cesty. Vymyslený cieľový reťazec nie je bezpečnostnou hranicou; nepredpokladajte, že
zabraňuje publikovaniu.

V prípade servera, ktorý máte pod kontrolou, oddeľte testovacie prihlasovacie údaje a cieľové adresy od
produkcie, otestujte schvaľovanie a spracovanie duplicitných požiadaviek a overte, že
vydavateľ nedostal žiadnu požiadavku týkajúcu sa skutočného účtu. Nespúšťajte mutačné sondy len
na zistenie, či existuje nedokumentovaná operácia bez účinku.

## Precvičujte a overujte

Na základe vyššie uvedeného scenára navrhnite postup v troch krokoch: ukážte koncept a
cieľ človeku, zaznamenajte schválenie a potom naplánujte schválený obsah.
Predpokladajme teraz, že pri volaní na naplánovanie vyprší časový limit. Neodosielajte naslepo druhý zápis:
najprv skontrolujte existujúci príspevok a pravidlá poskytovateľa pri opakovaní požiadaviek. Samotná výzva
schválenie nevynúti; vrstva pravidiel alebo samostatné prihlasovacie údaje ho musia
vynucovať.

Ak zlyhá požiadavka na zisťovanie v režime iba na čítanie, skontrolujte autentifikáciu poskytovateľa a
dokumentáciu protokolu. Neoverujte oprávnenia zverejnením na skutočnom
účte. Bez zdokumentovaného sandboxu ponechajte toto cvičenie iba na papieri.

## Zhrnutie

- Krok publikovania sa presunul z prehliadača do tej istej konverzácie, v ktorej sa píše obsah, a zvyk začínať konceptom ponecháva človeka v procese. Treba presne povedať, o čo ide: koncept je zaužívaný postup, nie hranica. Rovnaké prihlasovacie údaje môžu naplánovať publikovanie alebo obsah zverejniť, takže každý, kto potrebuje skutočnú schvaľovaciu bránu, ju musí vynútiť mimo rozhrania nástroja — pomocou samostatných prihlasovacích údajov alebo vrstvy pravidiel pred serverom.
- Rozdiely medzi jednotlivými sieťami — požiadavky na médiá, vytváranie vlákien, ovládanie odpovedí — sa riešia raz na serveri namiesto toho, aby ich riešil každý agent, ktorý s ním komunikuje.
- Dodávateľ dokumentuje integrácie s viacerými klientmi. Či konkrétna
  integrácia podporuje zisťovanie podľa aktuálneho protokolu alebo CIMD, treba overiť
  samostatne; ani jedno tu nebolo overené.

## Referencie

- [Server MCP Publora (zdroj)](https://github.com/publora/mcp-server)
- [Dokumentácia API a MCP Publora](https://docs.publora.com)
- [Záznam v registri MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Špecifikácia MCP — autorizácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Špecifikácia MCP — nástroje a anotácie](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Čo ďalej

- Predchádzajúca voliteľná časť: [API Management](./apimsample.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)
- Po prípadoch: [Pokročilé témy](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->