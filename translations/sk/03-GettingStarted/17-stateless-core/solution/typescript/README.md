# Bezstavové jadro v TypeScripte

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa moderné vyjednávanie, metadáta pre jednotlivé volania, explicitné handly a round-robin
smerovanie. Prečítajte si [lekciu a upozornenie týkajúce sa identity iba v lokálnom prostredí](../../README.md)
pred spustením režimu HTTP.

## Požiadavky a nastavenie

Použite Node.js 26.14.0 a Python 3.13.17 pre testovací spúšťač zo štandardnej knižnice.
V tomto adresári:

```powershell
npm ci
npm run build
```

Modulárne balíky klienta/servera/a jadra sú pripnuté k 2.4.0, adaptér Node k
2.1.2, Zod k 4.6.7 a TypeScript k 6.0.3. Minimálna podporovaná verzia modulárneho SDK
je 2.0.0; ukážka používa novší cieľ repozitára.

Konfigurácia `cross-spawn` vynúti pripnutie upstreamového commitu vydania 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, podľa konvencie repozitára
pre závislosť na spúšťanie procesov v systéme Windows s opravou. npm overuje
integritu archívu v súbore lockfile; obchádzanie TLS nie je potrebné.

## Spustenie

```powershell
npm run client
```

Klient skúša skutočný server STDIO s automatickým vyjednávaním podporujúcim iba moderný protokol.
Očakávajte zistenie, dva názvy nástrojov a výsledok obsahujúci `guide`.

V prípade HTTP nechajte tento server spustený:

```powershell
npm start -- --http
```

V inom termináli:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Očakávajte `guide` vo výsledku. Testy overujú, že vrátená replika sa líši
od repliky pri vytvorení. Zastavte server pomocou Ctrl+C.

## Overenie

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Očakávajte päť úspešných testov z `test_protocol.py`, potom jeden úspešný test z
zdieľaného `test_transcript.py`a dva uvedené nástroje. Testy spustia a zastavia
vlastné servery. Pôvod API a obmedzenia dôkazov sú uvedené v [lekcii](../../README.md#inspector-and-source-provenance).

## Prečo server obaľuje transport STDIO

Špecifikácia uvádza, že server **MUSÍ** odpovedať na požiadavku, ktorej verziu protokolu
neimplementuje, pomocou `UnsupportedProtocolVersionError` (`-32022`)a že
každú požiadavku prijíma alebo odmieta nezávisle
([Vyjednávanie verzie protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 `serveStdio` kontroluje verziu iba pri nadväzovaní spojenia.
Po prvej modernej požiadavke odovzdáva ďalšie požiadavky bez kontroly.

`server.ts` preto implementuje malý `VersionCheckedStdio` transportný obal pre
`serveStdio`. Vráti `-32022` pri každej požiadavke, ktorá uvádza nepodporovanú
verziu a všetko ostatné preposiela ďalej. V zdieľanom prepise
`unsupported-version` krok bez neho zlyhá. Obslužná rutina HTTP kontroluje každú
požiadavku už teraz, takže nepotrebuje obal. Karta
[migrácie TypeScriptu](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
obsahuje podrobnosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->