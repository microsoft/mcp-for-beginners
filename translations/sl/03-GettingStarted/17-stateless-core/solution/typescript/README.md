# Jedro brez stanja v TypeScriptu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite se sodobnega pogajanja o različicah, metapodatkov za vsak klic, eksplicitnih ročic in usmerjanja po krožnem razporejanju
usmerjanje. Pred zagonom načina HTTP preberite [lekcijo in opozorilo o identiteti, omejeni na lokalno okolje](../../README.md)
pred zagonom načina HTTP.

## Predpogoji in nastavitev

Za standardni testni izvajalnik iz standardne knjižnice uporabite Node.js 26.14.0 in Python 3.13.17.
V tem imeniku:

```powershell
npm ci
npm run build
```

Modularni odjemalski/strežniški/osnovni paketi so zaklenjeni na različico 2.4.0, adapter Node pa na
2.1.2, Zod na 4.6.7, TypeScript pa na 6.0.3. Najnižja podprta različica modularnega SDK-ja
je 2.0.0; primer uporablja novejši cilj repozitorija.

Nastavitev `cross-spawn` zaklene potrditveni zapis izvorne izdaje 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, po dogovoru repozitorija
za popravljeno odvisnost za zagon procesov v sistemu Windows. npm preveri celovitost arhiva v
datoteki lock; obvoda TLS ni treba uporabiti.

## Zaženite

```powershell
npm run client
```

Odjemalec preizkusi pravi strežnik STDIO s samodejnim pogajanjem, ki podpira samo sodobne različice.
Pričakujte odkrivanje, imeni obeh orodij in rezultat, ki vsebuje `guide`.

Za HTTP pustite ta strežnik zagnan:

```powershell
npm start -- --http
```

V drugem terminalu:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Pričakujte `guide` v rezultatu. Testi preverijo, da se vrnjena replika razlikuje
od replike, uporabljene pri ustvarjanju. Strežnik ustavite s Ctrl+C.

## Preverite

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Pričakujte pet uspešnih testov iz `test_protocol.py`, nato en uspešen test iz
skupnega `test_transcript.py`, in dva navedena orodja. Testi zaženejo in ustavijo
lastne strežnike. Izvor API-ja in omejitve dokazov so opisani v [lekciji](../../README.md#inspector-and-source-provenance).

## Zakaj strežnik ovije prenos STDIO

Specifikacija pravi, da mora strežnik **MORA** odgovoriti na zahtevo, katere različice protokola
ne podpira, z `UnsupportedProtocolVersionError` (`-32022`)in da
vsako zahtevo sprejme ali zavrne neodvisno
([Pogajanje o različici protokola](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
V SDK-ju 2.4.0 metoda `serveStdio` preveri različico samo ob vzpostavitvi povezave.
Po prvi sodobni zahtevi poznejše zahteve posreduje naprej brez preverjanja.

`server.ts` zato posreduje majhen `VersionCheckedStdio` prenos v
`serveStdio`Vrne `-32022` za vsako zahtevo, ki navaja nepodprto
različico, vse drugo pa posreduje naprej. V skupnem prepisu
`unsupported-version` korak brez tega odpove. Upravljalnik HTTP že preveri vsako
zahtevo, zato ne potrebuje ovijalnika. Podrobnosti vsebuje
[kartica za migracijo v TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->