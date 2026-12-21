# Strategie nasazení

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
V této fázi se zabalí [sdílená lokální aplikace](../solution/README.md), a poté se
definuje samostatné cvičení pro ověření nasazení na vzdáleném prostředí.
Vyhraďte si 45–90 minut, bez započítání přípravy a zřizování prostředků. Nejprve si přečtěte
[testování](../08-Testing/README.md) Nejprve. Sestavení volitelného obrazu vyžaduje
Docker; skutečný přístup k databázi vyžaduje laboratoř 04. Nasazení na vzdálené prostředí je návrhové
cvičení, které vyžaduje další implementaci a schválené prostředky Azure.

## Cíle výuky

- Zabalit server pomocí vícestupňového sestavení kontejneru.
- Naplánovat nasazení do Azure Container Apps se zabezpečenou sítí.
- Nakonfigurovat dostupnost a obnovu PostgreSQL.
- Navrhnout nasazovací kanály a schvalovací brány pro propagaci.
- Škálovat podle naměřených limitů prostředků.
- Monitorovat nasazení a procvičit návrat k předchozí verzi.

## Zabalte aplikaci stdio

Přečtěte si [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) a
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Sestavení používá CPython 3.13.17,
instaluje připnuté přímé závislosti do virtuálního prostředí ve fázi sestavení
a do výsledného obrazu, který neběží jako root, kopíruje pouze zdrojové soubory potřebné za běhu. Vylučuje `.env`,
testovací soubory, mezipaměti a lokální virtuální prostředí.

Na počítači, kde jste se rozhodli nainstalovat Docker, spusťte `solution`:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Druhý příkaz spustí proces stdio, který čeká na klienta MCP. Nezveřejňuje
port ani nevytváří službu HTTP. Nechte jej spustit kompatibilním hostitelem
`docker run --rm --interactive` s předáváním proměnných prostředí nebo mu posílejte požadavky
prostřednictvím testovacího klienta. Nepoužívejte pseudo-TTY, který může narušit rámování stdio.

Databázová trasa musí být dostupná **z kontejneru**; kontejner
`localhost` není naslouchací služba PostgreSQL hostitele. Použijte schválené privátní
připojení a správné nastavení TLS. Nesdílejte databázi se všemi síťovými rozhraními
jen proto, aby se příklad mohl připojit.

Nástroje pro/schéma/sales nevyžadují přihlašovací údaje poskytovatele. Vyhledávání v kontejneru
navíc vyžaduje schválené neinteraktivní přihlašovací údaje Entra nebo
spravovanou identitu na vhodném hostiteli. Přihlášení vývojáře k Azure CLI na hostiteli
se automaticky nepřenese do obrazu. Nikdy nevkládejte přihlašovací údaje do vrstev.

Sestavte, spusťte a prohledejte kontejner ve svém prostředí. Syntakticky platný
Dockerfile nedokazuje, že základní obraz, binární balíčky wheel nebo síť kontejneru
budou fungovat na každé platformě.

## Navrhněte nasazení do vzdáleného Container Apps

Azure Container Apps očekává úlohu s naslouchací službou pro vstupní provoz; proces/stdio
není síťový server. Nenasazujte tento obraz za veřejný vstupní bod a
netvrďte, že jde o funkční koncový bod MCP. **Vstupní bod** je trasa, kterou síťové
požadavky vstupují do služby; **naslouchací služba** tyto požadavky přijímá na portu.

