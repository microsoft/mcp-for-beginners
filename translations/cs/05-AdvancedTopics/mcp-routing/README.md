# Směrování požadavků nástrojů MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17** a `mcp` **2.3.0** z modulu
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minut**, bez započítání nastavení, stahování
a zřizování cloudových prostředků. Dokončete [Modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Směrování vybírá cíl, který zpracuje požadavek.
Zpětný tlak zpomaluje nebo odmítá novou práci, když služba dosáhne své kapacity.
Idempotentní operaci lze opakovat, aniž by došlo k dalšímu účinku.

## Cíle výuky

- Implementovat směrování podle obsahu ke známým službám.
- Rozlišovat směrování aplikace od směrování podle metody HTTP/názvu.
- Plánovat vyvažování zátěže s využitím lhůt, kontrol stavu a zpětného tlaku.
- Použít autorizaci před výběrem backendu.

## Spuštění příkladu

Tento [pokročilý server](../../../../05-AdvancedTopics/samples/advanced_server.py) zpřístupňuje
`route_query` nástroj prostřednictvím oficiálního MCP SDK. Jeho výčet témat vybírá
jeden ze dvou známých backendů, `weather` nebo `security`a vrací text i
identifikátor zdroje. Nepodporované cíle neprojdou ověřením schématu.

Z `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klient vypisuje zjištěné informace o protokolu a dokumenty s testovacími daty; ne
volá `route_query`. Test nástroj zavolá s `security` a ověří, že
výsledek `source` je `security`; ověří také, že libovolná adresa URL je
odmítnuta. Očekávejte souhrn úspěšných/a neúspěšných testů pytest. Pokud nelze importovat `mcp` ,
aktivujte prostředí popsané v části [nastavení modulu](../README.md#run-and-validate).

Most [Foundry Bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
ukazuje model, který vybírá tento nástroj, s výslovným seznamem povolených položek a schválením
před provedením volání hostitelem. Model nemůže zadat libovolnou adresu URL
cíle ani změnit, které nástroje jsou povolené.

## Vrstvy směrování

| Vrstva | Odpovědnost |
| --- | --- |
| HTTP přenos MCP | Přiřadit `Mcp-Method`/`Mcp-Name` k operaci |
| Zásady aplikace | Ověřit identitu, oprávnění, vstupy a cíle |
| Směrovač obsahu | Vybrat způsobilý backend pro požadované téma |
| Vyvažovač zátěže | Vybrat zdravou repliku v rámci autorizovaného backendu |
| Klient poskytovatele | Omezit požadavky; používat přihlašovací údaje specifické pro službu |

Směrovací hlavičky nejsou tvrzením o identitě. Nepoužívejte hlavičky vytvořené modelem
k obcházení zásad. Téma nebo název dokumentu vybírá kontext, nikoli oprávnění.

## Bezpečné škálování rozhodování

Před zavedením klasifikátoru založeného na modelu používejte výslovná pravidla směrování.
Měřte chybovost klasifikátoru, latenci a náklady na označených dotazech. Pokud
klasifikátor nedokáže rozhodnout s jistotou, vraťte výslovnou odpověď o nepodporovaném požadavku
nebo požádejte o upřesnění prostřednictvím
[požadavku s více koly komunikace (MRTR)](../mcp-protocol-features/README.md). V rámci
MRTR server požádá o vstup a klient odešle nový požadavek s odpovědí.
Citlivá data tiše neposílejte jinému poskytovateli.

V rámci autorizovaného backendu používejte pro vyvažování naměřenou délku fronty, latenci a stav
služby. Omezte souběžnost a počet opakování; volání nástroje s vnějšími
vedlejšími účinky vyžaduje před převzetím jinou instancí idempotenci. Jističe musí oznámit
nedostupnou službu, nikoli vracet vymyšlené výsledky.

MCP už neposkytuje protokolovou relaci pro zachování afinity. Požadovaný
stav mezi voláními uložte do autorizovaného sdíleného backendu a předejte
[identifikátor vytvořený serverem](../mcp-root-contexts/README.md). Zjišťování a katalogy nástrojů
se nesmějí lišit podle připojení.

## Procvičení

Přidejte třetí téma na seznam povolených položek a otestujte jeho směrování i odmítnutí
libovolné adresy URL. Navrhněte backend se dvěma replikami a určete jeho lhůtu,
limit souběžnosti, zásady kontroly stavu a pravidla opakování. Místní příklad neměří
zátěž ani neověřuje distribuované převzetí při selhání; otestujte tyto vlastnosti ve svém
nasazení, než se na ně začnete spoléhat.

## Ověření a shrnutí

Může model v tomto příkladu vybrat libovolnou adresu URL backendu? Ne. Nástroj
přijímá pouze témata `weather` a `security` témata. Směrování vybírá cíl
po kontrole zásad; samotná volba směrování není autorizací.

## Co dál

**Předchozí:** [výslovný kontext](../mcp-root-contexts/README.md) ·
**Další:** [volat model přímo](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->