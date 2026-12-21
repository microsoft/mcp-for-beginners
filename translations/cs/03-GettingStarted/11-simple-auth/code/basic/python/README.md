# Zabezpečení koncového bodu MCP

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Připojte místního klienta MCP k serveru chráněnému tokenem od vydavatele.

## Co se naučíte

Nakonfigurovat ověřování tokenů a rozlišovat mezi ověřováním a vydáváním tokenů.

## Předpoklady

Použijte CPython **3.13.17**, **mcp==2.3.0**, a **PyJWT==2.15.1**.
Potřebujete důvěryhodného vydavatele, který může vydat přístupový token pro tento místní prostředek.
Terminologii JWT, RS256 a JWKS najdete v [laboratoři JWT](../../jwt-lab/python/README.md).

## Nastavení a spuštění

Z tohoto adresáře:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systému macOS nebo Linux použijte `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`. Krok kopírování zachová existující
`.env` soubor.
Nastavte `OAUTH_ISSUER` a `OAUTH_JWKS_URL` na důvěryhodného vydavatele a jeho veřejnou adresu URL
sady klíčů a nastavte
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Získejte od tohoto vydavatele přístupový token RS256 s hodnotou audience//resource nastavenou
na `MCP_RESOURCE` a přesným rozsahem `mcp:read`. Vložte jej do `MCP_ACCESS_TOKEN`.
Mimo místní vývoj používejte pro vydavatele a JWKS protokol HTTPS.

```powershell
python server.py
```

Spusťte `python client.py` ve druhém terminálu se stejným prostředím.
Klient vyhledá moderní server a zavolá `get_time`, který vrací
časové razítko v UTC s informací o časovém pásmu. Nikdy nepotvrzujte `.env` ani nepoužívejte klíč API poskytovatele jako přístupový token
MCP.

## Co se naučíte

Metody oficiálního SDK `TokenVerifier` a `AuthSettings` vynucují ověřování,
přesné rozsahy a vazbu na prostředek. Tato fáze používá sdílený
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), který ověřuje podpisy RS256
podle JWKS, vydavatele, publika, požadovaných identifikačních nároků a
platnosti. Fáze s řešením vyžaduje `Admin.Write` místo `mcp:read`.
Nezůstává zde žádný pevně zakódovaný token ani vlastní middleware pro parsování hlaviček.

SDK zveřejňuje `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Neověřená volání obdrží odpověď 401 s `WWW-Authenticate` a odkazem na metadata.
Platné tokeny bez požadovaného rozsahu obdrží odpověď 403.
Požadavek na token pro přesný prostředek odpovídá RFC 8707.
Tento příklad používá existující token; nepředvádí interaktivní
přihlášení, souhlas ani PKCE.

Spusťte [sdílené testy Pythonu](../../../../tests/python/README.md) z kořenového adresáře
úložiště. Používají místního vydavatele JWKS určeného pouze pro testování se skutečnými podpisy RSA,
nikoli ověřovač, který ověřování obchází. Integrace s externím vydavatelem vyžaduje
přihlašovací údaje a důvěryhodného vydavatele.

Vzor zdrojového kódu: [autorizace oficiálního SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Ověřte své porozumění

Vydává tento příklad přístupové tokeny? Ne. Ověřuje tokeny od důvěryhodného
vydavatele.

## Řešení problémů

Pokud se klient nemůže připojit, zkontrolujte, zda server běží na portu 8000.
Při chybě 401 nebo 403 ověřte, že se shodují vydavatel, publikum, platnost tokenu a `mcp:read`
rozsah nastavený v konfiguraci. Nesdílejte token ani protokoly, které jej obsahují.

## Shrnutí

Server před obsloužením požadavku ověří token vydaný poskytovatelem.

## Co dál

Pokračujte [řešením ověřování](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->