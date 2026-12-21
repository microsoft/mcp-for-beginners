# Modul 02 migrációs bizonyítékai

Megfigyelés dátuma: **2026. december 3. (UTC)**. Ez a jelentés az angol nyelvű
Modul 02 leckéit és `samples/cimd-dcr-auth`tartalmazza, nem a teljes tananyagot.
A migráció a különálló függőségfrissítésre épül, amely itt található
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Nem vonja össze, nem módosítja és nem váltja fel azt a pull requestet.

## Cél és eredet

- Protokoll: [MCP `2026-07-28`][spec]a legújabb hivatalos stabil verzió
  a validálás napján megfigyelve.
- Futókörnyezet: Node.js **26.14.0**, npm **11.21.3**.
- Hivatalos TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, a hivatalos kiadás forrásából, a következő commitnál készült:
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  A lefordított CLI `--version` értéke `2.17.0`.

A példa az ellenőrzött SDK-deklarációkat és a következő upstream forrásokat követi:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([modern kiszolgálói factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitívregisztráció és hatóköri kihívások][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-folyamatvezérlés és kibocsátóhoz kötés][oauth]).

Ezek forráshivatkozások, nem azt állítják, hogy a tananyag példája egy upstream példából származik
A tananyag tesztjei eredeti integrációs kódok.

## Natív parancsok eredményei

Innen futtatva: `02-Security/samples/cimd-dcr-auth` a fenti futtatókörnyezettel:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Ellenőrzés | Megfigyelt eredmény |
| --- | --- |
| Tiszta telepítés lockfile alapján | Sikeres |
| TypeScript szigorú build | Sikeres |
| Natív tesztek | 21 sikeres, köztük az eredeti 12 teszt |
| Valódi Inspector CLI-integráció | 1 sikeres: eszközök listázása, mindkét eszköz meghívása |
| Korábbi natív npm audit | Kilépési kód: 0; nem talált problémát |
| Végső auditfrissítés | NEM ELLENŐRZÖTT: HTTP 429; közvetlen TLS-hiba a regisztrációs adatbázissal |

`test:inspector` a `INSPECTOR_CLI` megadása szükséges a telepített vagy
forrásból buildelt 2.17.0-s CLI-belépési pont megadásához. A fájlt ugyanazzal a Node
futtatható fájllal indítja, mint a tesztfuttatót. Nem telepíti globálisan az Inspectort, és nem
használja senki elmentett OAuth-hitelesítő adatait.

Az Inspector npm-csomagját nem sikerült ellenőrizni: a konfigurált regisztrációs adatbázis
az audit előkészítésekor nem biztosította a 2.17.0-s csomagot. Az itt végrehajtott
futtatás a hivatalos **forrásból készült build bizonyítéka,**, nem pedig bizonyíték
arra, hogy a `npx` minden regisztrációs adatbázisból feloldja ezt a kiadást.

A konfigurált regisztrációs adatbázissal végzett végső tanácsadói frissítés HTTP-válasza
`429 Too Many Requests`. Egy külön kérés a következőhöz: `registry.npmjs.org` sikertelen volt
a TLS-kézfogása; a TLS-ellenőrzést nem kapcsoltuk ki. Egy korábbi sikeres
audit nem talált problémát, de egyik sikertelen frissítés sem tekinthető tiszta auditnak.

## Mit vizsgálnak a tesztek

Az erőforrás-kiszolgáló ugyanazt az alkalmazás factoryt és JWT-ellenőrzőt használja
a tesztekben és a normál indításkor. Éles hitelesítési megkerülés nincs.
Az elkülönített kibocsátó csak itt létezik: `test/` és minden tesztfixture-hez új aláíró
kulcsokat állít elő.

- Valódi HTTP `server/discover`, `tools/list`, valamint mindkét `tools/call`
  művelet; modern kérésmetaadatok és tükrözött fejlécek.
- `resultType: "complete"`privát discovery,/lista-cache-jelzések, nem támogatott
  verzió `-32022`a régi inicializálás elutasítása, valamint `405` a következőkhöz:
  munkamenet-stílusú GET/és DELETE műveletek.
