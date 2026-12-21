# Monitorování a observabilita

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Začněte telemetrií, kterou již generují
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) a [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Vyhraďte si 45–90 minut, bez času na instalaci a zřízení. Dokončete
[testování](../08-Testing/README.md); volitelné cloudové cvičení také vyžaduje
schválený prostředek Azure Monitor a samostatně nakonfigurovaný exportér.

## Cíle výuky

- Naplánovat integraci Application Insights.
- Navrhnout strukturované protokoly respektující soukromí.
- Shromažďovat smysluplné výkonnostní metriky.
- Nakonfigurovat užitečná upozornění.
- Vytvořit provozní řídicí panely.
- Připravit provozní postupy pro řešení incidentů.

## Pozorujte implementovaný lokální tok

Obal operace nástroje měří uplynulý čas pomocí monotónních hodin a
zaznamenává stabilní název nástroje a dobu trvání do stderr. Očekávaná selhání zaznamenává jako
typ; adaptéry/databázového poskytovatele redigují soukromé podrobnosti odpovědi z
chyby předávané nástroji. Proces nikdy nevypisuje diagnostiku do kanálu MCP
stdout.

`tool_finished` znamená, že operace skončila, **nikoli** že byla úspěšná. Korelujte
s `tool_failed` a výsledkem nástroje; počet dokončených událostí nepoužívejte jako metriku úspěšnosti. Produkční exportér by měl zaznamenávat explicitní omezený štítek
výsledku. Produkční exportér by měl zaznamenávat explicitní omezený
výsledek a korelaci požadavku v jedné události/rozsahu.

Nástroj pro vytváření reportů také zapisuje do stderr sanitizovaný počet řádků (`sales_summary row_count=N`)
prostřednictvím stejného protokolovacího nástroje pro operátory. Neodesílá oznámení protokolu protokolu,
protože možnost protokolování MCP je ve specifikaci 2026-07-28 zastaralá.
Požadavek, který dodává `io.modelcontextprotocol/logLevel` klíč metadat
stále nedostane žádné a nic se nemění na protokolování pro operátory ani se nenastavuje
trvalý stav protokolování.

Spusťte test komunikace, abyste toto chování pozorovali. Zachytí stderr serveru
a ověří, že stdout obsahuje pouze JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Jde o provozní signály, nikoli o trvalé úložiště událostí vhodné pro audit ani o
nezávislý důkaz autorizace. Do telemetrie nikdy nezahrnujte hodnoty SQL, nezpracované výzvy,
vektory, tokeny, DSN, zákaznická data ani citlivé výsledky nástrojů.

## Přidejte Application Insights jako samostatné cvičení

An **exportér** odesílá telemetrii z aplikace do služby observability.
Application Insights je služba Azure používaná v tomto volitelném cvičení.
A **histogram** seskupuje měření do rozsahů, což pomáhá znázornit jejich rozložení.

V prostředí Azure, pro které máte schválení, postupujte podle aktuálních pokynů
[Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
V samostatné revidované změně závislostí vyberte a připněte kompatibilní distribuci Azure Monitor
a nakonfigurujte ji jednou při spuštění procesu. Tato lokální aplikace
neinstaluje cloudový exportér ani nepředstírá odesílání telemetrie.

1. Určete schválený prostředek Application Insights a zásady uchovávání/a přístupu
   . Konfiguraci exportéru předejte prostřednictvím chráněného nastavení procesu.
1. Instrumentujte vstup a/výstup z nástroje, získávání spojení z fondu, provádění SQL a volání
   poskytovatele pomocí nadřazených a/podřízených rozsahů. Nezaznamenávejte příkazy databáze ani těla požadavků
   obsahující citlivé hodnoty.
1. Namapujte místní události/výsledků a dob trvání na čítače a histogramy s omezenými
   štítky nástroje,/stavu. Identifikátory/úložiště,/zákazníků a produktů ze štítků metrik vynechte.
1. Ověřte předávání kontextu při souběžných požadavcích a rušení; žádný uživatelský
   ani tenantový kontext nesmí zůstat připojený k opakovaně použitému spojení/nebo úloze.
1. Vygenerujte syntetický úspěch, zamítnuté úložiště, vypršení časového limitu a selhání poskytovatele.
   Ověřte příjem, redigování, vzorkování a chování při vyprázdnění/při ukončení.

Toto cvičení vyžaduje instalaci a konfiguraci exportéru a ověření,
že Application Insights přijímá události. Použijte aktuální
rozhraní API/exportéru SDK, který jste nainstalovali, místo kopírování spekulativní instrumentace.

## Vybírejte metriky, které odpovídají na provozní otázky

| Otázka | Signál | Co ověřit před nastavením upozornění |
| --- | --- | --- |
| Dostávají uživatelé reporty? | Volání podle nástroje/výsledky a míra chyb | Minimální počet požadavků a chybějící telemetrie |
| Je databáze přetížená? | Čekání na spojení z fondu a doba trvání příkazu | Počet replik, maximální velikost fondu a limit databázových spojení |
| Zpomaluje se vyhledávání? | Latence poskytovatele/Odpovědi 429 a doba trvání dotazu | Kvóta, velikost vektorového korpusu a plán indexu |
| Dochází k pokusům o narušení hranice? | Události zamítnutého úložiště/tokenu/a původu | Korelace a falešně pozitivní nálezy bez odhalení tajných údajů |
| Zhoršilo vydání výkon? | Porovnání latence/a chyb podle revize | Podobná skladba požadavků, časové okno a velikost vzorku |

Řídicí panel by měl zobrazovat objem požadavků, chyby, percentily latence, čekání
na databázi, omezování ze strany poskytovatele a revizi nasazení. Rozlišujte nulovou aktivitu
od chybějící telemetrie. Používejte naměřené základní hodnoty a cíle úrovně služeb,
nikoli vymyšlené procentuální/prahy latence převzaté z ukázky.

## Vytvořte použitelný postup řešení incidentů

U každého upozornění zaznamenejte dotčenou službu, závažnost, vlastníka, dotaz pro triáž,
bezpečné zmírnění dopadů, eskalační cestu a ověření obnovy.

Při zvýšeném počtu chyb nástrojů porovnejte výsledky nástrojů se selháními/fondu a poskytovatele.
U pomalých odpovědí rozlište získávání spojení z fondu, dobu databázových operací, dobu generování vkládání
a dobu na hostiteli/nebo bráně. V případě obav o izolaci omezte přístup schváleným procesem a
uchovejte sanitizované důkazy; nikdy nevypínejte RLS kvůli obnovení
dostupnosti.

Selhání exportéru nesmí být bez upozornění zaměněno za zdravou neaktivitu. Sledujte
selhání exportu a/vyprázdnění nezávisle a definujte omezené zásady zahazování/zpráv ve vyrovnávací paměti.
Přihlašovací údaje pro audit a monitorování musí mít minimální potřebná oprávnění a omezenou dobu uchovávání.

## Cvičení

Zachyťte lokálně úspěšné vytvoření reportu, zamítnuté úložiště a selhání závislosti
bez zaznamenávání soukromých argumentů. Na základě polí těchto událostí navrhněte řídicí panel a pravidlo upozornění.
V cloudovém cvičení pozorujte stejné syntetické případy
v zamýšleném prostředku.

Ověřte si, zda tomu rozumíte: `tool_finished` zahrnuje úspěšné i neúspěšné
operace. Samotné o sobě nemůže sloužit jako počítadlo úspěšných operací.

## Co jste se naučili

Telemetrie je užitečná, pokud zachovává hranice požadavků, soukromí a význam
výsledků. [Předchozí: nasazení](../10-Deployment/README.md) |
[Další: osvědčené postupy](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->