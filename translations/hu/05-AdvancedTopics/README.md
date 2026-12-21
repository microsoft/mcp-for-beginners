# Speciális témakörök az MCP-ben

Ez a lecke az [MCP-specifikáció 2026-07-28-as változatát](https://modelcontextprotocol.io/specification/2026-07-28).
A Python-példák a következőket használják: **3.13.17** és a hivatalos `mcp` SDK-t **2.3.0**.
Az OAuth-minta a következőket használja: Java **25.0.5.1+2**, Spring AI **2.1.0**, és MCP Java
SDK **2.2.0**. Lásd [a futtatható példákat](./samples/README.md) az összes szolgáltatói verzióhoz
és [OAuth-konfiguráció](./mcp-oauth2-demo/README.md) a Maven- és Spring Boot-verziókhoz.

[![Fejlett MCP: Biztonságos, skálázható és többmodalitású AI ügynökök](../../../translated_images/hu/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Válaszd ki a képet a lecke videójának megtekintéséhez.

Fedezze fel a multimodális integrációt, a skálázhatóságot, a biztonságot és a vállalati
integrációt a Model Context Protocol (MCP) alkalmazásaiban.

## Hol helyezkedik el ez a modul

A modulok számai nem jelzik, milyen sorrendben kell elolvasni az összes leckét. Térj vissza ehhez az
indexhez a vezetett tanulási út két pontján:

1. **3. szakasz: engedélyezés.** Végezd el a [02. biztonsági modult](../02-Security/README.md)
   és [egyszerű hitelesítést](../03-GettingStarted/11-simple-auth/README.md).
   Ezután végezd el az [OAuthot](./mcp-oauth2-demo/README.md) és a
   [Microsoft Entra ID-t](./mcp-security-entra/README.md), ebben a sorrendben. Térj vissza
   a [teszteléshez](../03-GettingStarted/08-testing/README.md) és a telepítéshez.
2. **5. szakasz: haladó témakörök.** Miután elvégezted a [09. modult](../09-CaseStudy/README.md),
   térj vissza ide, és válaszd ki a céljaidhoz illő többi leckét. Kezdd az
   [integrációval](./mcp-integration/README.md), vagy válassz egy témát a táblázatból.

Az OAuth- és Entra-leckék középhaladó szintűek; a többi lecke haladó szintű.
Leckénként becsülj **60–120 percet**, a beállítást, letöltéseket,
és felhőkiépítést nem számítva. Az index navigációra szolgál, nem időzített lecke.

## Áttekintés

A protokoll működésének megismeréséhez használd a helyi példákat, majd külön értékeld az identitást,
a szolgáltatás rendelkezésre állását és a kapacitást az üzembe helyezés előtt.

A futtatható leckék modern felderítést és kérésenkénti metaadatokat használnak, és nincs szükségük
inicializálási kézfogásra vagy protokoll-munkamenetre. Az elavult Roots- és Sampling-példákat
kifejezett kontextus és közvetlen szolgáltatói hívások váltották fel.
A feladatok opcionális bővítmények, nem pedig kísérleti alapfunkciók.
A többfordulós kérés (MRTR) lehetővé teszi a szerver számára, hogy további bemenetet kérjen, és
az ügyfél a válasszal újrapróbálja a műveletet.

## Tanulási célok

A tanóra végére képes lesz:

- Többmodalitású képességek megvalósítása az MCP keretrendszerekben
- Skálázható MCP architektúrák tervezése nagy igényű helyzetekhez
- Biztonsági legjobb gyakorlatok alkalmazása az MCP biztonsági elveinek megfelelően
- MCP integrálása vállalati AI rendszerekkel és keretrendszerekkel
- Teljesítmény és megbízhatóság optimalizálása éles környezetben

## Tananyagok és mintaprojektek

| Hivatkozás | Cím | Leírás |
| ------ | ------- | ------------- |
| [5.1 Integráció az Azure-ral](./mcp-integration/README.md) | Integráció az Azure-ral | Ismerje meg, hogyan integrálhatja MCP-kiszolgálóját az Azure-ba |
| [5.2 Többmodalitású minta](./mcp-multi-modality/README.md) | MCP-többmodalitású minták | Hang-, kép- és többmodalitású válaszok mintái |
| [5.3 MCP OAuth2-minta](./mcp-oauth2-demo/README.md) | OAuth2-bemutató | Helyi, erőforráshoz kötött engedélyezés és valódi MCP-eszközök; az Azure-beli üzembe helyezés külön konfigurációt és ellenőrzést igényel. |
| [5.4 Explicit kontextus](./mcp-root-contexts/README.md) | Explicit kontextus | Adja át a kontextust argumentumokon, erőforrás-URI-kon és engedélyezett, kiszolgáló által létrehozott fogantyúkon keresztül |
| [5.5 Útválasztás](./mcp-routing/README.md) | Útválasztás | Ismerje meg az útválasztás különböző típusait |
| [5.6 Modell közvetlen meghívása](./mcp-sampling/README.md) | Modell közvetlen meghívása | Cserélje le az elavult Sampling funkciót korlátozott, explicit módon konfigurált szolgáltatói hívásokra |
| [5.7 Skálázás](./mcp-scaling/README.md) | Skálázás | Tudjon meg többet a skálázásról |
| [5.8 Biztonság](./mcp-security/README.md) | Biztonság | Tegye biztonságossá MCP-kiszolgálóját |
| [5.9 Webes keresési minta](./web-search-mcp/README.md) | Webes keresési MCP | Python MCP-kiszolgáló és -ügyfél, amely a SerpAPI-val integrálva valós idejű webes, hírekre és termékekre irányuló keresést, valamint kérdés-válasz funkciót biztosít. Bemutatja a több eszközre kiterjedő összehangolást, a külső API-integrációt és a robusztus hibakezelést. |
| [5.10 Valós idejű adatfolyam](./mcp-realtimestreaming/README.md) | Adatfolyam | A valós idejű adatfolyam napjaink adatvezérelt világában nélkülözhetetlenné vált, mivel a vállalkozásoknak és alkalmazásoknak azonnali hozzáférésre van szükségük az információkhoz, hogy időben hozhassanak döntéseket. |
| [5.11 Valós idejű webes keresés](./mcp-realtimesearch/README.md) | Webes keresés | Valós idejű webes keresés: bemutatja, hogyan alakítja át az MCP a valós idejű webes keresést azzal, hogy szabványosított megközelítést biztosít az AI-modellek, keresőmotorok és alkalmazások közötti kontextuskezeléshez. |
| [5.12 Entra ID-hitelesítés a Model Context Protocol-kiszolgálókhoz](./mcp-security-entra/README.md) | Entra ID-hitelesítés | A Microsoft Entra ID robusztus, felhőalapú identitás- és hozzáférés-kezelési megoldást nyújt, és segít biztosítani, hogy csak engedélyezett felhasználók és alkalmazások léphessenek kapcsolatba az MCP-kiszolgálóval. |
| [5.13 Microsoft Foundry-ügynök integrációja](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry-integráció | Ismerje meg, hogyan integrálhatók a Model Context Protocol-kiszolgálók a Microsoft Foundry-ügynökökkel, lehetővé téve a hatékony eszköz-összehangolást és a vállalati AI-képességeket szabványosított külső adatforrás-kapcsolatokkal. |
| [5.14 Kontextustervezés](./mcp-contextengineering/README.md) | Kontextustervezés | A kontextustervezési technikák jövőbeli lehetőségei MCP-kiszolgálókhoz, beleértve a kontextus optimalizálását, a dinamikus kontextuskezelést és az MCP-keretrendszereken belüli hatékony prompttervezési stratégiákat. |
| [5.15 Egyéni MCP-átvitel](./mcp-transport/README.md) | Egyéni átvitel | Ismerje meg, hogyan valósíthatók meg egyéni átviteli mechanizmusok speciális MCP-kommunikációs helyzetekhez. |
| [5.16 A protokollfunkciók részletes bemutatása](./mcp-protocol-features/README.md) | Protokollfunkciók | Sajátítsa el a speciális protokollfunkciókat, többek között az előrehaladási értesítéseket, a kérések megszakítását, az erőforrássablonokat és a hibakezelési mintákat. |
| [5.17 Ellenséges többügynökös érvelés](./mcp-adversarial-agents/README.md) | Ellentétes ügynökök | Használjon két, ellentétes álláspontot képviselő ügynököt egyetlen MCP-eszközkészlettel, hogy strukturált vita révén kiszűrje a hallucinációkat, feltárja a szélső eseteket, és jobban kalibrált eredményeket hozzon létre. |
| [5.18 Üzemeltetett ügynök Foundry Toolboxszal](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Választható – felhő szükséges.** Készítsen Python- vagy .NET-alapú, üzemeltetett ügynököt, amely az eszközeit egy Microsoft Foundry Toolboxból szerzi be; kérjen jóváhagyást a felhasználótól az ezt igénylő eszközök használata előtt, rögzítse a Toolbox-verziókat, és használja az eszközkeresést. Azure-t igényel (fizetős erőforrások). |
| [5.19 Béta-bővítmények](./mcp-beta-extensions/README.md) | Bővítmények | **Választható.** Hasonlítsa össze a Skills, a Server Cards és az Events funkciókat életciklusuk szakasza és dátuma szerint, majd futtasson egy helyi, lekérdezési módú Events-tesztkörnyezetet. Ezek egyike sem kötelező alapelem. |
| [5.20 Tasks-bővítmény: ígéret helyett adjon vissza egy feladatot](./mcp-tasks/README.md) | Bővítmények | Egyeztessen a béta Tasks-bővítmény használatáról, adjon vissza tartós feladatazonosítót egy hosszú eszközhíváshoz, majd kérdezze le az állapotát, adjon meg bemenetet a `tasks/update`, szakítsa meg, és folytassa újraindítás után. A Tasks opt-in nélkül használaton kívül marad. |
| [5.21 Átjáróházirend: engedélyezze azt a kérést, amelyet az átjáró ténylegesen továbbít](./mcp-gateway-policy/README.md) | Átjárók | Ellenőrizze az útválasztást és a `Mcp-Param-*` fejléceket a törzs alapján, engedélyezzen a token alapján, emelje magasabb szintre a hatóköröket, továbbítsa a W3C nyomkövetési kontextust, és biztonságosan próbálkozzon újra az elveszett írásokkal. Python és TypeScript, opcionális APIM-házirenddel. |
| [5.22 Vállalati hitelesítés: ki bocsátotta ki ezt a tokent, és kinek szól?](./mcp-enterprise-auth/README.md) | Vállalati engedélyezés (választható) | Hasonlítsa össze a felhasználói delegálást, az ügyfél-hitelesítő adatokat és az Enterprise-Managed Authorization ID-JAG cserét a kibocsátó és a célközönség szerint, kizárólag helyi kibocsátókat használva. Python, TypeScript. |
## Futtatás és ellenőrzés

A helyi Python-példákhoz nyissa meg a PowerShellt a következő helyen: `05-AdvancedTopics` és
hozzon létre és aktiváljon egy virtuális környezetet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

A kliens kiírja a kiválasztott protokollt, az eszközöket, egy erőforrást és egy korlátozott
megfigyelési eredményt. A tesztparancs sikeres/vagy sikertelen összesítést jelez. Ha egy
Ha a PowerShell-házirend megakadályozza az aktiválást, használja a `.\.venv\Scripts\python.exe`
parancsot a `python` helyett minden parancsban. Ha egy függőség nem telepíthető,
ellenőrizze a Python-verziót és a csomaghibát az újrafuttatás előtt.

Windows rendszeren, Python 3.13.14 használatakor az stdio kliens és az offline notebook időtúllépést tapasztalt
a felderítés során, `PYTHONUNBUFFERED=1`nélkül; az itt látható módon történő beállítása lehetővé tette
mindkettő futását. A kiváltó ok ismeretlen, és a kerülőmegoldás
Python 3.13.17 esetén eltérően viselkedhet. Ha a felderítés továbbra is időtúllépéssel végződik, használja a
folyamaton belüli sorfeladatot, és jelentse a hibát ahelyett, hogy
sikeres futásként kezelné.

A [mintajegyzék](./samples/README.md) minden leckét végrehajtható forráskódhoz rendel.
A tesztek valódi, hivatalos MCP-klienseket használnak mockolt felhő/szolgáltatói határokkal.
Az [offline jegyzetfüzet](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nem igényel felhőhitelesítő adatokat. Az ügynökintegrációhoz használja a Python bridge-et
és az offline protokollgyakorlatot.

**NEM ELLENŐRZÖTT:** Élő Azure/Foundry, külső identitásszolgáltatók, SerpAPI,
és a broker telepítése itt nem lett tesztelve, mert a szükséges erőforrások
és hitelesítő adatok nem álltak rendelkezésre. A terhelési jellemzőket nem mértük;
mérje meg őket a saját telepítésén.
A szintetikus helyi adatok egyértelműen meg vannak jelölve, és
soha nem képeznek tartalék megoldást éles környezetben. A helyi számtani HTTP-példák nem biztonságossá tett telepítések;
védett adatátvitelhez használja az OAuth-példát, és tekintse át az aktuális
[engedélyezési](./mcp-security/README.md) követelményeket.

## További hivatkozások

A legfrissebb információkért a fejlett MCP témákról, kérjük, tekintse meg:

- [MCP-dokumentáció](https://modelcontextprotocol.io/)
- [MCP-specifikáció (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-tárház](https://github.com/modelcontextprotocol)
- [Nyílt, globális alkalmazásbiztonsági projekt (OWASP) kockázatok][owasp] -
  Biztonsági kockázatok és enyhítő intézkedések
- [Sherpa biztonsági workshop](https://azure-samples.github.io/sherpa/) -
  Gyakorlati biztonsági képzés

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Főbb tanulságok

- A multimodális MCP-implementációk a szövegfeldolgozáson túlra terjesztik ki a mesterséges intelligencia képességeit
- Vállalati telepítések méretezése átgondolt horizontális és vertikális skálázással
- Átfogó biztonsági intézkedések védik az adatokat, és biztosítják a megfelelő hozzáférés-vezérlést
- Az Azure OpenAI és a Microsoft Foundry integrálása egyértelmű határok mentén
- Az architektúra optimalizálása és az erőforrások megfontolt kezelése

## Gyakorlat

Tervezzen egy vállalati szintű MCP megvalósítást egy konkrét felhasználási esetre:

1. Határozza meg a többmodalitású követelményeket az adott felhasználási esethez
2. Vázolja fel a biztonsági kontrollokat az érzékeny adatok védelmére
3. Tervezzen egy skálázható architektúrát, amely képes kezelni a változó terhelést
4. Tervezze meg az integrációs pontokat a vállalati MI rendszerekkel
5. Dokumentálja a potenciális teljesítménybeli szűk keresztmetszeteket és a mérséklési stratégiákat

## További források

- [Azure OpenAI-dokumentáció](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry-dokumentáció](https://learn.microsoft.com/azure/foundry/)

---

## Mi következik

A 3. szakaszban kezdd a [OAuth](./mcp-oauth2-demo/README.md). Az 5. szakaszban,
kezdd az [integrációval](./mcp-integration/README.md) vagy használd a lecketáblázatot
egy haladó témakör kiválasztásához. A kiválasztott témák befejezése után folytasd a
[közösségi hozzájárulásokkal](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->