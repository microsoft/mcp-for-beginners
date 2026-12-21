# Případová studie: Publikování na sociálních sítích pomocí agenta se vzdáleným serverem MCP

> **Upozornění:** Služby a open source projekty umožňují publikovat na sociálních sítích a tým může také přímo integrovat API jednotlivých sítí. Níže uvedený scénář je praktickým příkladem toho, jak lze navrhnout a používat **vzdálený server MCP s možností zápisu** . Publora je komerční služba s bezplatnou úrovní; zde popsané postupy lze použít u jakéhokoli serveru MCP, který jménem uživatele provádí nevratné akce.

## Přehled

Tato lekce se řídí [specifikací MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Doba:** 20–40 minut, bez přípravy účtu.
Projděte si [případovou studii v dokumentaci](./docs-mcp/README.md) a prostudujte si
[zabezpečení](../02-Security/README.md). Jde o teoretické cvičení;
nepotřebujete účet Publora ani přístup k sociální síti.

Nástroj *s možností zápisu* mění data nebo provádí externí akci. Koncept
není totéž co vynucená schvalovací brána. *Idempotence* znamená, že opakováním
stejného požadavku se podle zdokumentované smlouvy dosáhne zamýšleného účinku pouze jednou.
OAuth umožňuje uživateli udělit aplikaci omezený přístup, aniž by jí
sdílel heslo. PKCE (Proof Key for Code Exchange) pomáhá chránit autorizační
kód OAuth před zachycením.

## Cíle výuky

- Rozlišit koncept od schvalovací hranice vynucované serverem.
- Určit bezpečné chování v případě nejistého výsledku požadavku na publikování.

Níže uvedené informace o funkcích produktu vycházejí z dodavatelem zveřejněného souboru
[README revize baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Zdrojový snímek a hostovaná služba se liší. Chování hostovaného protokolu, publikování,
opakovaných pokusů a testování zde nebylo ověřeno; ani jedna
verze zde není potvrzena jako implementace MCP 2026-07-28.

Agent může připravit příspěvek pro několik sítí, z nichž každá má vlastní API a
pravidla pro média. Nástroj pro publikování může provést další krok, ale chybným voláním
se může obsah zveřejnit. Tato případová studie se zaměřuje na ochranná opatření pro tento zápis.

## Scénář

Malý tým pro vztahy s vývojáři připravuje příspěvky v agentovi (Claude, VS Code, Cursor — na klientovi nezáleží). Chtějí, aby agent dokázal:

- zobrazit, které účty na sociálních sítích tým připojil,
- připravit příspěvek a ponechat jej jako koncept ke schválení člověkem,
- připojit obrázek,
- naplánovat jeho zveřejnění na několika sítích ve zvolený čas
- a později podat zprávu o jeho výsledcích.

Zásadní je, že chtějí, aby agent *nemohl* omylem publikovat, dokud s ním ještě experimentují.

## Použité nástroje

- [Publora MCP Server](https://github.com/publora/mcp-server) — dodavatel
  dokumentuje hostovanou službu Streamable HTTP s nástroji pro publikování, plánování,
  média a účty. Aktuální README uvádí, že analytika LinkedIn
  je dostupná přes jeho REST API, **nikoli** přes hostované MCP. Záznamy v registrech a
  názvy nástrojů nedokládají shodu s protokolem ani bezpečnost autorizace.

## Konceptuální pracovní postup

Následující posloupnost popisuje zamýšlený pracovní postup, nikoli ověřené provedení
na hostované službě. Než se na jakoukoli operaci spolehnete, ověřte aktuální schémata nástrojů a oprávnění.
V rámci této lekce nepřipojujte účet ani nepublikujte příspěvek.

1. **Připojení serveru.** Dodavatel popisuje přihlášení v prohlížeči pro podporované
   klienty OAuth a klíče API pro jiná prostředí. Bezobslužné spuštění samo o sobě
   neznamená, že OAuth není podporován. Ověřte skutečné možnosti klienta a
   serveru; přihlašovací údaje neukládejte do verzované konfigurace.
2. **Zobrazení připojení.** Agent zavolá `list_connections` a obdrží připojené účty včetně jejich identifikátorů.
3. **Vytvoření konceptu.** Agent zavolá `create_post` *bez* naplánovaného času. Příspěvek se uloží jako koncept — nic se nezveřejní.
4. **Připojení médií.** Ve stejném volání se předají veřejné adresy URL obrázků; server je stáhne a ověří.
5. **Naplánování.** Po schválení člověkem `update_post` nastaví stav na naplánováno s časem ve formátu ISO 8601.
6. **Vyhodnocení.** Zjistěte, jaké statistické nástroje jsou pro vaši síť dostupné.
   Dodavatel dokumentuje nástroj `post_stats` pro podporované účty Mastodon a Bluesky;
   u analytiky LinkedIn použijte dokumentaci jeho REST API, místo abyste předpokládali,
   že starší nástroj `linkedin_post_stats` MCP je na hostované službě stále k dispozici.

## Ukázkový prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Vývojový diagram Mermaid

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

## Technická implementace

Níže uvedené poučení představuje požadavky na návrh, které je třeba posoudit u integrace
s možností zápisu; nejde o tvrzení, že chování dodavatele, které nebylo spuštěno, bylo ověřeno.

### Veřejné zjišťování, ověřené provádění

Implementace může zpřístupňovat schémata nástrojů veřejně a vyžadovat autorizaci
pro jejich spuštění, případně může chránit obojí. Nepředpokládejte, že Publora povoluje
anonymní přístup `tools/list`: zveřejněný zdrojový snímek před zpracováním
požadavků MCP ověřuje klíč API
([zdroj](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Pro implementaci aktuálního protokolu používejte metadata pro každý požadavek a
`server/discover`, nikoli `initialize` handshake. U operací chráněných protokolem OAuth
postupujte podle požadavků aktuální specifikace na `401` výzvu, metadata chráněného prostředku
a zjišťování autorizačního serveru. Veřejné zjišťování je volbou nasazení,
nikoli oprávněním volat nástroj.

### Registrace: dynamická registrace klienta a její náhrada

Dodavatel dokumentuje přihlášení přes OAuth v prohlížeči, ale metadata hostované služby, PKCE,
chování obnovovacích tokenů a mechanismy registrace zde nebyly ověřeny.
Před výběrem postupu registrace prozkoumejte skutečná metadata chráněného prostředku
a související autorizační server.

Dynamická registrace klienta (DCR) umožňuje klientovi zaregistrovat se u autorizačního
serveru. V MCP 2026-07-28 ji považujte za zastaralé chování kvůli kompatibilitě.
Doporučenou alternativou je dokument metadat klienta (CIMD): klient
hostuje svá metadata na adrese HTTPS, která slouží jako jeho `client_id`. Podporována je také předběžná registrace.
Klienti ověřují vydavatele autorizační odpovědi, používají PKCE
a žádají o tokeny pro zamýšlený prostředek. Než budete předpokládat podporu CIMD,
ověřte skutečný server.

### Anotace nástrojů nejsou dekorace

Ve své implementaci opatřete nástroje užitečnými názvy a příslušnými nápovědami:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, a `openWorldHint`.

klienti mohou tyto nápovědy použít při zobrazování možností potvrzení. Jsou to
nedůvěryhodné nápovědy, nikoli vynucování autorizace nebo schválení; server musí vynucovat
vlastní pravidla. Ověřte aktuální požadavky na kontrolu v adresáři každého konektoru,
místo abyste předpokládali, že platí univerzální pravidla.

### Používejte pouze skutečné identifikátory

Identifikátory platforem přebírejte z `list_connections` , místo abyste je odhadovali.
Na serveru tyto identifikátory i jejich vlastnictví ověřte před změnou
nebo publikováním příspěvku. Chování při odmítnutí ze strany dodavatele zde nebylo ověřeno.

Neznámé nebo neoprávněné identifikátory odmítněte, místo abyste jednali na základě odhadnuté hodnoty.

### Před publikováním selhejte s užitečnou chybovou zprávou

Některé sítě vyžadují média. Před naplánováním ověřte požadavky konkrétní platformy
a vraťte chybu, která určí, co chybí.

Například zpráva „Instagram vyžaduje média — připojte obrázek nebo video“ je užitečnější
než obecná `400` chyba.

### Zajistěte bezpečné opakování

Nepředpokládejte, že `create_post` nebo `update_post` přijímá či vynucuje idempotentní klíč
: jejich chování na hostované službě nebylo ověřeno. Prozkoumejte aktuální
schémata a přečtěte si smlouvu poskytovatele pro opakování požadavků. Pokud po vypršení časového limitu není jisté, zda byl příspěvek zveřejněn,
před opakováním požadavku zkontrolujte existující příspěvek, místo abyste vytvořili
další.

U serveru, který spravujete, přijímejte idempotentní klíč, svažte jej s volajícím a
požadavkem, odmítněte jeho konfliktní opětovné použití a při totožných opakovaných požadavcích
vraťte zaznamenaný výsledek. Než se na tuto záruku spolehnete, otestujte duplicitní a souběžné požadavky s vloženým poskytovatelem
publikování.

### Umožněte ověřit, že se nic nepublikuje

Při testování cest zápisu použijte sandbox zdokumentovaný poskytovatelem nebo vložený modul pro publikování.
Vymyšlený cílový řetězec není bezpečnostní hranicí; nepředpokládejte, že
zabrání publikování.

U serveru, který spravujete, oddělte testovací přihlašovací údaje a cíle od
produkčních, otestujte schvalování a zpracování duplicitních požadavků a ověřte, že
modul pro publikování neobdržel žádný požadavek pro skutečný účet. Neprovádějte změnové sondy jen
proto, abyste zjistili, zda existuje nezdokumentovaná operace bez účinku.

## Procvičení a kontrola

Na základě výše uvedeného scénáře navrhněte postup o třech krocích: zobrazit koncept a
cíl člověku, zaznamenat schválení a poté naplánovat schválený obsah.
Nyní předpokládejme, že volání pro naplánování vyprší. Neposílejte naslepo druhý zápis:
nejprve zkontrolujte existující příspěvek a smlouvu poskytovatele pro opakování požadavků. Samotný prompt
schválení nevynucuje; musí je vynucovat vrstva zásad nebo samostatné přihlašovací údaje.
Pomocí vrstvy zásad nebo samostatných přihlašovacích údajů.

Pokud požadavek na zjištění pouze pro čtení selže, zkontrolujte dokumentaci poskytovatele k ověřování a
protokolu. Nezkoušejte oprávnění publikováním na skutečný
účet. Bez zdokumentovaného sandboxu zůstaňte u teoretického cvičení.

## Shrnutí

- Krok publikování se přesunul z prohlížeče do stejné konverzace, ve které se píše obsah, a zvyk nejprve vytvářet koncept ponechává člověka v procesu. Je důležité přesně chápat, co to znamená: koncept je zvyk, nikoli hranice. Stejné přihlašovací údaje mohou příspěvek naplánovat nebo publikovat, takže každý, kdo potřebuje skutečnou schvalovací bránu, ji musí vynucovat mimo rozhraní nástroje — pomocí samostatných přihlašovacích údajů nebo vrstvy zásad před serverem.
- Rozdíly mezi jednotlivými sítěmi — požadavky na média, řetězení příspěvků, ovládací prvky odpovědí — se řeší jednou na serveru, nikoli v každém agentovi, který s ním komunikuje.
- Dodavatel dokumentuje integrace s několika klienty. Zda konkrétní
  integrace podporuje zjišťování podle aktuálního protokolu nebo CIMD, je třeba ověřit
  samostatně; zde nebylo ověřeno ani jedno.

## Reference

- [Publora MCP Server (zdroj)](https://github.com/publora/mcp-server)
- [Dokumentace Publora API a MCP](https://docs.publora.com)
- [Záznam v registru MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Specifikace MCP — autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Specifikace MCP — nástroje a anotace](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Co dál

- Předchozí volitelná případová studie: [Správa API](./apimsample.md)
- Zpět na: [Přehled případových studií](./README.md)
- Po případových studiích: [Pokročilá témata](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->