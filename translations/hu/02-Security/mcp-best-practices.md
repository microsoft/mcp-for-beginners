# MCP biztonsági gyorsreferencia

Ez a lecke a következő specifikációt célozza meg: [MCP-specifikáció 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Szint:** Középhaladó referencia. **Becsült idő:** 30 perc, a beállítást
nem számítva.

**Előfeltételek:** Végezze el a [biztonsági leckét](./README.md) először. Egy
token **célközönsége** azonosítja azt a szolgáltatást, amelynek szánják; a **hatóköre**
egy engedélyezett műveletet nevez meg. Tekintse meg a [speciális kifejezéseket](./README.md#terms-for-the-advanced-references)
az OAuth és a kérések terminológiájával kapcsolatban.

## Tanulási célok

A hivatkozás elolvasása után képes lesz a következőkre:

- Határozd meg, milyen hitelesítési, jogosultság-ellenőrzési és bemenetkezelési ellenőrzések szükségesek egy eszközhöz.
- Magyarázd el, miért nem ad jogosultságot egy állapotazonosító vagy egy tartalomszűrő.

## A referencia használata

Az első áttekintés során összpontosítson a kötelező biztonsági intézkedésekre, a bemenetek ellenőrzésére,
a hitelesítésre és az alkalmazás állapotára. A fennmaradó szakaszok opcionális
ötleteket tartalmaznak összetettebb telepítésekhez, nem pedig a telepítendő termékek listáját.
Például, ha egy eszköz fájlt olvas be, ellenőrizze, hogy a hívó jogosult-e olvasni azt a fájlt
és hogy a feloldott elérési út a számára engedélyezett könyvtáron belül marad-e.

**Ellenőrzés:** Elegendő-e egy kiszámíthatatlan fájlazonosító az olvasási művelet engedélyezéséhez?
Nem. Minden kérésnél ellenőrizze a hívó fél személyazonosságát és az adott fájlhoz való hozzáférési jogosultságát.
Tekintse meg a [vezérlők referenciáját](./mcp-security-controls.md) a részletesebb áttekintéshez.

Ez az átfogó útmutató ismerteti az alapvető biztonsági legjobb gyakorlatokat a
Model Context Protocol (MCP) rendszerek megvalósításához, az
**MCP Specifikáció 2026-07-28** és a jelenlegi ipari szabványok alapján. Ezek a
gyakorlatok a hagyományos biztonsági aggályokat és az MCP telepítésekre jellemző,
mesterséges intelligenciára (AI) specifikus fenyegetéseket egyaránt kezelik.

Használd az [MCP `2026-07-28` -specifikációt](https://modelcontextprotocol.io/specification/2026-07-28/),
[engedélyezési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
és a [hivatalos biztonsági útmutatást](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
a protokollkövetelmények forrásaként.

## Aktuális kérésmodell

A fenntartott protokollverziót, az ügyfélazonosítót és a képességeket a
`_meta` minden kérésben. A HTTP emellett megköveteli a `MCP-Protocol-Version`,
`Mcp-Method`, valamint `Mcp-Name` a névvel ellátott műveletekhez. Használd a `server/discover`;
nincs kézfogás vagy protokoll-munkamenet. A Host és az Origin ellenőrzése előtt
továbbítsd a kérést. Használj `resultType` és privát gyorsítótár-utasításokat a hívótól függő adatokhoz.

Használja az MRTR-t további bemenethez, minden újrapróbálkozáskor végezzen újbóli engedélyezést, és kösse a védett
`requestState` elemet a jogosultsági alanyához, műveletéhez és lejárati idejéhez. Kezelje az eszköz kimenetét és
az erőforrás szövegét nem megbízható adatként. Az alkalmazás állapotához használjon explicit argumentumokat és jogosultsági alanyhoz kötött
fogantyúkat, ne kapcsolatot. Lásd a
[teljes kérésmodell-ellenőrzőlistát](./README.md#secure-the-current-request-model)
és [engedélyezési példát](./samples/cimd-dcr-auth/README.md).

## Kritikus biztonsági követelmények

### Kötelező biztonsági ellenőrzések (KÖTELEZŐ követelmények)

1. **Tokenek ellenőrzése**: MCP-kiszolgálóknak **NEM SZABAD** elfogadniuk egyetlen olyan tokent sem, amelyet nem kifejezetten magának az MCP-kiszolgálónak bocsátottak ki
2. **Jogosultság-ellenőrzés**: az engedélyezést megvalósító MCP-kiszolgálóknak **KÖTELEZŐ** ellenőrizniük MINDEN bejövő kérést
3. **Felhasználói hozzájárulás**: statikus, harmadik féltől származó ügyfél-azonosítókat használó MCP-proxykiszolgálóknak **KÖTELEZŐ** minden egyes MCP-ügyféltől kifejezett hozzájárulást szerezniük, mielőtt továbbítanák az engedélyezési folyamatot
4. **Állapotazonosító biztonsága**: MCP-kiszolgálóknak **TILOS** úgy kezelniük egy
	alkalmazás-állapotazonosító birtoklását hitelesítésként, és **KÖTELESEK** engedélyezniük minden egyes
	olyan kérést, amely ezt használja

## Alapvető biztonsági gyakorlatok

### 1. Bemenet érvényesítés és tisztítás
- **Bemenet ellenőrzése**: Ellenőrizze az eszközargumentumokat a sémák és az üzleti szabályok alapján. A lekért tartalmat kezelje nem megbízhatóként; önmagában az ellenőrzés nem képes minden promptinjekciót megelőzni.
- **Paraméterséma érvényesítése**: Vezessen be szigorú JSON-séma-ellenőrzést minden eszközparaméterre és API-bemenetre
- **Tartalomszűrés**: Használjon megfelelő esetekben olyan észlelőeszközöket, mint a Microsoft Prompt Shields és az Azure Content Safety; a sikeres ellenőrzés nem garantálja, hogy a tartalom biztonságos
- **Kimenet megtisztítása**: Ellenőrizze és tisztítsa meg a modell összes kimenetét, mielőtt megjeleníti a felhasználóknak vagy továbbítja az utófeldolgozó rendszereknek

### 2. Hitelesítés és engedélyezés kiválósága  
- **Külső identitásszolgáltatók**: Bízza a hitelesítést bevált identitásszolgáltatókra (Microsoft Entra ID, OAuth 2.1-szolgáltatók) egyedi hitelesítés megvalósítása helyett
- **Kliensregisztráció**: Részesítse előnyben a Client ID Metadata Documents megoldást vagy az előzetes regisztrációt; az elavult Dynamic Client Registration eljárást csak kompatibilitási okokból használja
- **OAuth-felderítés**: Tegye közzé az RFC 9728 szerinti erőforrás-metaadatokat és egy
  `resource_metadata` kihívást. Az RFC 8707-et is adja meg `resource` mindkét
  engedélyezési és tokenkérelemben
- **PKCE és válaszellenőrzés**: Használja az S256-ot. Ellenőrizze a megadott RFC 9207 `iss`
  értéket pontos egyezéssel, a tokenváltás előtt, akkor is, ha ezt nem hirdették meg;
  utasítsa el a hiányzó `iss` értéket, ha a támogatást meghirdették
- **Kibocsátóhoz kötött hitelesítő adatok**: Kösse a regisztrációkat és a tokeneket a kibocsátóhoz;
  az engedélyezési kiszolgáló megváltoztatásakor regisztráljon újra
- **Metaadatok lekérése**: Alkalmazzon CIMD-identitás//átirányítás-ellenőrzést és SSRF-
  védelmi intézkedéseket a feloldott címekre, átirányításokra, DNS-változásokra, méretekre és időkorlátokra
- **Részletes jogosultságok**: Alkalmazzon részletes, eszközspecifikus jogosultságokat a legkisebb jogosultság elve szerint
- **Token-életciklus kezelése**: Használjon rövid élettartamú hozzáférési tokeneket, biztonságos rotációval és megfelelő közönségellenőrzéssel
- **Többtényezős hitelesítés**: Emberi adminisztrátori hozzáféréshez követeljen meg többtényezős hitelesítést; a szolgáltatási feladatokhoz használjon megfelelő, interaktív beavatkozást nem igénylő hitelesítő adatokat

### 3. Biztonságos kommunikációs protokollok
- **Transzport réteg biztonság (TLS)**: Távoli HTTP MCP kommunikációkhoz használjon HTTPS-t megfelelő tanúsítványellenőrzéssel; helyi stdio szerverekhez használjon folyamat izolációt és környezeti hitelesítő adatokat  


- **Végeztől végig titkosítás (E2E)**: Különösen érzékeny adatforgalom és adattárolás esetén valósítson meg további titkosítási rétegeket  
- **Tanúsítvány-kezelés**: Fenntartsa a megfelelő tanúsítvány életciklus kezelést automatizált megújítási folyamatokkal  
- **Protokoll verzió betartás**: Használja az MCP `2026-07-28` verziót, minden kérésben hozza magával a kötelező verzió metaadatot, és utasítsa el a nem támogatott verziókat  

### 4. Fejlett sebességkorlátozás és erőforrás-védelem
- **Többrétegű sebességkorlátozás**: Valósítson meg sebességkorlátozást felhasználó, hitelesítő adat, művelet, eszköz és erőforrás szerint az visszaélések megelőzésére  

- **Adaptív sebességkorlátozás**: Használjon gépi tanulási alapú sebességkorlátozást, amely alkalmazkodik a használati mintákhoz és a fenyegetési jelekhez  
- **Erőforrás-kvóta kezelés**: Állítson be megfelelő korlátokat a számítási erőforrásokra, memóriára és végrehajtási időre  
- **DDoS védelem**: Telepítsen átfogó DDoS védelmi és forgalomelemzési rendszereket  

### 5. Átfogó naplózás és megfigyelés
- **Strukturált audit naplózás**: Valósítson meg részletes, kereshető naplókat minden MCP műveletről, eszköz végrehajtásról és biztonsági eseményről  
- **Valósidejű biztonsági megfigyelés**: Telepítsen SIEM rendszereket AI-alapú anomália detektálással MCP munkákhoz  
- **Adatvédelmi szempontból megfelelős naplózás**: Naplózza a biztonsági eseményeket miközben betartja az adatvédelmi előírásokat és szabályozásokat  
- **Incidens reagálás integráció**: Kapcsolja össze a naplózó rendszereket automatizált incidens reagálási munkafolyamatokkal  

### 6. Fejlett biztonságos tárolási gyakorlatok
- **Hardveres biztonsági modulok (HSM)**: Használjon HSM-alapú kulcstárolást (Azure Key Vault, AWS CloudHSM) kritikus kriptográfiai műveletekhez  
- **Titkosítási kulcs kezelése**: Alkalmazzon megfelelő kulcs forgatást, elkülönítést és hozzáférés-vezérlést a titkosítási kulcsok esetén  
- **Titkos kezelése**: Tároljon minden API kulcsot, tokent és hitelesítő adatot dedikált titokkezelő rendszerekben  
- **Adat osztályozás**: Osztályozza az adatokat érzékenységük szerint és alkalmazzon megfelelő védelmi intézkedéseket  

### 7. Fejlett token kezelés
- **Token átvitel megakadályozása**: Kifejezetten tiltsa meg azokat a token átvitel mintákat, amelyek megkerülik a biztonsági ellenőrzéseket  
- **Célközönség érvényesítés**: Mindig ellenőrizze, hogy a token célközönség követelmények megfelelnek az MCP szerver azonosítónak  
- **Jogosultság követelmény-alapú engedélyezés**: Valósítson meg részletes engedélyezést token követelések és felhasználói attribútumok alapján  
- **Token kötés**: Ellenőrizze, hogy a tokenek az MCP cél erőforráshoz szólnak, és  
	kösse az alkalmazásállapot foglalókat szerveroldalon a hitelesített félhez  

### 8. Biztonságos alkalmazásállapot

- **Kriptográfiai állapot foglalók**: Generáljon átlátszatlan, nem-determinisztikus foglalókat  
	az állapothoz, amely a kérések között megmarad  
- **Felhasználó-specifikus kötés**: Kösse minden foglalót szerveroldalon a hitelesített félhez; ne bízzon a kliens által megadott felhasználói azonosítóban  
- **Életciklus ellenőrzések**: Járjon el a foglalók lejáratával és visszavonásával, és határozza meg, hogyan álljanak helyre a hívók az elavult állapotból  
- **Kérésenkénti engedélyezés**: Az engedélyezést ellenőrizze újra, amikor egy foglaló bemutatásra kerül; a foglaló egy név, nem hitelesítő adat  

### 9. AI-specifikus biztonsági ellenőrzések
- **Prompt injekció elleni védelem**: Alkalmazza a Microsoft Prompt Shields használatával a fókuszált, határoló és adatjelölési technikákat  
- **Eszköz mérgezés megelőzés**: Érvényesítse az eszköz metaadatokat, figyelje a dinamikus változásokat, és ellenőrizze az eszköz integritását  
- **Modell kimenet érvényesítés**: Szűrje le a modell kimeneteket potenciális adat szivárgás, káros tartalom vagy biztonsági szabályszegések ellen  
- **Kontextus ablak védelme**: Valósítson meg ellenőrzéseket a kontextus ablak mérgezés és manipulációs támadások megelőzésére  

### 10. Eszköz végrehajtási biztonság
- **Végrehajtás elszigetelése**: Az eszközök végrehajtása erőforrás-korlátokkal rendelkező, konténerizált, elkülönített környezetekben
- **Fájlrendszer-jail**: Kanonizálja az elérési utakat, és oldja fel a szimbolikus hivatkozásokat, mielőtt érvényesítené
  az engedélyezett könyvtárra vonatkozó korlátozásokat; egy elérésiút-paraméter vagy erőforrás-URI nem jelent jogosultságot
- **Jogosultságok szétválasztása**: Az eszközöket a szükséges minimális jogosultságokkal, elkülönített szolgáltatásfiókokkal futtassa
- **Hálózati elszigetelés**: Alkalmazzon hálózati szegmentálást az eszközök végrehajtási környezeteiben
- **Végrehajtás felügyelete**: Kövesse nyomon az eszközök végrehajtását rendellenes viselkedés, erőforrás-használat és biztonsági szabálysértések észlelése érdekében

### 11. Folyamatos biztonsági érvényesítés
- **Automatizált biztonsági tesztelés**: Integrálja a biztonsági tesztelést a CI/CD folyamatokba eszközökkel, mint a GitHub Advanced Security  
- **Sebezhetőség-kezelés**: Rendszeresen vizsgálja át az összes függőséget, beleértve az AI modelleket és külső szolgáltatásokat  
- **Penetrációs tesztelés**: Végeztessen rendszeres biztonsági értékeléseket, amelyek kifejezetten az MCP megvalósításokat célozzák  
- **Biztonsági kódfelülvizsgálatok**: Kötelezze el a biztonsági felülvizsgálatokat minden MCP-vel kapcsolatos kódváltoztatás esetén  

### 12. Ellátási lánc biztonság AI számára
- **Összetevő ellenőrzés**: Ellenőrizze az összes AI összetevő (modellek, beágyazások, API-k) eredetét, integritását és biztonságát  
- **Függőség kezelés**: Tartson naprakész nyilvántartást minden szoftver- és AI függőségről sebezhetőségi nyomon követéssel  
- **Meglátott tárak**: Használjon igazolt, megbízható forrásokat minden AI modellhez, könyvtárhoz és eszközhöz  
- **Ellátási lánc megfigyelése**: Folyamatosan figyelje az AI szolgáltatókat és modell tárhelyeket kompromittálódás ellen  

## Fejlett biztonsági minták

### Régi jegyzetek

[A Roots, a Sampling, a Logging és a DCR elavultak, de nem távolították el őket](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Részesítsd előnyben az explicit argumentumokat, a közvetlen LLM-szolgáltatói API-kat, a stderr/OpenTelemetry,
és a CIMD használatát vagy az előzetes regisztrációt. A megmaradt protokollnaplózás kérésenként ezt használja
`_meta["io.modelcontextprotocol/logLevel"]`, nem pedig `logging/setLevel`.

### Zéró bizalom architektúra MCP számára
- **Soha ne bízzon, mindig ellenőrizzen**: Valósítson meg folyamatos ellenőrzést minden MCP résztvevő esetében  
- **Mikroseparáció**: Szigeteljen el MCP komponenseket granuláris hálózati és identitás vezérlésekkel  
- **Feltételes hozzáférés**: Kockázatalapú hozzáférésvezérléseket alkalmazzon, amelyek alkalmazkodnak a környezethez és viselkedéshez  
- **Folyamatos kockázatértékelés**: Dinamikusan értékelje a biztonsági állapotot a jelenlegi fenyegetési jelek alapján  

### Adatvédelmi szempontokat érvényesítő AI megvalósítás
- **Adatminimalizálás**: Csak a szükséges minimum adatot tegye elérhetővé minden MCP művelethez  
- **Differenciális adatvédelem**: Alkalmazzon adatvédelmet biztosító technikákat az érzékeny adatfeldolgozás során  
- **Homomorf titkosítás**: Használjon fejlett titkosítási eljárásokat titkosított adatok biztonságos feldolgozásához  
- **Federált tanulás**: Valósítson meg elosztott tanulási megközelítéseket, amelyek megőrzik az adat helyi jellegét és védelmét  

### Incidens kezelési eljárások AI rendszerek számára
- **AI-specifikus incidens eljárások**: Fejlesszen ki olyan incidens kezelési eljárásokat, amelyek kifejezetten az AI és MCP specifikus fenyegetésekre fókuszálnak  
- **Automatizált válasz**: Valósítson meg automatizált tartózkodási és helyreállítási lépéseket gyakori AI biztonsági incidensekre  
- **Igazságügyi felkészültség**: Tartsa fenn a jogi eljárásokhoz szükséges igazságügyi felkészültséget AI rendszer kompromittálódása és adatvédelmi incidensek esetén  
- **Helyreállítási eljárások**: Állítson fel eljárásokat AI modell mérgezésből, prompt injekciós támadásokból és szolgáltatás kompromittálódásból való felépülésre  

## Megvalósítási források és szabványok

### 🏔️ Gyakorlati biztonsági képzés
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Átfogó gyakorlati műhely az MCP szerverek biztonságossá tételéhez az Azure környezetben  
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Referencia architektúra és az OWASP MCP Top 10 megvalósítási útmutatója  

### Hivatalos MCP dokumentáció
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Jelenlegi MCP protokoll specifikáció  
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Hivatalos biztonsági útmutató  
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP engedélyezési minták  
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transzport követelmények  

### Microsoft biztonsági megoldások
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Fejlett prompt injekció elleni védelem  
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Átfogó AI tartalomszűrés  
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Vállalati identitás- és hozzáférés-kezelés  
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Biztonságos titok- és hitelesítő adat kezelés  
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Ellátási lánc és kód biztonsági elemzés  

### Biztonsági szabványok és keretrendszerek
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Jelenlegi OAuth biztonsági útmutató  
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Webalkalmazás biztonsági kockázatok  
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI-specifikus biztonsági kockázatok  
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Átfogó AI kockázatkezelés  
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Információbiztonsági irányítási rendszerek  

### Megvalósítási útmutatók és oktatóanyagok
- [Azure API Management mint MCP-hitelesítési átjáró](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Vállalati hitelesítési minták
- [Microsoft Entra ID MCP-kiszolgálókkal](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Identitásszolgáltató-integráció
- [Biztonságos token tárolásának megvalósítása](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Ajánlott tokenkezelési gyakorlatok
- [Bizalmas AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Adatok és modellek védelme használat közben bizalmas számítástechnikával

### Fejlett biztonsági források
- [A Microsoft biztonságos fejlesztési életciklusa](https://www.microsoft.com/sdl) - Biztonságos fejlesztési gyakorlatok
- [Útmutató az AI vörös csapatos teszteléséhez](https://learn.microsoft.com/security/ai-red-team/) - AI-specifikus biztonsági tesztelés
- [Fenyegetésmodellezés AI-rendszerekhez](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI-fenyegetésmodellezési módszertan
- [Adatvédelmi mérnöki megoldások az AI területén](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Adatvédelmet megőrző AI-technikák

### Megfelelőség és irányítás
- [GDPR-megfelelés MI esetén](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Adatvédelmi megfelelés az MI-rendszerekben
- [MI-irányítási keretrendszer](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - A felelős MI megvalósítása
- [SOC 2 az MI-szolgáltatásokhoz](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Biztonsági kontrollok MI-szolgáltatók számára
- [HIPAA-megfelelés MI esetén](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Az egészségügyi MI-re vonatkozó megfelelési követelmények

### DevSecOps és automatizálás
- [DevSecOps-folyamat az AI-hoz](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Biztonságos AI-fejlesztési folyamatok
- [Automatizált biztonsági tesztelés](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Folyamatos biztonsági érvényesítés
- [Infrastruktúra mint kód biztonsága](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Biztonságos infrastruktúra-telepítés
- [Konténerbiztonság AI-hoz](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI-munkaterhelések konténeresítésének biztonsága

### Megfigyelés és incidens reagálás  
- [Azure Monitor for AI Workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Átfogó megfigyelési megoldások
- [MI-biztonsági incidensek kezelése](https://learn.microsoft.com/security/compass/incident-response-playbooks) - MI-specifikus incidenskezelési eljárások
- [SIEM MI-rendszerekhez](https://learn.microsoft.com/azure/sentinel/overview) - Biztonsági információ- és eseménykezelés
- [Microsoft Sentinel fenyegetési információk](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Fenyegetési információs adatfolyamok integrálása a biztonsági megfigyelésbe

## 🔄 Folyamatos fejlesztés

### Maradj naprakész a változó szabványokkal
- **MCP specifikáció frissítések**: Kövesd az MCP hivatalos specifikációváltozásait és biztonsági értesítéseit
- **Fenyegetési hírszerzés**: Iratkozz fel MI biztonsági fenyegetési hírcsatornákra és sérülékenységi adatbázisokra  
- **Közösségi részvétel**: Vegyél részt az MCP biztonsági közösségi beszélgetéseken és munkacsoportokon
- **Rendszeres értékelés**: Végezzen negyedéves biztonsági helyzetértékelést és ennek megfelelően frissítsd a gyakorlatokat

### Hozzájárulás az MCP biztonsághoz
- **Biztonsági kutatás**: Vegyél részt az MCP biztonsági kutatásokban és sérülékenység-bejelentési programokban
- **Legjobb gyakorlat megosztása**: Oszd meg a biztonsági megvalósításokat és tanulságokat a közösséggel
- **Szabványfejlesztés**: Vegyél részt az MCP specifikáció fejlesztésében és biztonsági szabványok kialakításában
- **Eszközfejlesztés**: Fejlessz és ossz meg biztonsági eszközöket és könyvtárakat az MCP ökoszisztéma számára

---

*Ez a dokumentum az MCP biztonsági legjobb gyakorlatokat tükrözi 2026. szeptember 9-én,
az MCP `2026-07-28` specifikációja alapján. A biztonsági gyakorlatokat rendszeresen felül kell vizsgálni,
ahogy a protokoll és a fenyegetési környezet változik.*

## Összefoglalás

Minden műveletet külön-külön engedélyezz, a külső tartalmat kezeld nem megbízhatóként,
és úgy védd az állapotot, hogy ne a handle birtoklására hagyatkozz.

## Mi következik

- Előző: [Biztonsági lecke](./README.md)
- Választható következő: [MCP biztonsági bevált gyakorlatok](./mcp-security-best-practices.md)
- Vissza ide: [A biztonsági modul áttekintése](./README.md)
- Folytasd az alapvető útvonalat: [Egyszerű hitelesítés](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->