# Vállalati hitelesítés Pythonban

> Ez a lecke a [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtassa a felhasználói delegálást, az ügyfél-hitelesítő adatok kiterjesztését és az Enterprise-Managed
Authorization funkciót egy helyi IdP-vel, egy helyi MCP-hitelesítési kiszolgálóval és két
helyi MCP-kiszolgálóval. Először olvassa el a [lecke áttekintését](../../README.md) .

> [!CAUTION]
> Ezek oktatási célú tesztfixture-ök, nem éles használatra szánt kódok. A tokeneket
> memóriában generált, eldobható ES256-kulcsokkal írják alá, rögzített órát használnak, és az
> „HTTP”-kéréseket függvényhívásokon keresztül irányítják. Nem tesznek közzé JWKS-t, nem cserélnek
> kulcsokat, nem tárolnak biztonságosan titkokat, és nem nyitnak socketet. Éles rendszerekben használja az identitásszolgáltatóját és
> az MCP SDK OAuth-támogatását.

## Előfeltételek és beállítás

Használja a Python 3.13.17-et. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en/Linuxon ezzel aktiválja: `source .venv/bin/activate` helyette.
Az egyetlen rögzített verzió az MCP SDK 2.3.0. Ez telepíti a PyJWT-t és a `cryptography`, amelyeket
a tesztfixture-ök használnak a tokenek aláírásához. A tesztek pytesttel való futtatásához telepítse még a
`"pytest>=9.2.0,<10"`. A standard könyvtár `unittest` futtatója is használható.

## Futtatás

```powershell
python -W error demo.py
```

A bemutató nyolc forgatókönyvet futtat, és egyetlen JSON-jelentést ír ki. A jelentés soha nem
tartalmaz tokent. Hasonlítsa össze a
[várt kimenettel](../../README.md#expected-output).

A HTTP-átiratok újragenerálásához a `../../transcripts`fájlban futtassa a következőt:

```powershell
python -W error demo.py --write-transcripts
```

Egy teszt összehasonlítja a verziókövetésben szereplő átiratokat az újonnan generált kimenettel, ezért generálja újra őket
minden alkalommal, amikor módosít egy tesztfixture-öt.

## Ellenőrzés

```powershell
python -W error -m pytest -q
```

Vagy pytest nélkül:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

33 sikeres tesztre számítson. Nincs szükségük hálózatra: az egyik teszt letiltja a socketeket, és
az összes forgatókönyvet lefuttatja. Minden teszt végén egy ellenőrzés összeveti az összes kiadott vagy
elfogadott tokent a konfigurációból származó korlátozásokkal, így ha egy folyamat bővíti a
hozzáférést, az azt futtató teszt meghiúsul. Lásd:
[A működés ellenőrzése](../../README.md#verify-the-behavior) az egyes kritériumokhoz rendelt
teszteket.

## Mi található ebben a könyvtárban

| Fájl | Feladata |
| --- | --- |
| `idp.py` | Vállalati IdP. Bejelentkezteti a felhasználókat, majd egy ID-tokent ID-JAG-re cserél (az RFC 8693 szerint) csoportházirend alapján. |
| `authorization_server.py` | MCP-hitelesítési kiszolgáló útvonalat tartalmazó issuerrel. Támogatja a `authorization_code` PKCE-vel használható `refresh_token`, `client_credentials`folyamatot, valamint az ID-JAG-okhoz használható JWT bearer grantet. Frissítési tokeneket csak konfigurálás esetén ad ki. |
| `resource_server.py` | MCP-kiszolgáló HTTP-rétege. Ellenőrzi a `typ`, `iss`, `aud`hatókört és a `Mcp-Method` valamint a `Mcp-Name` fejléceket, továbbá kiszolgálja a védett erőforrások metaadatait. |
| `discovery.py` | A metaadat-URL-eket a SEP-2351-ben meghatározott sorrendben állítja össze, és ellenőrzi a metaadatokat `issuer`. |
| `client.py` | A három kliens: felhasználói delegálás, szolgáltatás és EMA-ügynök. Emellett az RFC 9207 ellenőrzése, a kiterjesztések egyeztetése, a tartalékmegoldás és az issuer alapján kulcsolt hitelesítő adatok. |
| `world.py` | Összekapcsolja a résztvevőket egyetlen memóriabeli környezetben, a kéréseket gazdagép és útvonal szerint irányítja, és elutasít minden olyan gazdagépet, amelyet nem ő kezel. |
| `tokens.py` | Kizárólag oktatási célú JWT-aláíró és -ellenőrző segédfüggvények. |
| `wire.py` | HTTP-alakú kérés- és válaszobjektumok. |
| `asgi.py` | ASGI-adapter, amely lehetővé teszi, hogy az MCP SDK OAuth-szolgáltatói folyamaton belül hívják meg a tesztfixture-öket. |
| `demo.py` | Futtatja a forgatókönyveket, kiírja a jelentést és megjeleníti az átiratokat. |
| `test_enterprise_auth.py` | A tesztek. |

## Próbáljon ki egy másik tesztfixture-beállítást

`world.build_world()` kulcsszóargumentumokat fogad, amelyek egyszerre csak egy dolgot módosítanak.
Például kapcsolja ki az ID-JAG-profilt a hitelesítési kiszolgáló metaadataiban,
és adjon tartalékklienst az EMA-ügynöknek. Ebben a könyvtárban futtassa a következőt:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Várt kimenet:

```text
200 ['fallback:authorization_code']
```

A `fallback=`nélkül az ügynök hibát dob `ExtensionUnavailable` mielőtt elküldené
a tokenkérést. A többi beállításról a `build_world` fájlban olvashat, `world.py` például az olyanokról,
mint a `metadata_location`, `issue_refresh_tokens`, `include_iss`és a
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->