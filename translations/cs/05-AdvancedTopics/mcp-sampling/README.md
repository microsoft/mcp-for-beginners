# Volání modelu přímo

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, a
`azure-identity` **1.27.1**, připnuté v souboru [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minut**, bez času na nastavení, stahování
a zřizování cloudových prostředků. Dokončete [modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Poskytovatel modelu poskytuje službu, která generuje odpovědi modelu.
Responses API je rozhraní poskytovatele, které se zde používá k vyžádání generování.

## Cíle výuky

- Zvolit parametry generování pro extrakci, vysvětlení a brainstorming.
- Omezit velikost vstupu a výstupu, latenci i náklady.
- Integrovat se přímo s poskytovatelem namísto zastaralého MCP Sampling.
- Rozlišovat mezi cíli reprodukovatelnosti a zárukami, které služba modelu neposkytuje.
- Udržovat schvalování člověkem a přihlašovací údaje poskytovatele mimo nedůvěryhodný vstup modelu.

## Architektura

Server [pro generování](../../../../05-AdvancedTopics/samples/generation_server.py) zpřístupňuje nástroj `generate`
prostřednictvím oficiální sady SDK MCP. Volá nakonfigurované nasazení modelu Microsoft Foundry
prostřednictvím rozhraní Responses API kompatibilního s OpenAI. MCP přenáší
požadavek na nástroj a výsledek; nevybírá ani nespouští model.

| Úloha | Úroveň uvažování | Maximální počet výstupních tokenů |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Jde o předvolby aplikace, nikoli o pole MCP nebo univerzálně podporované parametry
modelu. Tento příklad používá úroveň uvažování GPT-5 prostřednictvím Responses API;
vyberte nasazení, které podporuje obojí. Vyšší úroveň může zvýšit latenci a využití
tokenů pro uvažování. Limit `max_output_tokens` zahrnuje tokeny pro uvažování i
viditelný výstup, takže odpověď může být neúplná, pokud je rozpočet příliš malý.
Nepodporované parametry musí vyvolat viditelnou chybu; neopakujte požadavek potichu u jiného
modelu ani neodebírejte omezení.

Úroveň uvažování řídí, nakolik model uvažuje; nejde o parametr
náhodnosti a **nezaručuje deterministický výstup**. Změny verze poskytovatele
infrastruktury a nedeterministické operace mohou změnit odpovědi.
Pokud je to podporováno, připněte verzi nasazení, zaznamenejte vstupy hodnocení a identifikátory
poskytovatele a porovnávejte metriky kvality místo slibů o reprodukci
výstupu bajt po bajtu.

## Spuštění s vaším nasazením

Volání nakonfigurovaného modelu může být zpoplatněno; použijte autorizované nasazení
a dodržujte rozpočet.

V adresáři `05-AdvancedTopics`nainstalujte připnuté závislosti, přihlaste se pomocí
`az login`a nastavte koncový bod a **skutečný název vašeho nasazení**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Koncový bod musí používat HTTPS a končit na `/openai/v1/`. `DefaultAzureCredential`
získává token pro službu Foundry; do argumentu nástroje se nevkládá žádný klíč API ani přístupový token uživatele.
Udělujte pouze požadovanou roli pro vyvolání modelu.
Tento proces se standardním vstupem a výstupem spusťte z hostitele MCP nebo hostitele nakonfigurujte, aby jej spouštěl.
Neposílejte volné textové výzvy obsahující přihlašovací údaje ani osobní údaje.

Server ověřuje délku vstupu a výčet úloh, předává explicitní
nasazení a omezenou předvolbu a odmítá neúplné nebo prázdné odpovědi
poskytovatele. Chyby poskytovatele se projeví jako selhání nástroje MCP, nikoli jako vymyšlená
odpověď. Než přidáte automatické opakování
zpoplatněné operace, zkontrolujte zásady zpracování chyb a opakování.

## Testování bez přístupu ke cloudu

```powershell
python -m pytest tests\test_providers.py -q
```

Testy vkládají napodobení poskytovatele a ověřují skutečné parametry požadavku SDK,
zpracování neúplných odpovědí a předávání chyb. Neověřují živé
generování ve Foundry, které vyžaduje nakonfigurované nasazení a přihlašovací údaje.
Testy s napodobeným poskytovatelem nepotvrzují regionální dostupnost, podporu modelu ani
živou autorizaci.

## Lidská kontrola

Nastavení generování neznamená souhlas a volání modelu není zdarma. Oddělujte tři
záležitosti:

| Záležitost | Kde se probírá |
| --- | --- |
| **Náklady**: omezit počet tokenů, latenci, souběžnost a výdaje u poskytovatele | [Škálování: limity nákladů poskytovatele](../mcp-scaling/README.md) a výše uvedené předvolby |
| **Souhlas**: schválit před odesláním zpráv, utrácením peněz nebo úpravou dat nástrojem | [Bezpečnostní postupy: posouzení požadavku nástroje](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Chybějící vstup**: server potřebuje od uživatele necitlivou hodnotu | [Požadavky s více koly, část 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Část 3.18 použijte pouze ke zjištění chybějícího vstupu. Server vrátí
`resultType: "input_required"` s požadavkem na vyžádání údajů a klient
zopakuje původní volání s odpovědí uživatele. Tato odpověď je vstup, nikoli
schválení utracení peněz, a nejde o MCP Sampling: tato lekce volá přímo
poskytovatele modelu.
Pro provozní protokoly používejte stderr nebo OpenTelemetry; pokud spravujete protokolování
protokolu, respektujte nastavení volajícího pro jednotlivý požadavek
`io.modelcontextprotocol/logLevel` a nevytvářejte žádný záznam protokolu, pokud toto nastavení chybí.

## Cvičení

Přidejte otestovanou předvolbu pro shrnutí s menším rozpočtem výstupu. Vyhodnoťte ji
na stejných vstupech jako `explain`, změřte latenci a kvalitu odpovědí a
zaznamenejte verzi nasazení. Vysvětlete, proč změna úrovně uvažování nezaručuje
správnost ani determinismus.

## Poznámka ke starší verzi

MCP Sampling je zastaralé v `2026-07-28`; nové implementace by měly volat
přímo rozhraní API poskytovatelů. Při údržbě kompatibility používají požadavky na sampling
MRTR, nikoli nevyžádaná `sampling/createMessage` volání. Do příkladu nepřidávejte
možnost samplingu.

## Kontrola a shrnutí

Zaručuje nastavení úrovně uvažování na `none` stejnou odpověď pokaždé?
Ne. Nasazení a poskytovatel mohou stále vytvářet různé odpovědi. MCP přenáší
požadavek na nástroj; generování provádí nakonfigurovaný poskytovatel a sám musí vynucovat
vlastní řízení přístupu a nákladů.

## Odkazy

- [Zastaralé funkce](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Koncový bod Foundry kompatibilní s OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Co dál

**Předchozí:** [směrování](../mcp-routing/README.md) ·
**Další:** [škálování](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->