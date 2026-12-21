# Místní autentizace pomocí bearer tokenu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server chráněný přihlašovacím údajem typu bearer.

## Co se naučíte

Odešlete požadavek s výukovým tokenem a sledujte, jak je neplatný token odmítnut.

## Předpoklady

Použijte Node.js 26.14.0 LTS. Jde o místní výukový přihlašovací údaj, nikoli o autorizační
server OAuth ani o návrh autentizace pro produkční prostředí. Vzdálená nasazení
vyžadují HTTPS a autorizační tok specifikace.
Projděte si [lekci autentizace](../../../README.md) nejprve.

## Nastavení a spuštění

V tomto adresáři nainstalujte závislosti a sestavte ukázku:

```sh
npm ci
npm run build
```

V PowerShellu vygenerujte náhodný výukový token a spusťte server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Zobrazený token si soukromě zkopírujte; neukládejte ho do repozitáře ani nesdílejte výstup terminálu.
V druhém terminálu PowerShellu v tomto adresáři nastavte
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` a spusťte
`npm run client`.
Připnutý klient vyhledá server a zavolá `get-current-time`.
Výstup vypíše tento nástroj a obsahuje aktuální čas UTC; čas se může lišit.
Server naslouchá pouze na `127.0.0.1:8000`, kontroluje hlavičky Host a Origin a ověřuje
přihlašovací údaj typu bearer při každém požadavku. Nevytváří relaci MCP.

Změňte hodnotu proměnné prostředí klienta a ověřte `401 Unauthorized`. Chybějící
přihlašovací údaje i údaje bez `Bearer` předpony jsou také odmítnuty.

## Pojmy

Přihlašovací údaj typu bearer poskytuje přístup každému, kdo ho předloží. Uchovávejte ho v tajnosti.
Tato ukázka porovnává místní token; nevydává ani neověřuje tokeny OAuth.

## Řešení potíží

Pokud se klient nemůže připojit, zkontrolujte, zda server stále běží, zda oba
terminály používají stejný token a zda port 8000 nezabírá jiný proces.

## Ověřte své znalosti

Je výukový token produkční implementací OAuth? Ne. Tento příklad
používá místní přihlašovací údaj typu bearer a neimplementuje autorizační server.

## Shrnutí

Klient odesílá serveru při každém požadavku místní výukový token.

## Co dál

Pokračujte [řešením autentizace](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->