# Esettanulmány: Közösségi hálózatokra való közzététel egy ügynökből távoli MCP szerverrel

> **Nyilatkozat:** Számos szolgáltatás és nyílt forráskódú projekt képes közösségi hálózatokra posztolni, és egy csapat közvetlenül is integrálhatja az egyes hálózatok API-ját. Az alábbi forgatókönyvet egyetlen működő példaként mutatjuk be arra, hogyan lehet megtervezni és használni egy **írásra képes távoli MCP szervert**. A Publora egy kereskedelmi szolgáltatás ingyenes szinttel; az itt leírt minták bármely olyan MCP szerverre érvényesek, amely visszavonhatatlan műveleteket hajt végre a felhasználó nevében.

## Áttekintés

A lecke középpontjában az [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Idő:** 20–40 perc, a fiók beállítását nem számítva.
Töltse ki a [dokumentációs esetet](./docs-mcp/README.md) és tekintse át a
[biztonságot](../02-Security/README.md). Ez egy papíralapú gyakorlat; nem
igényel Publora-fiókot vagy hozzáférést közösségi hálózathoz.

Az *írásra képes* eszköz adatokat módosít vagy külső műveletet hajt végre. A tervezet nem
azonos egy kötelező jóváhagyási kapuval. *Idempotencia* azt jelenti, hogy ugyanazon kérés megismétlése
egy dokumentált szerződés értelmében csak egyszer váltja ki a kívánt hatást.
Az OAuth lehetővé teszi a felhasználó számára, hogy korlátozott hozzáférést adjon egy alkalmazásnak anélkül, hogy
jelszót osztana meg. A PKCE (Proof Key for Code Exchange) segít megvédeni az OAuth
engedélyezési kódját az elfogástól.

## Tanulási célok

- Különböztesse meg a piszkozatot a szerver által érvényesített jóváhagyási határtól.
- Azonosítsa a biztonságos eljárást, ha bizonytalan a közzétételi kérés kimenetele.

Az alábbi termékképességek forrása a szállító
[baa17aa7-es revíziójú README-je](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
A forrás-pillanatkép és a hosztolt szolgáltatás eltér. A hosztolt protokollt, közzétételt,
újrapróbálkozási és tesztelési viselkedést itt nem ellenőriztük; egyik
verzióról sincs itt megerősítve, hogy az MCP 2026-07-28 implementációja lenne.

Egy ügynök bejegyzést készíthet több hálózatra, amelyek mindegyike saját API-val és
médiaszabályokkal rendelkezik. Egy közzétételi eszköz elvégezheti a következő lépést, de egy téves hívás
nyilvánossá teheti a tartalmat. Ez az eset az ilyen írási művelet biztonsági intézkedéseire összpontosít.

## Forgatókönyv

Egy kis fejlesztői kapcsolattartó csapat posztokat tervez egy ügynökön belül (Claude, VS Code, Cursor — az ügyfél nem számít). Azt akarják, hogy az ügynök:

- lássa, mely közösségi fiókok vannak kapcsolva a csapathoz,
- posztot tervezzen és azt tervezetként tárolja egy emberi jóváhagyásig,
- képet csatoljon,
- több hálózatra ütemezze egy kiválasztott időpontra,
- és később jelentse az eredményeket.

Kulcsfontosságú, hogy az ügynök *ne legyen képes* véletlen közzétételre, amíg még kísérleteznek.

## Használt eszközök

- [Publora MCP Server](https://github.com/publora/mcp-server) — a szolgáltató
  egy hosztolt Streamable HTTP-szolgáltatást dokumentál közzétételi, ütemezési,
  média- és fiókeszközökkel. A jelenlegi README szerint a LinkedIn-analitika
  a REST API-ján keresztül érhető el, **nem** a hosztolt MCP-ben. A regiszterbejegyzések és
  az eszköznevek nem bizonyítják a protokollmegfelelőséget vagy az engedélyezés biztonságosságát.

## Fogalmi munkafolyamat

Az alábbi sorrend egy tervezett munkafolyamatot ír le, nem pedig ellenőrzött, hostolt
végrehajtást. Mielőtt bármilyen műveletre támaszkodna, ellenőrizze az aktuális eszközsémákat és jogosultságokat.
Ehhez a leckéhez ne csatlakoztasson fiókot, és ne tegyen közzé bejegyzést.

1. **A szerver csatlakoztatása.** A szolgáltató böngészős bejelentkezést dokumentál a támogatott
   OAuth-kliensekhez, más környezetekben pedig API-kulcsokat. A headless futtatás önmagában nem
   jelenti azt, hogy az OAuth nem támogatott. Ellenőrizze a kliens és a
   szerver tényleges képességeit; a hitelesítő adatokat ne tegye verziókezelőbe kerülő konfigurációba.
2. **Kapcsolatok listázása.** Az ügynök meghívja `list_connections` és megkapja a csatlakoztatott fiókokat az azonosítóikkal együtt.
3. **Piszkozat.** Az ügynök meghívja `create_post` *anélkül* , hogy időpontot ütemezne. A bejegyzés piszkozatként kerül mentésre — semmi sem kerül közzétételre.
4. **Média csatolása.** A nyilvános kép-URL-eket ugyanabban a hívásban kell megadni; a szerver letölti és ellenőrzi őket.
5. **Ütemezés.** Miután egy ember jóváhagyta, `update_post` az ügynök az állapotot ütemezettre állítja egy ISO 8601 szerinti időponttal.
6. **Mérés.** Fedezze fel a hálózatához elérhető statisztikai eszközöket.
   A szolgáltató dokumentálja `post_stats` a támogatott Mastodon- és Bluesky-fiókokhoz;
   LinkedIn-analitikához használja annak REST API-dokumentációját, és ne feltételezze
   hogy a régebbi `linkedin_post_stats` MCP-eszköz még mindig elérhető a hosztolt szolgáltatásban.

## Példa parancs

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid folyamatábra

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Technikai megvalósítás

Az alábbi leckék olyan tervezési követelmények, amelyeket írásra képes
integrációban kell értékelni, nem pedig azt állítják, hogy a végre nem hajtott gyártói viselkedést ellenőrizték.

### Nyílt felfedezés, hitelesített végrehajtás

Egy megvalósítás nyilvánossá teheti az eszközsémákat, miközben a végrehajtáshoz engedélyezést követel meg
vagy mindkettőt védheti. Ne feltételezd, hogy a Publora engedélyezi
az anonim hozzáférést `tools/list`: a közzétett forráskód-pillanatkép API-kulcsot ellenőriz az
MCP-kérések kezelése előtt
([forrás](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Az aktuális protokoll szerinti implementációban használjon kérésenkénti metaadatokat és
`server/discover`, ne pedig egy `initialize` kézfogást. Az OAuth által védett műveleteknél
kövesse az aktuális specifikáció szerinti `401` kihívást, a védett erőforrás metaadatait,
és az engedélyezési kiszolgáló felderítésére vonatkozó követelményeket. A nyílt felderítés telepítési
döntés, nem pedig engedély egy eszköz meghívására.

### Regisztráció: dinamikus kliensregisztráció és helyettesítői

A szállító dokumentálja a böngészős OAuth-bejelentkezést, de a hosztolt metaadatokat, a PKCE-t,
a frissítési tokenek viselkedését és a regisztrációs mechanizmusokat itt nem ellenőrizték.
Vizsgálja meg a tényleges védett erőforrás-metaadatokat és a hozzájuk tartozó engedélyezési
kiszolgálót, mielőtt kiválasztaná a regisztrációs folyamatot.

Dinamikus kliensregisztráció (DCR) lehetővé teszi, hogy egy kliens regisztráljon egy engedélyezési
kiszolgálónál. Az MCP 2026-07-28-ban tekintse ezt elavult kompatibilitási viselkedésnek.
Az ajánlott alternatíva a Kliensazonosító-metaadat-dokumentum (CIMD): a kliens
a metaadatait egy HTTPS-URL-en teszi közzé, amelyet saját `client_id`azonosítójaként használ. Az előzetes regisztráció is
támogatott. A kliensek ellenőrzik az engedélyezési válasz kibocsátóját, PKCE-t használnak,
és a kívánt erőforráshoz kérnek tokeneket. Ellenőrizze a tényleges kiszolgálót, mielőtt feltételezné
hogy támogatja a CIMD-t.

### Az eszköz annotációk nem csupán díszítés

A megvalósítás során adjon az eszközöknek hasznos címeket és releváns tippeket:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, valamint `openWorldHint`.

Az ügyfelek ezeket az útmutatásokat használhatják a megerősítési lehetőségek megjelenítésekor. Ezek
nem megbízható útmutatások, nem jelentenek engedélyezést vagy a jóváhagyás kikényszerítését; a szervernek kell érvényesítenie
a saját szabályait. Ellenőrizze az egyes csatlakozók könyvtárainak aktuális felülvizsgálati követelményeit
ahelyett, hogy egységes szabályzatot feltételezne.

### Tegye azonosítókat kizárólag másolhatóvá, kifürkészhetetlenné

A platformazonosítókat innen másold `list_connections` ne pedig találgasd őket.
A szervereden ellenőrizd ezeket az azonosítókat és a tulajdonjogukat, mielőtt változtatnál rajtuk
vagy közzétennél egy bejegyzést. A szolgáltatói oldali elutasítási viselkedést itt nem ellenőriztük.

Utasítsd el az ismeretlen vagy jogosulatlan azonosítókat ahelyett, hogy egy találgatott érték alapján járnál el.

### Hibaüzenet a közzététel előtt, amelyből lehet tanulni

Egyes hálózatok médiát igényelnek. Ellenőrizze a platformonkénti követelményeket, mielőtt
ütemezne, és adjon vissza egy, a hiányzó követelményt azonosító hibát.

Például az, hogy „Az Instagram médiát igényel — csatolj egy képet vagy videót”, cselekvésre ösztönzőbb
mint egy általános `400` hiba.

### Tegye a újrapróbálkozásokat biztonságossá

Ne feltételezd, hogy `create_post` vagy `update_post` elfogad vagy kikényszerít egy
idempotenciakulcsot: a hosztolt működésüket nem ellenőrizték. Nézd meg az aktuális
sémákat, és olvasd el a szolgáltató újrapróbálkozási szabályzatát. Ha egy időtúllépés miatt a közzététel
eredménye bizonytalanná válik, újrapróbálkozás előtt ellenőrizd a meglévő bejegyzést, ne pedig újat hozz létre
helyette.

Egy Ön által vezérelt kiszolgáló esetén fogadjon el egy idempotenciakulcsot, rendelje azt a hívóhoz és
a kéréshez, utasítsa el az ütköző újrafelhasználást, és az azonos
újrapróbálkozások esetén adja vissza a rögzített eredményt. Tesztelje a duplikált és párhuzamos kéréseket egy injektált közzétételi
szolgáltatóval, mielőtt erre a garanciára támaszkodna.

### Biztosítson tesztelési módot, amely semmit sem tesz közzé

Használjon a szolgáltató által dokumentált sandboxot vagy injektált közzétevőt írási
útvonalak tesztelésekor. Egy kitalált célkarakterlánc nem jelent biztonsági határt; ne feltételezze, hogy megakadályozza a közzétételt.
.

Az Ön által felügyelt szerver esetén különítse el a tesztelési hitelesítő adatokat és célállomásokat az
éles környezettől, tesztelje a jóváhagyás és az ismételt kérések kezelését, és győződjön meg arról, hogy a
közzétevő nem kapott valódi fiókra vonatkozó kérést. Ne futtasson módosító próbákat pusztán
annak kiderítésére, hogy létezik-e nem dokumentált üres művelet.

## Gyakorolj és ellenőrizd

A fenti forgatókönyv alapján írjon háromlépéses javaslatot: mutassa meg a piszkozatot és
a célállomást egy embernek, rögzítse a jóváhagyást, majd ütemezze a jóváhagyott tartalmat.
Tegyük fel most, hogy az ütemezési hívás időtúllépés miatt megszakad. Ne küldjön vakon egy második írási műveletet:
először vizsgálja meg a meglévő bejegyzést és a szolgáltató újrapróbálkozási szerződését. Egy prompt
önmagában nem kényszeríti ki a jóváhagyást; egy szabályzati rétegnek vagy külön hitelesítő adatoknak kell
kikényszeríteniük.

Ha egy csak olvasási célú felderítési kérés sikertelen, ellenőrizd a szolgáltató hitelesítési és
protokolldokumentációját. Ne teszteld a jogosultságokat azzal, hogy éles
fiókba teszel közzé. Dokumentált sandbox hiányában ezt a gyakorlatot csak papíron végezd.

## Összefoglaló

- A közzétételi lépés a böngészőből ugyanabba a beszélgetésbe került át, ahol a tartalom készül, a piszkozatközpontú munkamódszer pedig biztosítja, hogy ember is részt vegyen a folyamatban. Pontosan fogalmazzunk arról, hogy ez mit jelent: a piszkozat egy szokás, nem pedig határvonal. Ugyanaz a hitelesítő adat használható ütemezésre vagy közzétételre, ezért akinek valódi jóváhagyási kapura van szüksége, annak ezt az eszközfelületen kívül kell érvényesítenie — külön hitelesítő adatokkal vagy a szerver elé helyezett szabályzati réteggel.
- A hálózatonkénti eltéréseket — a médiakövetelményeket, a szálkezelést és a válaszvezérlőket — egyszer, a szerverben kezelik, nem pedig minden, vele kommunikáló ügynökben.
- A gyártó több kliensintegrációt dokumentál. Hogy egy adott
  integráció támogatja-e az aktuális protokoll szerinti felderítést vagy a CIMD-t, azt ellenőrizni kell
  külön; itt egyiket sem ellenőriztük.

## Hivatkozások

- [Publora MCP-kiszolgáló (forrás)](https://github.com/publora/mcp-server)
- [Publora API- és MCP-dokumentáció](https://docs.publora.com)
- [MCP-nyilvántartási bejegyzés: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP-specifikáció — Engedélyezés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-specifikáció — Eszközök és annotációk](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Mi következik

- Előző opcionális eset: [API Management](./apimsample.md)
- Vissza: [Esettanulmányok áttekintése](./README.md)
- Az esetek után: [Haladó témák](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->