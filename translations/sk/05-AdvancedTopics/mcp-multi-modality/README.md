# Vrátenie multimodálneho obsahu MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0**, obe verzie pripnuté v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. fáza · Pokročilé · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a prípravy cloudového prostredia. Dokončite [Modul 09](../../09-CaseStudy/README.md),
a potom pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Multimodálny obsah kombinuje formáty, ako sú text, obrázky a zvuk.
Typ MIME označuje formát obsahu, napríklad `image/png`.
Falšovanie požiadaviek na strane servera (SSRF) spôsobí, že server načíta nechcené
sieťové miesto určenia.
Pulzná kódová modulácia (PCM) predstavuje zvuk ako sériu digitálnych vzoriek.

## Ciele vzdelávania

- Rozlišovať prenos obrázkov/zvuku od analýzy alebo generovania modelom.
- Vrátiť viacero blokov obsahu s typovými údajmi z jedného nástroja.
- Zachovať typy MIME a overovať veľkosť a pôvod dátového obsahu.
- Navrhnúť prístupnú textovú alternatívu k netextovému výstupu.

## Spustenie príkladu

Nástroj `media_preview` v súbore [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
vracia skutočný objekt `CallToolResult` obsahujúci text, PNG zakódovaný v base64 a
krátky súbor WAV vo formáte PCM. SDK serializuje `mimeType` a povinné
`resultType: "complete"` pole.

Médiá sú výslovne **syntetické**: jednopixelový obrázok a 0,1 sekundy
ticha. Nejde o tvrdenie, že systém rozumie obrázkom, rozpoznáva reč alebo vykonáva živé
generovanie poskytovateľom. Sprievodný text presne opisuje, čo sa vrátilo.

Z adresára `05-AdvancedTopics`, spustite:

```powershell
python -m pytest tests\test_advanced.py -q
```

Klient oficiálneho SDK zavolá nástroj; test dekóduje vrátený obrázok
a súbor WAV, skontroluje signatúru PNG a zistí počet zvukových snímok. Ak chcete preskúmať
server interaktívne, nakonfigurujte svoj hostiteľ MCP tak, aby spúšťal
`samples\advanced_server.py` s použitím rovnakého prostredia Python.
Očakávajte súhrn úspešných a/neúspešných testov pytest; úspešný test potvrdzuje
payloady tejto testovacej vzorky, nie to, že im model rozumie. Ak `mcp` nemožno importovať,
aktivujte prostredie z [nastavenia modulu](../README.md#run-and-validate).

## Hranice analýzy a generovania

Bloky obsahu MCP prenášajú typované údaje. Poskytovateľ musí aj naďalej vykonávať analýzu
obrázkov, prepis alebo syntézu zvuku. Používajte nakonfigurované nasadenie, ktoré
podporuje danú modalitu a jej zdokumentované API. Nepredpokladajte, že každý chatovací alebo
model Responses podporuje generovanie zvuku alebo obrázkov.

Lekcia [o priamom poskytovateľovi](../mcp-sampling/README.md) ukazuje izoláciu prihlasovacích údajov
a vkladanie poskytovateľa pomocou otestovaného nástroja na generovanie textu. Tieto
hranice uplatnite pri pridávaní poskytovateľa médií: otestujte presný tvar požiadavky,
modelu/možnosti nasadenia, konverziu odpovede a cestu spracovania chýb. Lokálny
príklad netestuje živú analýzu ani generovanie obrázkov alebo zvuku; tieto funkcie
vyžadujú nakonfigurovaného poskytovateľa.

## Bezpečnosť a použiteľnosť

Povoľte iba podporované typy MIME a dekódujte/a overujte payloady pred spracovaním.
Nastavte limity veľkosti zakódovaných dát, rozmerov dekódovaných obrázkov, dĺžky zvuku a nákladov na poskytovateľa.
Neotvárajte ľubovoľné cesty ani nesledujte adresy URL médií poskytnuté modelom bez
autorizácie a ochrany proti SSRF. Nedôveryhodné kodeky podľa potreby skenujte alebo izolujte
v rámci svojho nasadenia.

Vložený text a prepísanú reč považujte za nedôveryhodný vstup. Môžu obsahovať
pokyny, tie však nemajú prednosť pred pravidlami aplikácie.
Citlivé médiá nezaznamenávajte do protokolov a pred odoslaním externému poskytovateľovi získajte súhlas.
Vráťte zmysluplnú textovú alternatívu a podľa potreby zachovajte informácie o pôvode zdroja
a časové značky.

## Precvičenie

Nahraďte syntetický obrázok lokálnou testovacou vzorkou z povoleného zoznamu. Pridajte limit veľkosti
a testy pre neplatný payload a typ MIME. Potom navrhnite
nástroj na prepis založený na poskytovateľovi s výslovnými požiadavkami na uchovávanie údajov a schvaľovanie
; neoznačujte ho za overený, kým nevyskúšate živé API.

## Kontrola a zhrnutie

Znamená prijatie bloku obsahu PNG, že model obrázok interpretoval? Nie.
MCP prenáša typovaný obsah; samostatný model alebo poskytovateľ vykonáva
analýzu. Testovacia vzorka obsahuje jeden syntetický pixel, ticho a textovú
alternatívu, ktorá ich opisuje.

## Čo ďalej

**Predchádzajúca lekcia:** [integrácia](../mcp-integration/README.md) ·
**Nasledujúca lekcia:** [explicitný kontext](../mcp-root-contexts/README.md).
Ak si chcete zopakovať autorizáciu, vráťte sa k [lekcii OAuth v 3. fáze](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->