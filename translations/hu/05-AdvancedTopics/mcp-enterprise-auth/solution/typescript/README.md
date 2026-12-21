# Vállalati hitelesítési labor: TypeScript-megoldás

> Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez az átültetés a labor alapvető szerződését folyamaton belül futtatja, ugyanazokkal a helyi kibocsátókkal,
közönségekkel és kliensazonosítókkal, mint a [Python-megoldás](../python/README.md). Ehhez
nincs szükség MCP SDK-ra, mert tokenek kibocsátását és ellenőrzését fedi le, nem pedig az
MCP-átvitelt. Minden futás létrehozza a saját aláírókulcsait, így a tárolóban nincsenek
kulcsok.

## Előfeltételek

- Node.js 26.14.0
- Nincs szükség felhő-erőforrásokra, fiókokra vagy hálózati hozzáférésre

## Futtatás

Ebből a mappából futtasd:

```powershell
npm ci
npm run build
npm test
```

A következőkre számíts: `tests 13`, `pass 13`és `fail 0`Az egyes forgatókönyvek
token nélküli összefoglalójának kiírásához futtasd a következőt: `npm start`.

## Mit bizonyítanak a tesztek

Minden teszt egy auditálással zárul, amely a(z) `src/audit.ts`segítségével ellenőrzi az összes tokent, amelyet
kibocsátottak vagy elfogadtak, és hibát jelez, ha bármelyik folyamat kibővítette a hozzáférést. Annak a folyamatnak, amelynek le kell
állnia, nincs tokenválasza és eszközeredménye sem.

| Feltétel | Teszt |
| --- | --- |
| Három különböző közönség az ID-JAG-váltás során, és az MCP-kiszolgáló elutasít egy ID-JAG-tokent | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| A kliens-hitelesítő adatokkal kapott tokennek nincs felhasználói alanya, ezért nem hívhat meg felhasználó-delegált eszközt | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| A nem megfelelő közönségnek szóló tokent elutasítja a rendszer, a megfelelő közönségű kontrolltoken viszont elfogadható | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Visszaesés a felhasználó-delegálásra, ha az EMA nincs meghirdetve | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Tiszta hibakezelés, ha az EMA kötelező, vagy nincs visszaesési lehetőség | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Az RFC 9207 szerinti `iss` eltérés leállítja a klienst, mielőtt bármilyen tokenkérelem történne | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Az elutasított frissítési token azonos hatókörökkel történő újbóli engedélyezéshez vezet | `handles a declined refresh token by re-authorizing with the same scopes` |
| Nincs `offline_access` kérelem, ha az AS nem sorolja fel | `doesn't ask for offline_access when the AS doesn't list it` |
| A frissítés soha nem bővíti a hatóköröket | `never lets a refresh add scopes` |
| Elérési útvonalat tartalmazó metaadat-URL-ek a SEP-2351 szerinti sorrendben | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| A hitelesítő adatok kibocsátó szerint vannak kulcsolva | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Felhasználó-delegálás PKCE-vel, `resource`, valamint jogosultságszint-emeléssel | `user delegation steps up to notes:write and acts for Alice` |

Ha eltávolítod a `iss` összehasonlítást a(z) `checkAuthorizationResponse` fájlban található
`src/client.ts`, akkor a két RFC 9207-teszt meghiúsul.

## Amit ez az átültetés nem fed le

A Python-labor ezeket is lefedi, ez az átültetés viszont nem:

- Az MCP Python SDK hitelesítési szolgáltatói a tesztadatokkal
- CIMD- és DCR-regisztráció a kiszolgáló áthelyezése után, valamint a DCR `application_type`
- Az ID-JAG-állítások megsértéseit és az IdP-csoportházirendet bemutató táblázatok
- Egy teszt, amely eltérő `Mcp-Method` vagy `Mcp-Name` fejléceket küld. A
  erőforrás-kiszolgáló ellenőrzi ezeket, de ebben az átültetésben egyetlen teszt sem küld eltérést.
- Az átirat és a README konzisztencia-ellenőrzései

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->