# Vícekolová výměna vstupů v TypeScriptu

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se používat typované pomocné funkce elicitationu, podepsaný stav, explicitní vstup uživatele a opakování
s novým ID. Přečtěte si [hranice identity a opakovaného přehrání](../../README.md#protect-continuation-state).

## Požadavky a nastavení

Pro standardní testovací runner použijte Node.js 26.14.0 a Python 3.13.17.
V tomto adresáři:

```powershell
npm ci
npm run build
```

klientské/serverové/základní balíčky mají připnutou verzi 2.4.0, adaptér Node verzi
2.1.2, Zod verzi 4.6.7 a TypeScript verzi 6.0.3. Minimální podporovaná verze modulárního SDK
je 2.0.0; tato ukázka používá novější cíl repozitáře.

Záznam `cross-spawn` připíná commit upstreamového vydání 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`podle konvence repozitáře
pro opravenou závislost, která spouští procesy ve Windows. npm ověřuje
integritu archivu v souboru lockfile; obcházení TLS není potřeba.

## Spusťte

```powershell
npm run client
```

Očekávejte `input_required: original request has ended`. Zadejte `brief` po zobrazení výzvy. Pole
obsahu `complete:` obsahuje `brief note about MCP`.
Opakujte s `decline` nebo `cancel`; očekávejte chybový výsledek bez poznámky.

Pro HTTP nechte tento server spuštěný:

```powershell
npm start -- --http
```

V jiném terminálu:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Průběh je stejný. Server zastavte pomocí Ctrl+C.

## Ověření

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Očekávejte pět úspěšně proběhlých testů a nástroj `preview_note` . Testy spouštějí a zastavují
vlastní servery. Inspector ověřuje vyhledávání; klientské testy SDK prověřují
celou výměnu. Viz [zdroje API a důkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->