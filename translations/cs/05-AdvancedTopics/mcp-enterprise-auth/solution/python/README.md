# Podniková autentizace v Pythonu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte delegování uživatele, rozšíření client credentials a podnikově spravovanou
autorizaci vůči místnímu IdP, místnímu autorizačnímu serveru MCP a dvěma
místním serverům MCP. Nejprve si přečtěte [přehled lekce](../../README.md) jako první.

> [!CAUTION]
> Jde o výukové fixture, nikoli o produkční kód. Podepisují tokeny pomocí
> dočasných klíčů ES256 generovaných v paměti, používají pevně nastavený čas a směrují
> požadavky „HTTP“ prostřednictvím volání funkcí. Nezveřejňují JWKS, neobměňují
> klíče, bezpečně neukládají tajné údaje ani neotevírají socket. V reálných nasazeních používejte svého poskytovatele identity a
> podporu OAuth v MCP SDK.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS/v systému Linux aktivujte pomocí `source .venv/bin/activate` místo toho.
Jedinou připnutou závislostí je MCP SDK 2.3.0. Nainstaluje také PyJWT a `cryptography`, které
fixture používají k podepisování tokenů. Chcete-li spouštět testy pomocí pytestu, nainstalujte také
`"pytest>=9.2.0,<10"`. Funguje i `unittest` spouštěč ze standardní knihovny.

## Spuštění

```powershell
python -W error demo.py
```

Ukázka spustí osm scénářů a vytiskne jednu zprávu ve formátu JSON. Zpráva nikdy
neobsahuje token. Porovnejte ji s
[očekávaným výstupem](../../README.md#expected-output).

Chcete-li znovu vygenerovat přepisy HTTP v `../../transcripts`, spusťte:

```powershell
python -W error demo.py --write-transcripts
```

Test porovnává uložené přepisy s čerstvým výstupem, proto je znovu vygenerujte
vždy, když změníte fixture.

## Ověření

```powershell
python -W error -m pytest -q
```

Nebo bez pytestu:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Očekávejte 33 úspěšných testů. Nepotřebují síť: jeden test zakáže sockety a
spustí všechny scénáře. Každý test končí auditem, který kontroluje každý vydaný nebo
přijatý token podle limitů z konfigurace, takže tok, který rozšíří
přístup, způsobí selhání testu, který jej spustil. Viz
[Ověření chování](../../README.md#verify-the-behavior) kde jsou testy přiřazené
ke každému kritériu.

## Obsah tohoto adresáře

| Soubor | Popis |
| --- | --- |
| `idp.py` | Podnikový IdP. Přihlašuje uživatele a poté vymění ID token za ID-JAG ((RFC 8693)) podle zásad skupiny. |
| `authorization_server.py` | Autorizační server MCP s vydavatelem obsahujícím cestu. Podporuje `authorization_code` s PKCE, `refresh_token`, `client_credentials`, grant JWT bearer pro ID-JAG a obnovovací tokeny odmítá, pokud nejsou nakonfigurovány. |
| `resource_server.py` | Vrstva HTTP serveru MCP. Ověřuje `typ`, `iss`, `aud`, rozsah a `Mcp-Method` a `Mcp-Name` hlavičky a poskytuje metadata chráněného prostředku. |
| `discovery.py` | Vytváří URL metadat v pořadí SEP-2351 a ověřuje metadata `issuer`. |
| `client.py` | Tři klienti: delegování uživatele, služba a agent EMA. Také kontrola RFC 9207, vyjednávání rozšíření, záložní řešení a přihlašovací údaje přiřazené k vydavateli. |
| `world.py` | Propojuje všechny účastníky do jednoho světa v paměti, směruje požadavky podle hostitele a cesty a odmítá všechny hostitele, které nevlastní. |
| `tokens.py` | Pomocné funkce pro podepisování a ověřování JWT určené pouze pro výuku. |
| `wire.py` | Jednoduché typy požadavků a odpovědí ve stylu HTTP. |
| `asgi.py` | Adaptér ASGI, díky němuž mohou poskytovatelé OAuth v MCP SDK volat fixture v rámci stejného procesu. |
| `demo.py` | Spouští scénáře, tiskne zprávu a vykresluje přepisy. |
| `test_enterprise_auth.py` | Testy. |

## Vyzkoušejte jiné nastavení fixture

`world.build_world()` přijímá pojmenované argumenty, kterými lze měnit vždy jednu věc.
Například vypněte profil ID-JAG v metadatech autorizačního serveru
a přidělte agentovi EMA záložního klienta. V tomto adresáři spusťte:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Očekávaný výstup:

```text
200 ['fallback:authorization_code']
```

Bez `fallback=`agent vyvolá `ExtensionUnavailable` ještě před odesláním
jakéhokoli požadavku na token. Další informace najdete `build_world` v `world.py` o dalších nastaveních, jako je
například `metadata_location`, `issue_refresh_tokens`, `include_iss`, a
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->