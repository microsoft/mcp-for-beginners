# Naučte se pracovat s claims podepsaných JWT v TypeScriptu

Tato lekce se řídí [specifikací MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto místní cvičení podepisuje a ověřuje JSON Web Token (JWT) pomocí pevně daného
výukového tajemství. Nespouští server MCP ani neimplementuje OAuth. Nepoužívejte
tajemství ani vygenerované tokeny ke skutečnému ověřování.

## Co se naučíte

Podepište JWT a prohlédněte si claimy vrácené při ověření.

## Předpoklady

Použijte Node.js 26.14.0 LTS a nejprve si přečtěte
[lekci o autentizaci](../../../README.md) nejprve. Z tohoto adresáře
nainstalujte uzamčené závislosti:

```sh
npm ci
```

## Spuštění kódu

```sh
npm run build
```

```sh
npm start
```

Výstup obsahuje vygenerovaný token a dekódované claimy. Časy vydání a expirace
se liší. Pokud ověření selže, podívejte se na chybu vypsanou programem; při žádosti o pomoc
nesdílejte skutečné přihlašovací údaje ani tokeny.

## Pojmy

JWT obsahuje claimy, například subjekt a dobu expirace. Jeho podpis pomáhá odhalit
změny těchto claimů; podepsání tokenu neimplementuje přihlášení OAuth.

## Ověřte si porozumění

Měli byste použít pevně dané tajemství z této laboratoře ke skutečnému ověřování? Ne. Je to
pouze výuková hodnota.

## Shrnutí

Příklad podepisuje a ověřuje výukový token pomocí sdíleného tajemství.

## Co dál

Prozkoumejte [řešení lokální autorizace JWT](../../../solution/typescript/README.md),
které používá vygenerované tajemství a kontroluje rozsah oprávnění.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->