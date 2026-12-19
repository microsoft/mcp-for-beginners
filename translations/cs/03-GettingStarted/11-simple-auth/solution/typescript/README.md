# Místní autorizace JWT

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server, který ověřuje podepsaný výukový token a jeho rozsah oprávnění.

## Co se naučíte

Vygenerujete token, zavoláte chráněný nástroj a prozkoumáte odmítnutí kvůli nedostatečnému rozsahu oprávnění.

## Předpoklady

Použijte Node.js 26.14.0 LTS. Toto místní cvičení s HS256 učí ověřování tokenů a
kontrolu rozsahu oprávnění, nikoli produkční OAuth. Nezpřístupňujte ho veřejně ani znovu nepoužívejte jeho
výukové tokeny.
Projděte si [lekci o ověřování](../../README.md) jako první.

## Nastavení a spuštění

V tomto adresáři nainstalujte závislosti a sestavte projekt:

```sh
npm ci
npm run build
```

Vygenerujte podpisové tajemství v PowerShellu a potom krátkodobý token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generátor uloží token do ignorovaného `.env.token` souboru, aniž by ho
vypsal nebo změnil `.env`. Vygenerování dalšího tokenu nahradí `.env.token`.
Token nesdílejte ani soubor neodevzdávejte. Přístup k souboru omezte pomocí oprávnění
operačního systému. Platnost tokenu vyprší za jednu hodinu.
V systémech POSIX generátor před zápisem nastaví oprávnění pouze pro vlastníka,
a to i při nahrazování existujícího souboru. Ve Windows nastavte ACL souboru
sami; bity režimu POSIX neposkytují ochranu pomocí ACL ve Windows.
Ve druhém terminálu v tomto adresáři spusťte `npm run client`. Klient načte
tento token a pevně nastaví `2026-07-28`;
server ověřuje HS256, dobu platnosti, vydavatele, cílovou skupinu, uživatele a `User.Read` rozsah oprávnění
při každém požadavku. Při restartování serveru nastavte stejný `JWT_SECRET` .

Server naslouchá na adrese `127.0.0.1:8000/mcp`, odmítá nedůvěryhodné hodnoty hlavičky Host/a hodnoty Origin
a neudržuje transporty relací. `process-files` obdrží svůj seznam souborů
výslovně, místo aby uchovával skrytý stav jednotlivých relací. Klient
uvádí `Files processed: 3`: příklad počítá dodané názvy; tyto soubory
nečte. V souboru `src/server.ts`změňte požadovaný rozsah oprávnění z `User.Read`
na `User.Write`, znovu sestavte a restartujte server, abyste zaznamenali `403`. Po dokončení obnovte původní
rozsah oprávnění a znovu sestavte projekt.

## Pojmy

JSON Web Token (JWT) obsahuje údaje, jako jsou jeho vydavatel a cílová skupina.
HS256 podepisuje token pomocí sdíleného tajemství; rozsah oprávnění označuje konkrétní oprávnění.
Toto místní cvičení není autorizační server OAuth.

## Řešení problémů

Pokud klient nebo skript pro kontrolu tokenu vypíše `Run npm run generate first`,
spusťte `npm run generate` v tomto adresáři, abyste vytvořili `.env.token`, a potom to zkuste znovu.

Pokud klient obdrží `401`, vygenerujte nový token se stejným `JWT_SECRET`
jaký používá spuštěný server. Pokud je spojení odmítnuto, zkontrolujte, zda server
běží.

## Spuštění regresních testů

V tomto adresáři spusťte `npm test` pro regresní testy generování tokenů a souboru s tokenem
. Tyto testy spouští také sdílená sada validačních testů v JavaScriptu.
Test oprávnění POSIX se ve Windows přeskočí a neověřuje ACL ve Windows.

## Ověřte si, co jste se naučili

Zajišťuje přístup samotný platný podpis? Ne. Tento server kontroluje také
údaje v tokenu a požadovaný rozsah oprávnění.

## Shrnutí

Server kontroluje podpis tokenu, jeho údaje a požadovaný rozsah oprávnění.

## Co dál

Pokračujte lekcí [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->