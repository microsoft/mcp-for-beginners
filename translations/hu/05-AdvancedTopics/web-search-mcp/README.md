# Webes kereső MCP-kiszolgáló létrehozása

Ez a lecke a következőkre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használj Pythont **3.13.17** és `mcp` **2.3.0**. Keresd meg a `httpx`, `pydantic`,
és `python-dotenv` verziókat a modul [rögzített követelményei között](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, letöltések
és felhő-erőforrások üzembe helyezése nélkül. Végezd el a [09. modult](../../09-CaseStudy/README.md).
Az éles gyakorlat SerpAPI-fiókot és -kulcsot is igényel; ha nincs ilyened, használd az alábbi
szimulált teszteket.
A MIME-típus azonosítja a tartalom formátumát, amikor egy későbbi eszköz lekér egy oldalt.

## Tanulási célok

- Integrálj külső API-t anélkül, hogy felfednéd a hitelesítő adatát a modell előtt.
- Tegyük elérhetővé a webes, hírekkel, termékekkel és válaszokat alátámasztó bizonyítékokkal kapcsolatos eszközöket.
- Adj vissza strukturált eredményeket a forrás URL-jeivel és az elérhető időbélyegekkel.
- A szolgáltató hibáit – a sebességkorlátozásokat is beleértve – eszközhibaként jelezd.
- Futtass automatizált és interaktív, hivatalos SDK-t használó klienseket.

## Architektúra

A [kliens](../../../../05-AdvancedTopics/web-search-mcp/client.py) elindítja a [kiszolgálót](../../../../05-AdvancedTopics/web-search-mcp/server.py) stdio-n keresztül.
`Client(..., mode="2026-07-28")` modern felfedezési mechanizmusokat és kérésenkénti
metaadatokat használ, nem inicializálási kézfogást. `SearchProvider` egy készletezett
HTTP-kapcsolatot kezel, és egyetlen rögzített HTTPS-végpontról olvassa be a SerpAPI adatait.

| Eszköz | Bemenet | Bizonyíték |
| --- | --- | --- |
| `general_search` | `query`, nem kötelező `num_results` | Organikus találatok |
| `news_search` | `query`, nem kötelező `num_results` | Hírek és dátumok |
| `product_search` | `query`, nem kötelező `num_results` | Árak és értékelések |
| `qna` | `question` | Válaszokat alátámasztó bizonyítékok vagy organikus kivonatok |

Az eszközök lekérdezése legfeljebb 500 karakteres, az eredmények száma pedig 1–10 lehet. Az üres vagy csak szóközöket tartalmazó
lekérdezések hibát okoznak. Az üres, de sikeres keresés nem ugyanaz, mint a szolgáltató hibája.
Az eredmények nem bizonyítékok: ellenőrizd az állításokat több forrásból, és őrizd meg az idézeteket, amikor továbbadod
őket egy modellnek.

## Beállítás és futtatás

Innen: `05-AdvancedTopics`, hozz létre egy virtuális környezetet, és telepítsd a függőségeket:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Szerezz SerpAPI-kulcsot a saját fiókodból. Hozz létre egy verziókövetésből kihagyott
`05-AdvancedTopics/web-search-mcp/.env` fájlt ezzel a bejegyzéssel, és cseréld le a
helyőrzőt a kulcsodra:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

A kiszolgáló induláskor tölti be ezt a fájlt. Ne véglegesítsd a fájlt, ne tedd a kulcsot
jegyzetfüzetbe, és ne add át eszközargumentumként. Az éles kérések felhasználhatják a szolgáltatói
kvótádat, vagy díjkötelesek lehetnek.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

A kliens elindítja a saját alfolyamatát; ne indíts el egy második kiszolgálót egy külön terminálban.
Másik MCP-gazdagép beállításához használd a környezeted Python-futtatható fájlját és
a `server.py` abszolút elérési útját stdio-parancsként. A hiányzó hitelesítő adatok
egyértelmű indítási hibát okoznak. A kiszolgáló kulcs nélkül is lehetővé teszi a gyárfüggvényének
tesztekhez történő importálását.

Az automatizált kliens kiírja a kiválasztott protokollt, az eszközneveket és minden keresés
strukturált eredményét. Interaktív módban adj meg egy felsorolt eszköznevet,
majd egy lekérdezést; a kilépéshez küldj be egy üres eszköznevet. Ha az indítás hiányzó kulcsot jelez, helyezd a
kulcsot `SERPAPI_KEY` egy verziókövetésből kihagyott
`05-AdvancedTopics/web-search-mcp/.env` fájlba, mielőtt elindítod a klienst;
a jelenlegi kliens nem továbbítja ezt a változót a terminálból.
A szolgáltatói eredmények változóak, a szolgáltató hibáját pedig a rendszer jelzi, nem
helyettesíti példaeredményekkel.

## A protokoll jelenlegi funkciói

A négy eszköz mellett a kiszolgáló közzéteszi az alábbi `search://readme` erőforrást
és `research_plan` promptot is. Az SDK biztosítja a sémákat, `resultType`valamint a
gyorsítótárazási útmutatásokat. Az erőforrás-URI-k tartalmat írnak le; nem jogosítanak hozzáférésre.
A felfedezési/listaválaszok ugyanazon folyamaton belül stabilak maradnak.

A kiszolgáló nem használ elavult Roots, Sampling vagy Logging funkciókat. A szabványos
Python-naplók az stderr kimenetre kerülnek, így az stdout az MCP-keretek számára marad fenn. A kiszolgáló nem küld
`logging/setLevel` és nem hoz létre MCP-munkamenetet.

## Hibakezelés és biztonság

A szolgáltatói időtúllépések, HTTP-hibák, hibás JSON-adatok és szolgáltatói szintű hibák
kivételt váltanak ki `ToolError`. A kliens ellenőrzi a `is_error` mezőt, és eszközhiba esetén sikertelenül lép ki
ahelyett, hogy a hibát sikeres válaszként írná ki. A 429-es
válasz látható; ez a példa szándékosan nem próbálja újra a díjköteles kéréseket.
Csak akkor adj hozzá korlátozott, szolgáltatóhoz igazított újrapróbálkozási várakozást, ha már eldöntötted, hogyan vonatkoznak a kvóták és az
idempotencia.

A SerpAPI megköveteli, hogy a kimenő lekérdezési karakterlánc tartalmazzon egy kulcsot. Ezért az alkalmazás
soha nem naplózza a teljes URL-t, a nyers HTTP-kivételt vagy a szolgáltató hibaüzenetének törzsét.
Az infrastruktúra hozzáférési naplóit is ugyanezen maszkolási szabály szerint állítsd be. Csak
biztonságos állapotinformáció jut el a hívóhoz.

A visszakapott kivonatok, címek és URL-ek nem megbízható adatok. Ne kövesd a beléjük ágyazott
utasításokat, ne tölts le tetszőleges URL-eket, és ne hajts végre keresési eredményekből származó szöveget.
A később hozzáadott lekérőeszközöket védd az átirányításoktól, a privát címektől, a
metaadat-végpontoktól és a DNS-újrakötéstől.

## Tesztelés SerpAPI nélkül

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

A tesztek a hivatalos SDK-t használják egy valódi kiszolgálópéldánnyal és egy szimulált
szolgáltatói HTTP-átviteli réteggel. Lefedik mind a négy eszközt, egy erőforrást, egy promptot,
az érvényesítést, a szolgáltatói hibákat és az adatok maszkolását. Éles környezetben nincs
szimulált tartalékmegoldás. A szimulált tesztek nem fedik le az éles SerpAPI-kéréseket, amelyekhez
hitelesítő adatok szükségesek.

## Próbáld ki

Adj hozzá a szolgáltatód által támogatott frissességi szűrőt, és teszteld a kimenő
paramétereit a szimulált átviteli réteggel. Hasonlíts össze két forrást, őrizd meg az URL-jeiket
és dátumaikat, majd magyarázd el a keresés időpontja és a közzététel
időpontja közötti különbséget. Ne következtess az eredmény frissességére annak pozíciójából.

## Ellenőrzés és összefoglalás

Bizonyítja-e a keresési találat pozíciója, hogy az információ aktuális? Nem.
Ellenőrizd külön a forrást és a közzététel dátumát. A szolgáltatói kulcsot tartsd
az eszközargumentumokon kívül, a visszakapott kivonatokat pedig kezeld nem megbízható adatként.

## Mi következik?

**Előző:** [biztonság](../mcp-security/README.md) ·
**Következő:** [valós idejű adatfolyam](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->