V rámci cvičení s rozšířením pro vzdálený provoz nejprve implementujte a otestujte
[hranici autorizace HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Použijte aktuální bezstavovou aplikaci Streamable HTTP z oficiální sady SDK s identitou
vymezenou pro konkrétní požadavek. Metadata autorizace ponechte veřejná, jak se vyžaduje, a chraňte trasy nástrojů;
a ověřujte Host/a Origin na příslušné vrstvě. Nepoužívejte afinitu připojení, soubor cookie relace
ani identifikátor tenanta globální pro instanci k přenášení oprávnění.

Pomocí schválených nástrojů Azure a zkontrolované šablony infrastruktury:

1. Vyberte zamýšlené předplatné/skupinu prostředků, oblast, privátní síť,
   registr a rozpočet. Před vytvořením prostředků navrhované změny zkontrolujte.
1. Sestavte/a prohledejte obraz pro rozšíření s ověřením HTTP; zaznamenejte jeho neměnný
   digest, vyřešení závislostí, revizi zdrojového kódu a důkazy o protokolu.
1. Zřiďte PostgreSQL Flexible Server s privátním připojením a TLS,
   povolte schválenou verzi rozšíření pgvector a oddělte identity pro zřizování,
   načítání dat a běhový provoz pouze pro čtení.
1. Nakonfigurujte spravovanou identitu pro přístup k Azure OpenAI a odkazy na tajné kódy pro
   všechny zbývající přihlašovací údaje. Neukládejte připojovací řetězce do správy zdrojového kódu.
1. Nakonfigurujte naslouchací službu Container Apps,/cílový port, explicitní zásady vstupního provozu,
   časové limity požadavků, limity prostředků a metadata autorizačního serveru.
1. Nasaďte do omezeného testovacího prostředí a proveďte testy protokolu, tokenů,
   Origin/Host, izolace tenantů, rušení a selhání závislostí.
1. Propagujte nasazení až po úspěšném dokončení těchto kontrol; předchozí obraz/a konfiguraci
   si ponechte pro návrat k předchozí verzi. Nepoužívané prostředky cvičení odstraňte schváleným postupem.

Jde o úkoly řízené operátorem, nikoli o příkazy ke zřizování prostředků, které se skutečně vykonají, ani o
šablonu infrastruktury připravenou pro produkční prostředí. Výchozí testy laboratoře nevytvářejí žádné prostředky Azure ani zpoplatněné
nasazení.

## Omezte škálování a zajistěte dostupnost

Celkový možný počet připojení stanovte jako **počet replik krát maximum fondu**,
a ponechte rezervu pro správu, migrace a načítání dat. Škálujte na základě
naměřené souběžné zátěže, čekání na připojení z fondu, latence a kvóty poskytovatele, nikoli pouze
podle počtu procesorů. Po omezení rychlosti poskytovatelem nebo převzetí databáze zamezte bouřlivému opakování požadavků.

Povolte požadovanou vysokou dostupnost PostgreSQL organizace (HA),
obnovu k určitému okamžiku,
okno údržby a uchovávání záloh. Ověřte obnovu a převzetí služeb při selhání
vůči skutečné úrovni služby; vysoká dostupnost nezaručuje správné fungování aplikace.
Transakce aplikace určené pouze pro čtení stále vyžadují bezpečné zásady opakování
a rušení.

## Definujte nasazovací kanál

Pomocí CI nainstalujte/aplikaci, otestujte ji, načtěte konfiguraci SQL,/sestavte a prohledejte
obraz a publikujte neměnný artefakt. Nasazení ponechte v chráněné fázi
s výslovným schválením prostředí, omezenou identitou a kritérii návratu k předchozí verzi.
Nepředávejte chráněné tajné údaje úlohám, které spouštějí nedůvěryhodný kód.

Po nasazení monitorujte míru chyb nástrojů, latenci p95, čekání na připojení k databázi z fondu,
omezování rychlosti poskytovatelem a odmítnutí kvůli izolaci úložiště. Znovu ověřte revizi protokolu
přímo na skutečném vstupním bodě; lokální test sady SDK nedokazuje chování brány.

## Procvičení

Sepište záznam o přijetí nasazení do testovacího prostředí: revizi zdrojového kódu, digest obrazu,
nastavení služby, vystavitele ověřovacích údajů/cílovou skupinu/rozsahy, roli databáze, počet replik
a limity připojení, provedené negativní testy, důkazy o obnově a osobu odpovědnou za návrat k předchozí verzi.
Nasazení neoznačujte za připravené pro produkční prostředí, dokud nebudou dokončeny požadované
kontroly.

Ověřte své porozumění: dodaný obraz komunikuje přes stdio a nemá
naslouchací službu HTTP. Samotný veřejný vstupní bod z něj neudělá ověřený server MCP.

## Volitelné: proveďte stejné volání na dvou skutečných replikách

[Proveďte stejné volání na dvou skutečných replikách](two-replicas/README.md) (45–60 min)
spustí dva samostatné serverové procesy za proxy s cyklickým rozdělováním požadavků a jedním
sdíleným úložištěm. Během sekvence restartujete repliku, bezpečně zopakujete požadavek s
klíčem operace, sledujete jednu trasu W3C napříč oběma replikami a naměřené
počty převedete na vstupy pro výpočet nákladů. Šablona Azure Container Apps je volitelná a
má omezený rozpočet; hodnocené kontroly se spouštějí lokálně.

## Co jste se naučili

Balení, síťové obsluhování, ověřování a cloudový provoz jsou různé
úkoly. [Předchozí: integrace VS Code](../09-VS-Code/README.md) |
[Další: monitorování](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->