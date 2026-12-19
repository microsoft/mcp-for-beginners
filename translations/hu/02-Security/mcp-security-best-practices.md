# MCP biztonsági bevált módszerek

Ez a lecke a következőket célozza: [MCP-specifikáció, 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Szint:** Középhaladó és haladó szintű referencia. **Becsült idő:** 30 perc,
a beállítás ideje nélkül.

**Előfeltételek:** Először végezze el a [biztonsági leckét](./README.md) . A
**JWT** egy állításokat hordozó tokenformátum; a közönség (audience) mező nevezi meg a kívánt
szolgáltatást, a hatókör (scope) pedig az engedélyezett műveleteket. A
[haladó fogalmak](./README.md#terms-for-the-advanced-references) magyarázatot adnak az MRTR-ről, a
PKCE-ről és az ügyfélregisztrációról.

## Tanulási célok

A referencia elolvasása után képes lesz a következőkre:

- A tokenellenőrzés, az állapottulajdonlás és az eszköztartalom ellenőrzésének megkülönböztetése.
- Annak kiválasztása, hogy egy kiszolgáló felülvizsgálatához mely biztonsági ellenőrzőlista-szakaszok alkalmazandók.

## Felülvizsgálati útvonal kiválasztása

Kezdje a tok biztonságával, az állapotazonosítókkal, az MI-specifikus fenyegetésekkel és az engedélyekkel
(az 1–4. szakasszal). Az 5–12. szakasz az opcionális működési és vállalati
gyakorlatokat tárgyalja. Minden egyes kontrollnál állapítsa meg, melyik összetevő érvényesíti, és milyen
bizonyítékokat vizsgálna meg; önmagában egy ellenőrzőlista nem tesz biztonságossá egy kiszolgálót.

**Ellenőrzés:** Ha egy hívó egy másik kiszolgálóhoz érvényes tokent mutat be, elfogadhatja
ezt a kiszolgáló? Nem. A tokent ehhez a kiszolgálóhoz kell kiállítani, és meg kell felelnie a
jogosultsági követelményeknek, beleértve az esetlegesen előírt hatókört is.

> **Fontos:** Ez a dokumentum a következőnek felel meg:
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> és a hivatalos
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Kövesse az [engedélyezési specifikációt](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és az [aktuális kérésmodell ellenőrzőlistáját](./README.md#secure-the-current-request-model).
Használja a [futtatható engedélyezési példát](./samples/cimd-dcr-auth/README.md) a következők
gyakorlására: JWT-kérésenkénti ellenőrzése és műveletspecifikus hatókörök.

## A protokoll jelenlegi határai

Az MCP `2026-07-28` állapotmentes: nincs `initialize`protokollmunkamenet-fejléc vagy
önálló GET-adatfolyam. A képességek felderítéséhez használja a `server/discover` mezőt, és küldje el
a fenntartott `_meta` mezőket minden kéréssel együtt. HTTP esetén tükrözze a verziót, a
metódust és a megnevezett műveletet a `MCP-Protocol-Version`, `Mcp-Method`mezőben, a
`Mcp-Name`mezőben pedig ellenőrizze a `Host` mezőt és a jelen lévő `Origin`.

mezőt. Az eredmények `resultType`mezőt tartalmaznak; a hívótól függő gyorsítótár-tippeket kezelje bizalmasan, és
engedélyezze újra a gyorsítótárazott olvasásokat. A további bemenet MRTR-t használ, nem a kiszolgáló által kezdeményezett, független
kéréseket. Kösse az integritásvédett `requestState` értéket a
hívóhoz, az eredeti művelethez és a lejárathoz; engedélyezze újra az újrapróbálkozásokat, és szükség esetén érvényesítse az
egyszeri felhasználást.

## 🏔️ Gyakorlati biztonsági képzés

A gyakorlati megvalósítási tapasztalat megszerzéséhez a következőt ajánljuk: **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – egy átfogó, vezetett expedíció az Azure-ban futó MCP-kiszolgálók biztonságossá tételéhez. A workshop az OWASP MCP Top 10 összes kockázatát tárgyalja a „sebezhető → kihasználás → javítás → ellenőrzés” módszertannal.

A dokumentumban ismertetett összes gyakorlat összhangban áll a következővel: **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** amely az Azure-specifikus megvalósításhoz nyújt útmutatást.

## Alapvető biztonsági gyakorlatok MCP-megvalósításokhoz

A Model Context Protocol olyan egyedi biztonsági kihívásokat jelent, amelyek túlmutatnak
a hagyományos szoftverbiztonságon. Ezek a gyakorlatok az alapvető
követelményekkel és az MCP-specifikus fenyegetésekkel foglalkoznak, többek között a promptinjektálással, az eszközök
mérgezésével, az állapotazonosítók eltérítésével, a zavarba ejtett helyettes problémájával és a tokenek
továbbításával kapcsolatos sebezhetőségekkel.

### **KÖTELEZŐ biztonsági követelmények** 

**Az MCP-specifikáció kritikus követelményei:**

> **TILOS**: az MCP-kiszolgálóknak **TILOS** elfogadniuk olyan tokeneket, amelyeket nem kifejezetten az MCP-kiszolgáló számára állítottak ki
> 
> **KÖTELEZŐ**: az engedélyezést megvalósító MCP-kiszolgálóknak **KÖTELEZŐ** minden bejövő kérést ellenőrizniük
>  
> **TILOS**: az MCP-kiszolgálóknak **TILOS** az állapotazonosító birtoklását hitelesítésként kezelniük
>
> **KÖTELEZŐ**: a statikus, harmadik féltől származó ügyfélazonosítót használó MCP-proxyszervereknek **KÖTELEZŐ**
> minden MCP-ügyfél hozzájárulását beszerezniük, mielőtt továbbítják az engedélyezési kérést

---

## 1. **Tokenbiztonság és hitelesítés**

**Hitelesítési és engedélyezési kontrollok:**
   - **Szigorú engedélyezési felülvizsgálat**: Végezzen átfogó auditot az MCP-kiszolgáló engedélyezési logikáján annak biztosítására, hogy csak a kívánt felhasználók és ügyfelek férhessenek hozzá az erőforrásokhoz
   - **Külső identitásszolgáltató integrációja**: Egyedi hitelesítés megvalósítása helyett használjon bevált identitásszolgáltatókat, például a Microsoft Entra ID-t
   - **Tokenközönség ellenőrzése**: Mindig ellenőrizze, hogy a tokeneket kifejezetten az MCP-kiszolgáló számára állították-e ki – soha ne fogadjon el upstream tokeneket
   - **A tokenek életciklusának megfelelő kezelése**: Valósítson meg biztonságos tokenrotációt és lejárati szabályzatokat, és akadályozza meg a tokenek újrajátszásos támadásait
   - **Erőforrás-felderítés**: Tegye közzé az RFC 9728 metaadatait, és adjon meg egy `resource_metadata`
     kihívást; az RFC 8707-et is foglalja bele `resource` az engedélyezési és tokenkérésekbe
   - **Kibocsátóhoz kötés**: A regisztrációkat és tokeneket kibocsátó szerint kulcsolva tárolja, és
     regisztrálja újra őket, ha új engedélyezési kiszolgálót választanak

**Védett tokentárolás:**
   - Minden titokhoz használja az Azure Key Vaultot vagy más hasonló, biztonságos hitelesítőadat-tárolót
   - Titkosítsa a tokeneket tárolás és továbbítás közben egyaránt
   - Rendszeresen rotálja a hitelesítő adatokat, és figyelje az illetéktelen hozzáférést

## 2. **Állapotazonosítók és átviteli biztonság**

**Biztonságos alkalmazásállapot-kezelési gyakorlatok:**

- **Átlátszatlan állapotazonosítók**: Használjon biztonságos, nem determinisztikus azonosítókat az olyan alkalmazásállapothoz, amely
   több kérésen át fennmarad
- **Felhasználóhoz kötés**: Kösse az azonosítókat kiszolgálóoldalon a hitelesített
   alanyhoz, és utasítsa el a felhasználók közötti újrafelhasználást
- **Életciklus-kezelés**: Járassa le és vonja vissza az azonosítókat a sebezhetőségi
   időablakok korlátozásához
- **Kérésenkénti engedélyezés**: Soha ne kezelje az állapotazonosítót hitelesítésként;
   minden olyan kérést engedélyezzen, amely ilyen azonosítót tartalmaz

**Átviteli réteg biztonsága:**

- Éles környezetben követeljen meg HTTPS-t a távoli HTTP-átvitelekhez
- Helyi stdio-kiszolgálóknál használjon folyamatizolációt és környezeti hitelesítő adatokat
- Állítson be korszerű TLS-t megfelelő tanúsítványrotációval és -ellenőrzéssel

## 3. **MI-specifikus fenyegetések elleni védelem** 🤖

**Védekezés a promptinjektálás ellen:**
   - **Microsoft Prompt Shields**: Telepítse az AI Prompt Shields megoldást a rosszindulatú utasítások fejlett felismerésére és szűrésére
   - **Bemenet-ellenőrzés**: Ellenőrizze az argumentumokat és érvényesítse az engedélyezést; önmagában a bemenet ellenőrzése nem akadályoz meg minden promptinjektálási vagy zavarba ejtett helyettes támadást
   - **Tartalmi határok**: Az eszközök kimenetét, az erőforrások szövegét és a metaadatokat kezelje
     nem megbízható adatként. Az elválasztók és az osztályozók nem jogosultság-ellenőrzési eszközök

**Az eszközmérgezés megelőzése:**
   - **Eszközmetaadatok ellenőrzése**: Végezzen integritás-ellenőrzéseket az eszközdefiníciókon, és figyelje a váratlan változásokat
   - **Dinamikus eszközfelügyelet**: Kövesse nyomon a futásidejű viselkedést, és állítson be riasztásokat a váratlan végrehajtási mintákra
   - **Jóváhagyási munkafolyamatok**: Követeljen meg kifejezett felhasználói jóváhagyást az eszközök módosításához és a képességek megváltoztatásához

## 4. **Hozzáférés-vezérlés és engedélyek**

**A legkisebb jogosultság elve:**
   - Az MCP-kiszolgálóknak csak a tervezett működéshez szükséges legkisebb jogosultságokat adja meg
   - Valósítson meg szerepköralapú hozzáférés-vezérlést (RBAC) részletes engedélyekkel
   - Rendszeresen vizsgálja felül az engedélyeket, és folyamatosan figyelje a jogosultságok kiterjesztését

**Futásidejű jogosultság-vezérlés:**
   - Alkalmazzon erőforráskorlátokat az erőforrás-kimerítéses támadások megelőzésére
   - Használjon konténerizolációt az eszközök végrehajtási környezeteihez  
   - Korlátozza a fájlrendszer-hozzáférést kanonizálás és szimbolikus hivatkozások feloldása után;
     a kifejezett útvonalargumentumok és erőforrás-URI-k nem adnak jogosultságot
   - Valósítson meg igény szerinti, időkorlátos hozzáférést a rendszergazdai funkciókhoz

## 5. **Tartalombiztonság és felügyelet**

**Tartalombiztonság megvalósítása:**
   - **Azure Content Safety integráció**: Használja az Azure Content Safety szolgáltatást a káros tartalmak, a jailbreak-kísérletek és az irányelvsértések felismerésére
   - **Viselkedéselemzés**: Valósítson meg futásidejű viselkedésfelügyeletet az MCP-kiszolgáló és az eszközök végrehajtásában jelentkező rendellenességek észlelésére
   - **Átfogó naplózás**: Naplózzon minden hitelesítési kísérletet, eszközhívást és biztonsági eseményt biztonságos, manipulációbiztos tárolással

**Folyamatos felügyelet:**
   - Valós idejű riasztás gyanús minták és jogosulatlan hozzáférési kísérletek esetén  
   - Integráció SIEM-rendszerekkel a biztonsági események központi kezeléséhez
   - Végezzen rendszeres biztonsági auditokat és behatolási teszteket az MCP-megvalósításokon

## 6. **Ellátásilánc-biztonság**

**Összetevők ellenőrzése:**
   - **Függőségek vizsgálata**: Használjon automatizált sebezhetőségvizsgálatot minden szoftverfüggőséghez és MI-összetevőhöz
   - **Eredet ellenőrzése**: Ellenőrizze a modellek, adatforrások és külső szolgáltatások eredetét, licencét és integritását
   - **Aláírt csomagok**: Használjon kriptográfiailag aláírt csomagokat, és telepítés előtt ellenőrizze az aláírásokat

**Biztonságos fejlesztési folyamat:**
   - **GitHub Advanced Security**: Valósítson meg titokfelderítést, függőségelemzést és statikus CodeQL-elemzést
   - **CI/CD biztonsága**: Építse be a biztonsági ellenőrzést az automatizált telepítési folyamatok minden szakaszába
   - **Artefaktumok integritása**: Valósítson meg kriptográfiai ellenőrzést a telepített artefaktumokhoz és konfigurációkhoz

## 7. **OAuth-biztonság és a zavarba ejtett helyettes problémájának megelőzése**

**OAuth 2.1 megvalósítása:**

- **PKCE**: Használja az engedélyezési kód folyamatát a következővel: **S256**
- **Ügyfélregisztráció**: Részesítse előnyben az ügyfélazonosító-metaadatokat tartalmazó dokumentumokat (Client ID Metadata Documents) vagy az
  előzetes regisztrációt; az elavult dinamikus ügyfélregisztrációt csak
  kompatibilitási tartalékként használja
- **Kifejezett hozzájárulás**: A statikus, harmadik féltől származó ügyfélazonosítót használó MCP-proxyknak
  minden MCP-ügyfél hozzájárulását be kell szerezniük, mielőtt továbbítják az engedélyezési kérést
- **Átirányítási URI ellenőrzése**: Követeljen meg pontos átirányítási URI- és ügyfélazonosító-ellenőrzést
- **Válaszkibocsátó**: Hasonlítsa össze a jelen lévő RFC 9207 szerinti `iss` értéket pontosan a
  átirányítás előtt rögzített, ellenőrzött kibocsátóval, akkor is, ha ezt nem hirdették meg.
  Utasítsa el a hiányzó `iss` értéket, ha a támogatást meghirdették, még a kód beváltása előtt
- **CIMD és felderítési SSRF**: Ellenőrizze a metaadatok azonosságát és az átirányítási URI-kat.
  Korlátozza a kimenő forgalmat, a feloldott IP-címeket, az átirányításokat, a DNS-módosításokat, a válaszméreteket és az
  időtúllépéseket; ne feltételezze, hogy egy HTTPS-URL biztonságosan lekérhető

### Örökölt megjegyzések

[A Roots, a Sampling, a Logging és a DCR elavult funkciók](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
de ebben a változatban még nem távolították el őket. Részesítse előnyben a jaillel korlátozott, kifejezett útvonalargumentumokat,
a szolgáltatói API-k közvetlen használatát, a stderr-t, a/OpenTelemetryt, valamint a CIMD-t vagy az előzetes regisztrációt.
Ha megőrzi a protokollszintű naplózást, állítsa be a `io.modelcontextprotocol/logLevel` mezőt
minden egyes kérés `_meta`mezőjében; ne használjon állandó naplózási szintbeállítást.

**Proxybiztonság:**

- Akadályozza meg a statikus ügyfélazonosító kihasználásával történő engedélyezés-megkerülést
- Valósítson meg megfelelő hozzájárulási folyamatokat a harmadik féltől származó API-k eléréséhez
- Figyelje az engedélyezési kódok ellopását és az API-k jogosulatlan elérését

## 8. **Incidenskezelés és helyreállítás**

**Gyors reagálási képességek:**
   - **Automatizált reagálás**: Valósítson meg automatizált rendszereket a hitelesítő adatok rotációjára és a fenyegetések elhárítására
   - **Visszaállítási eljárások**: Legyen lehetőség a jól ismert, biztonságos konfigurációkhoz és összetevőkhöz való gyors visszatérésre
   - **Forenzikus képességek**: Részletes auditnyomok és naplózás az incidensek kivizsgálásához

**Kommunikáció és koordináció:**
   - Egyértelmű eszkalációs eljárások biztonsági incidensek esetére
   - Integráció a szervezet incidenskezelő csapataival
   - Rendszeres biztonságiincidens-szimulációk és asztali gyakorlatok

## 9. **Megfelelőség és irányítás**

**Szabályozási megfelelőség:**
   - Biztosítsa, hogy az MCP-megvalósítások megfeleljenek az ágazatspecifikus követelményeknek (GDPR, HIPAA, SOC 2)
   - Valósítson meg adatbesorolási és adatvédelmi kontrollokat az MI-adatfeldolgozáshoz
   - Vezessen átfogó dokumentációt a megfelelőségi auditokhoz

**Változáskezelés:**
   - Formális biztonsági felülvizsgálati folyamatok az MCP-rendszer minden módosításához
   - Verziókezelés és jóváhagyási munkafolyamatok a konfigurációmódosításokhoz
   - Rendszeres megfelelőségi értékelések és hiányelemzések

## 10. **Fejlett biztonsági kontrollok**

**Zéró bizalmi architektúra:**
   - **Soha ne bízzon meg, mindig ellenőrizzen**: A felhasználók, eszközök és kapcsolatok folyamatos ellenőrzése
   - **Mikroszegmentáció**: Részletes hálózati kontrollok az egyes MCP-összetevők elkülönítésére
   - **Feltételes hozzáférés**: Kockázatalapú hozzáférés-vezérlés, amely alkalmazkodik az aktuális körülményekhez és viselkedéshez

**Alkalmazásvédelem futásidőben:**
   - **Futásidejű alkalmazás-önvédelem (RASP)**: Vezessen be RASP-technikákat a fenyegetések valós idejű észlelésére
   - **Alkalmazásteljesítmény-felügyelet**: Figyelje a támadásokra utaló teljesítménybeli rendellenességeket
   - **Dinamikus biztonsági szabályzatok**: Valósítson meg az aktuális fenyegetettségi környezethez alkalmazkodó biztonsági szabályzatokat

## 11. **Integráció a Microsoft biztonsági ökoszisztémájával**

**Átfogó Microsoft-biztonság:**
   - **Microsoft Defender for Cloud**: Felhőbiztonsági helyzetkezelés MCP-munkaterhelésekhez
   - **Azure Sentinel**: Felhőalapú SIEM- és SOAR-képességek a fejlett fenyegetésészleléshez
   - **Microsoft Purview**: Adatirányítás és megfelelőség az MI-munkafolyamatokhoz és adatforrásokhoz

**Identitás- és hozzáférés-kezelés:**
   - **Microsoft Entra ID**: Vállalati identitáskezelés feltételes hozzáférési szabályzatokkal
   - **Privilegizált identitáskezelés (PIM)**: Igény szerinti, időkorlátos hozzáférés és jóváhagyási munkafolyamatok a rendszergazdai funkciókhoz
   - **Identitásvédelem**: Kockázatalapú feltételes hozzáférés és automatizált fenyegetéskezelés

## 12. **A biztonság folyamatos fejlesztése**

**Naprakészség:**
   - **A specifikáció figyelése**: Az MCP-specifikáció frissítéseinek és a biztonsági útmutatók változásainak rendszeres áttekintése
   - **Fenyegetésfelderítés**: MI-specifikus fenyegetési adatfolyamok és kompromittálódási indikátorok integrálása
   - **Részvétel a biztonsági közösségben**: Aktív részvétel az MCP biztonsági közösségében és a sebezhetőségek közzétételére szolgáló programokban

**Adaptív biztonság:**
   - **Gépi tanulás biztonsága**: Használjon gépi tanuláson alapuló anomáliaészlelést az új támadási minták azonosítására
   - **Prediktív biztonsági elemzés**: Valósítson meg prediktív modelleket a fenyegetések proaktív azonosítására
   - **Biztonsági automatizálás**: Automatizálja a biztonsági szabályzatok frissítését a fenyegetési információk és a specifikáció változásai alapján

---

## **Kritikus biztonsági források**

### **Hivatalos MCP-dokumentáció**
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Az MCP biztonságának bevált gyakorlatai](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-engedélyezési specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Az OWASP MCP biztonsági erőforrásai**
- [Az OWASP MCP Azure-biztonsági útmutatója](https://microsoft.github.io/mcp-azure-security-guide/) - Átfogó OWASP MCP Top 10, Azure-megvalósítással
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Hivatalos MCP-biztonsági kockázatok
- [MCP Security Summit műhelyfoglalkozás (Sherpa)](https://azure-samples.github.io/sherpa/) - Gyakorlati biztonsági képzés az MCP Azure-beli használatához

### **Microsoft biztonsági megoldások**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Security](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Biztonsági szabványok**
- [Az OAuth 2.0 biztonságának bevált gyakorlatai (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Az OWASP Top 10 a nagy nyelvi modellekhez](https://genai.owasp.org/)
- [A NIST mesterségesintelligencia-kockázatkezelési keretrendszere](https://www.nist.gov/itl/ai-risk-management-framework)

### **Megvalósítási útmutatók**
- [Azure API Management MCP-hitelesítési átjáró](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [A Microsoft Entra ID MCP-kiszolgálókkal](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Biztonsági közlemény:** Az MCP biztonsági gyakorlatai gyorsan változnak. Mindig ellenőrizze
> az aktuális [MCP-specifikációt](https://modelcontextprotocol.io/specification/2026-07-28/)
> és a [hivatalos biztonsági dokumentációt](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> a megvalósítás előtt.

## Összefoglalás

A tokenek ellenőrzése, a hozzáférési döntések, az állapot tulajdonjogának ellenőrzése és a tartalom
vizsgálata különböző határokat véd. Egyik sem helyettesíti a többit.

## Mi következik?

- Előző: [Biztonsági gyorsreferencia](./mcp-best-practices.md)
- Opcionális következő: [MCP biztonsági vezérlőelemek](./mcp-security-controls.md)
- Vissza ide: [A biztonsági modul áttekintése](./README.md)
- Folytassa az alapvető útvonalat: [Egyszerű hitelesítés](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->