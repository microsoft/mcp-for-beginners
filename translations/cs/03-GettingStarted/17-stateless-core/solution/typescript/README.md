# Bezstavové jádro v TypeScriptu

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se moderní vyjednávání, metadata pro jednotlivá volání, explicitní handly a round-robin
směrování. Přečtěte si [lekci a upozornění týkající se identity pouze pro místní použití](../../README.md)
před spuštěním režimu HTTP.

## Předpoklady a nastavení

Pro standardní testovací runner ze standardní knihovny použijte Node.js 26.14.0 a Python 3.13.17.
V tomto adresáři:

```powershell
npm ci
npm run build
```

Modulární balíčky klienta/serveru/a jádra jsou připnuté k verzi 2.4.0, adaptér Node.js k verzi
2.1.2, Zod k verzi 4.6.7 a TypeScript k verzi 6.0.3. Minimální podporovaná verze modulárního SDK
je 2.0.0; ukázka používá novější cíl repozitáře.

Záznam `cross-spawn` připíná upstreamový commit vydání 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, podle konvence repozitáře
pro upravenou závislost, která spouští procesy ve Windows. npm ověřuje
integritu archivu v souboru lockfile; není třeba obcházet TLS.

## Spuštění

```powershell
npm run client
```

Klient zkouší skutečný server STDIO s automatickým vyjednáváním, které podporují pouze moderní verze.
Očekávejte zjištění nástrojů, jejich dva názvy a výsledek obsahující `guide`.

Pro HTTP nechte tento server běžet:

```powershell
npm start -- --http
```

V jiném terminálu:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Očekávejte `guide` ve výsledku. Testy ověřují, že vrácená replika se liší
od repliky vytvořené při spuštění. Server zastavte stisknutím Ctrl+C.

## Ověření

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Očekávejte pět úspěšných testů z `test_protocol.py`, poté jeden úspěšný test z
sdíleného `test_transcript.py`a dva vypsané nástroje. Testy spouštějí a zastavují
vlastní servery. Informace o původu API a omezeních důkazů najdete v [lekci](../../README.md#inspector-and-source-provenance).

## Proč server obaluje transport STDIO

Specifikace říká, že server **MUST** odpovědět na požadavek, jehož verzi protokolu
neimplementuje, pomocí `UnsupportedProtocolVersionError` (`-32022`)a že
každý požadavek přijímá nebo odmítá nezávisle
([Vyjednávání verze protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 `serveStdio` kontroluje verzi pouze při navazování připojení.
Po prvním moderním požadavku předává všechny další požadavky dál bez kontroly.

`server.ts` proto předává malý `VersionCheckedStdio` transport do
`serveStdio`. Pro každý požadavek, který uvádí nepodporovanou `-32022` verzi, vrací
a vše ostatní předává dál. Krok ve sdíleném přepisu
`unsupported-version` selže bez něj. Obslužná rutina HTTP už kontroluje každý
požadavek, takže žádný obal nepotřebuje. Podrobnosti obsahuje
[migrační karta pro TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->