- JWT-ellenőrzés, hiányzó és hibás engedélyezés, lejárat, kibocsátó,
  közönség, kliensazonosság, hatókörök, Host- és Origin-viselkedés.
- `403 insufficient_scope` felfedezhető hatóköri kihívással, mielőtt a
  `greet` elindul; `registration-info` a hitelesített hívók számára továbbra is elérhető.
- Hivatalos SDK-val végzett S256 engedélyezési kódcsere erőforrás-indikátorokkal.
  A tesztkibocsátó a kódot a kihíváshoz, a klienshez, az átirányítási URI-hoz
  és az erőforráshoz köti, majd valódi, az erőforrás-kiszolgáló által elfogadott JWT-t ad ki.
- RFC 9207 szerinti kibocsátó-ellenőrzések a csere előtt, a kibocsátó pontos összehasonlítása és
  kibocsátókulcs szerinti regisztráció másik engedélyezési kiszolgáló kiválasztásakor.
- DCR-kérés/válasz-kompatibilitás, CIMD-azonosító/dokumentumformátuma, valamint
  a szolgáltatáshibák hibaként való megőrzése, nem hitelesítési
  sikernek vagy érvénytelen felhasználói tokenre való visszaesésnek tekintve.

Ez a példa nem hirdet erőforrásokat, promptokat, feliratkozásokat, alkalmazásállapot-kezelőket vagy MRTR
interakciókat. Ezek biztonsági követelményeit
a leckék ismertetik, nem pedig tesztlefedettségként mutatják be.

## Dokumentáció és a lefedettség korlátai

Mind a hat angol nyelvű biztonsági lecke és a példa README-fájlja megadja a cél
verziót, valamint az aktuális engedélyezési/biztonsági forrásokat. A megadott hivatkozások
javításai bekerültek. A fordítások és a lefordított képek változatlanok;
a fordítási munkafolyamatnak ezeket az angol forrásokból kell újragenerálnia.

Fordítási források, a következőhöz képest: `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

A Markdown célzott ellenőrzése továbbra is **sikertelen** a meglévő formázási problémák miatt:
az eredeti hét dokumentumban 659 találat, míg a változatlan biztonsági alapverzióban 666.
A sortördelési hossz figyelmen kívül hagyásával végzett külön összehasonlítás
272, illetve 278 találatot mutat. A migráció nem állítja, hogy a lintelés hibamentes,
és nem tiltja le a teljes adattárra vonatkozó lintelési szabályokat.

A Markdown-hivatkozások célzott ellenőrzése mind a 37 helyi fájlhivatkozást feloldotta, és ellenőrizte
az új kérdésmodell-horgonyokat. A 77 különböző külső URL közül 75 válaszolt
sikeresen. Az ISO 27001-oldal HTTP 403-as, a hivatkozott Microsoft
Tech Community API Management-cikk pedig HTTP 400-as választ adott; mindkettő
**nem ellenőrzött,**, nem minősítettük hibásnak, és nem számoltuk észrevétlenül sikeresnek.
A nyers HTML-hivatkozások, a kódblokkokban szereplő URL-ek és a nem kapcsolódó horgonyok
nem tartoztak az ellenőrzés körébe.

Az OAuth-tesztek egy loopback kibocsátóval szimulálják a hozzájárulást és az átirányításokat.
Nem valódi identitásszolgáltatóval végzett/böngészőtesztek. A nyilvános HTTPS-en elérhető CIMD
tárhelyszolgáltatása és lekérése, a valódi felhasználói hozzájárulás, a szolgáltatói irányítópult beállításai,
a frissítési tokenekre vonatkozó szabályzat, a felhőtelepítés és az éles SSRF/kimenő forgalom
érvényesítése továbbra is **nem ellenőrzött.**. Használjon karbantartott engedélyezési szolgáltatót,
és kövesse az [aktuális engedélyezési][auth] és [biztonsági útmutatást][security]
az üzembe helyezés előtt.

A függőségaudit egy adott időpontban kapott csomagkezelői eredmény, nem pedig
biztonsági tanúsítvány, a GitHub-riasztások rendezése vagy az összes
eszköz viselkedésének auditja. A nyers riasztási rekordok és a privát auditadatok nem szerepelnek
ebben a nyilvános jelentésben.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->