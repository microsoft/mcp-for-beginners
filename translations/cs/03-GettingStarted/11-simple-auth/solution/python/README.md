# Ověřování přístupových tokenů OAuth s omezeným rozsahem oprávnění

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server MCP, který přijímá tokeny s omezeným rozsahem oprávnění od důvěryhodného vydavatele.

## Co se naučíte

Ověřit podpis a deklarace tokenu a vyžadovat konkrétní rozsah oprávnění.

## Předpoklady

Použijte CPython **3.13.17**, **mcp==2.3.0**, a **PyJWT==2.15.1**.
Potřebujete důvěryhodného vydavatele, který může pro tento místní prostředek vydat přístupový token.
Terminologii JWT, RS256 a JWKS najdete v
[laboratoři JWT](../../code/jwt-lab/python/README.md).

## Nastavení a spuštění

V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systému macOS nebo Linux použijte `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`. Krok kopírování zachová existující soubor
`.env` souboru.
Nastavte `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, a `MCP_RESOURCE` pro váš důvěryhodný
autorizační server a místní koncový bod. Prostředek musí být
`http://127.0.0.1:8000/mcp` pro tento příkaz ke spuštění.
Získejte přístupový token s tímto prostředkem/audience a přesným rozsahem oprávnění
`Admin.Write`; nastavte `MCP_ACCESS_TOKEN`. Ověřovač vyžaduje `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, a řetězec `scope` oddělený mezerami.
Nastavení vydavatele musí odpovídat přesné adrese URL vydavatele uvedené v tokenu.
Mimo místní vývoj používejte pro vydavatele a JWKS HTTPS.

```powershell
python server.py
```

V dalším terminálu se stejným prostředím spusťte `python client.py`.
Výsledek obsahuje aktuální čas s posunem `+00:00` od UTC.
Nikdy nepotvrzujte do úložiště `.env`. `util.py` ověřuje tokeny; už je negeneruje
ani nezapisuje přihlašovací údaje do `.env`.

## Co se naučíte a ověříte

Server ověřuje podpisy RS256 prostřednictvím nakonfigurované adresy URL JWKS,
vydavatele, audience, platnosti, deklarací identity a přesné shody rozsahu oprávnění.
SDK `AuthSettings(validate_token_resource=True)` přidává vazbu na prostředek.
SDK poskytuje metadata chráněných prostředků podle RFC 9728 a výzvy 401;
RFC 8707 váže vydané tokeny na tento prostředek.
Server nepředává přístupové tokeny jiné službě.

Tato [základní fáze](../../code/basic/python/README.md) používá tento ověřovač, ale
vyžaduje `mcp:read`; tato fáze ukazuje jinou autorizační zásadu.
Laboratoř [JWT](../../code/jwt-lab/python/README.md) vysvětluje podpisy, nikoli
vydávání tokenů OAuth. Ani jedna fáze nenahrazuje skutečný autorizační server.

Spusťte [sdílené testy v Pythonu](../../../tests/python/README.md) z
kořene repozitáře. Testují skutečný HTTP listener a testovacího vydavatele JWKS,
chybně formátované hlavičky Bearer, neplatné podpisy, vydavatele,/audience,/platnost,
chyby, kontroly přesné shody rozsahu oprávnění, metadata, časová razítka UTC a kontroly hlaviček Host/a Origin.
Tyto offline testy neověřují integraci s externím vydavatelem ani interaktivní
přihlášení/PKCE; k tomu je potřeba samostatně nakonfigurovaný autorizační server.

Zdrojový vzor: [autorizace oficiálního SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Ověřte si porozumění

Vydává tento server tokeny? Ne. Ověřuje přístupové tokeny z nakonfigurovaného
autorizačního serveru.

## Řešení problémů

Pokud se klient nemůže připojit, zkontrolujte, zda server běží na portu 8000.
Při chybě 401 nebo 403 zkontrolujte vydavatele tokenu, audience, platnost a to, zda
`Admin.Write` rozsah oprávnění odpovídá nastavení. Nesdílejte token ani protokoly, které obsahují
jej.

## Shrnutí

Server ověřuje tokeny poskytnuté vydavatelem a vynucuje požadovaný rozsah oprávnění.

## Co dál

Pokračujte k [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->