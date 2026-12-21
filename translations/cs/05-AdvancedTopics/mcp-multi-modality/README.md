# Vraťte multimodální obsah MCP

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17** a `mcp` **2.3.0**, připnutou v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá · Odhadovaná doba 60–120 minut**, bez započítání nastavení, stahování
a zřizování cloudových prostředků. Dokončete [Modul 09](../../09-CaseStudy/README.md),
a poté připravte [místní testovací prostředí](../README.md#run-and-validate).
Multimodální obsah kombinuje formáty, jako jsou text, obrázky a zvuk.
Typ MIME označuje formát obsahu, například `image/png`.
Podvržení požadavku na straně serveru (SSRF) způsobuje, že server načte nezamýšlenou
síťovou adresu.
Pulzně kódová modulace (PCM) představuje zvuk jako řadu digitálních vzorků.

## Cíle výuky

- Rozlišovat přenos obrázků/a zvuku od analýzy nebo generování modelem.
- Vracet více typovaných bloků obsahu z jednoho nástroje.
- Zachovávat typy MIME a ověřovat velikost a původ datové části.
- Navrhnout přístupnou textovou alternativu pro netextový výstup.

## Spuštění příkladu

Nástroj `media_preview` v [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
vrací skutečný `CallToolResult` obsahující text, obrázek PNG kódovaný v base64 a
krátký soubor PCM WAV. SDK serializuje `mimeType` a povinné
`resultType: "complete"` pole.

Média jsou výslovně **syntetická**: : jde o obrázek o velikosti jednoho pixelu a 0,1 sekundy
ticha. Nejde o tvrzení, že proběhlo porozumění obrázku, rozpoznávání řeči ani živé
generování poskytovatelem. Doprovodný text přesně popisuje vrácený obsah.

V `05-AdvancedTopics`, spusťte:

```powershell
python -m pytest tests\test_advanced.py -q
```

Oficiální klient SDK zavolá nástroj; test dekóduje vrácený obrázek
a soubor WAV, ověří signaturu PNG a přečte počet zvukových snímků. Chcete-li
server prozkoumat interaktivně, nakonfigurujte hostitele MCP tak, aby spouštěl
`samples\advanced_server.py` ve stejném prostředí Pythonu.
Očekávejte souhrn úspěšných/neúspěšných testů pytestu; úspěšný test potvrzuje datové části této přípravné sady,
nikoli to, že jim model rozumí. Pokud `mcp` nelze importovat,
aktivujte prostředí v [nastavení modulu](../README.md#run-and-validate).

## Hranice analýzy a generování

Bloky obsahu MCP přenášejí typovaná data. Poskytovatel však stále musí provádět analýzu obrázků,
přepis nebo syntézu. Použijte nakonfigurované nasazení, které
podporuje danou modalitu a její zdokumentované API. Nepředpokládejte, že libovolný chatovací model nebo model
Responses podporuje generování zvuku nebo obrázků.

Lekce [o přímém poskytovateli](../mcp-sampling/README.md) ukazuje izolaci přihlašovacích údajů
a vkládání poskytovatele pomocí otestovaného nástroje pro generování textu. Při přidávání
poskytovatele médií dodržujte stejné hranice: otestujte přesný tvar požadavku, schopnosti
modelu/a nasazení, převod odpovědi i cestu zpracování chyb. Místní
příklad neověřuje živou analýzu ani generování obrázků či zvuku; tyto funkce
vyžadují nakonfigurovaného poskytovatele.

## Zabezpečení a použitelnost

Povolte pouze podporované typy MIME a dekódujte/a ověřujte datové části před zpracováním.
Nastavte limity pro kódovanou velikost, dekódované rozměry, délku zvuku a náklady poskytovatele. Nenačítejte libovolné cesty ani nesledujte adresy médií dodané modelem bez
autorizace a ochrany proti SSRF. Nedůvěryhodné kodeky podle potřeby
kontrolujte nebo izolujte
v rámci svého nasazení.

S vloženým textem a přepsanou řečí zacházejte jako s nedůvěryhodným vstupem. Mohou obsahovat
pokyny, ty však nemají přednost před zásadami aplikace.
Citlivá média neukládejte do protokolů a před odesláním externímu poskytovateli si vyžádejte souhlas. Vraťte smysluplnou textovou alternativu a podle potřeby zachovejte
uvedení zdroje a časová razítka.
v příslušných případech.

## Cvičení

Nahraďte syntetický obrázek povoleným místním testovacím souborem. Přidejte limit velikosti
a testy pro neplatnou datovou část a typ MIME. Poté navrhněte nástroj pro přepis
řeči využívající poskytovatele s výslovnými požadavky na uchovávání dat a schvalování;
neoznačujte jej za ověřený, dokud neotestujete živé API.

## Kontrola a shrnutí

Znamená přijetí bloku obsahu PNG, že model obrázek interpretoval? Ne.
MCP přenáší typovaný obsah; analýzu provádí samostatný model nebo poskytovatel.
Testovací sada obsahuje jeden syntetický pixel, ticho a textovou
alternativu, která je popisuje.

## Co dál

**Předchozí:** [integrace](../mcp-integration/README.md) ·
**Další:** [výslovný kontext](../mcp-root-contexts/README.md).
Chcete-li si zopakovat autorizaci, vraťte se k [lekci OAuth ve fázi 3.](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->