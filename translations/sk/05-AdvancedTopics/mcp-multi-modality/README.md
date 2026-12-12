# Vrátenie multimodálneho obsahu MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0**, , pripnuté v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. fáza · Pokročilá · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md),
a potom pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Multimodálny obsah kombinuje formáty, ako sú text, obrázky a zvuk.
Typ MIME identifikuje formát obsahu, napríklad `image/png`.
falšovanie požiadaviek na strane servera (SSRF) spôsobuje, že server načíta neúmyselne zvolený
cieľ v sieti.
Pulzná kódová modulácia (PCM) reprezentuje zvuk ako sériu digitálnych vzoriek.

## Ciele učenia

- Rozlišovať prenos obrázkov/a zvuku od analýzy alebo generovania modelom.
- Vrátiť z jedného nástroja viacero blokov obsahu s typmi.
- Zachovať typy MIME a overovať veľkosť a pôvod obsahu.
- Navrhnúť prístupnú textovú alternatívu k netextovému výstupu.

## Spustenie príkladu

Nástroj `media_preview` v súbore [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
vracia skutočný `CallToolResult` obsahujúci text, PNG zakódovaný v base64 a
krátky súbor WAV s PCM. SDK serializuje `mimeType` aj povinné
`resultType: "complete"` pole.

Médiá sú výslovne **syntetické**: jednopixelový obrázok a 0,1 sekundy
ticha. Nejde o tvrdenie, že obrázok bol pochopený, reč rozpoznaná ani že obsah vygeneroval živý
poskytovateľ. Sprievodný text presne opisuje vrátený obsah.

V `05-AdvancedTopics`, spustite:

```powershell
python -m pytest tests\test_advanced.py -q
```

Oficiálny klient SDK zavolá nástroj; test dekóduje vrátený obrázok
a súbor WAV, skontroluje signatúru PNG a prečíta počet zvukových snímok. Ak chcete server preskúmať interaktívne, nakonfigurujte hostiteľa MCP tak, aby spúšťal
s rovnakým prostredím Pythonu.
`samples\advanced_server.py` s rovnakým prostredím Pythonu.
Očakávajte súhrn úspešných/a neúspešných testov pytest; úspešný test potvrdzuje, že táto testovacia vzorka obsahuje
tieto údaje, nie to, že im model rozumie. Ak `mcp` nemožno importovať,
aktivujte prostredie podľa pokynov v [nastavení modulu](../README.md#run-and-validate).

## Hranice analýzy a generovania

Bloky obsahu MCP prenášajú údaje s určeným typom. Poskytovateľ však stále musí vykonať analýzu obrázka,
transkripciu alebo syntézu. Použite nakonfigurované nasadenie, ktoré
podporuje danú modalitu a jej zdokumentované API. Nepredpokladajte, že každý chatovací model alebo model
Responses podporuje generovanie zvuku alebo obrázkov.

Lekcia o [priamom poskytovateľovi](../mcp-sampling/README.md) ukazuje izoláciu prihlasovacích údajov
a vkladanie poskytovateľa pomocou otestovaného nástroja na generovanie textu. Uplatnite
tieto hranice pri pridávaní poskytovateľa médií: otestujte presný tvar požiadavky,
možnosti modelu/a nasadenia, konverziu odpovede aj spracovanie chýb. Lokálny
príklad netestuje analýzu ani generovanie obrázkov či zvuku v reálnom čase; na to
je potrebný nakonfigurovaný poskytovateľ.

## Bezpečnosť a použiteľnosť

Povoľte iba podporované typy MIME a dekódujte/a overte obsah pred spracovaním.
Stanovte limity veľkosti zakódovaného obsahu, rozmerov dekódovaných obrázkov, dĺžky zvuku a nákladov na poskytovateľa.
Nenačítavajte ľubovoľné cesty ani nenasledujte adresy URL médií dodané modelom bez
autorizácie a opatrení na ochranu pred SSRF. Podľa potreby svojho nasadenia kontrolujte nedôveryhodné kodeky alebo ich izolujte
.

S vloženým textom a prepísanou rečou zaobchádzajte ako s nedôveryhodným vstupom. Môžu obsahovať
pokyny, no tie nemajú prednosť pred pravidlami aplikácie.
Citlivé médiá nezapisujte do logov a pred odoslaním externému poskytovateľovi si vyžiadajte súhlas. Vráťte zmysluplnú textovú alternatívu a zachovajte
priradenie k zdroju a časové značky, ak je to relevantné.
Zachovajte priradenie k zdroju a časové značky, ak je to relevantné.

## Cvičenie

Nahraďte syntetický obrázok lokálnou testovacou vzorkou z povoleného zoznamu. Pridajte limit veľkosti a testy pre neplatný obsah a typ MIME. Potom navrhnite
nástroj na transkripciu
využívajúci poskytovateľa, s výslovnými požiadavkami na uchovávanie údajov a schvaľovanie
; neoznačujte ho za overený, kým nevyskúšate živé API.

## Kontrola a zhrnutie

Znamená prijatie bloku obsahu PNG, že model obrázok interpretoval? Nie.
MCP prenáša obsah s určeným typom; analýzu vykonáva samostatný model alebo
poskytovateľ. Testovacia vzorka obsahuje jeden syntetický pixel, ticho a textovú
alternatívu, ktorá ich opisuje.

## Čo ďalej

**Predchádzajúce:** [integrácia](../mcp-integration/README.md) ·
**Nasledujúce:** [explicitný kontext](../mcp-root-contexts/README.md).
Ak si chcete zopakovať autorizáciu, vráťte sa k [lekcii OAuth vo fáze 3.](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->