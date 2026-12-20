# Vartų politika TypeScript kalba

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ši [Python pavyzdžio](../python/README.md) versija naudoja modulinį
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` ir
`@modelcontextprotocol/server`). Joje pateikiami tik testai, nėra praktinio vadovo
scenarijų. Pirmiausia perskaitykite [pamokos apžvalgą](../../README.md) pirmiausia.

## Būtinosios sąlygos ir sąranka

Naudokite Node.js 26.14.0. Šiame kataloge:

```powershell
npm ci
```

`npm ci` įdiegia tikslias versijas, nurodytas `package-lock.json`. SDK paketų versijos
yra fiksuotos ties 2.4.0. Laboratoriniame darbe taip pat naudojama `jose` laboratorinio darbo žetonams pasirašyti ir patikrinti
ir `zod` įrankių įvesties schemoms.

## Patikrinimas

```powershell
npm test
npm run build
```

Tikėkitės 27 sėkmingai įvykdytų testų: suvestinėje rodoma `tests 27`, `pass 27`, o
`fail 0`. `npm run build`
griežtuoju režimu patikrina šaltinio kodą ir testus bei įrašo `dist/`.

Testai vykdomi neprisijungus. Klausoma tik vartų loopback prievado, kurį parenka
operacinė sistema. Vartai iškviečia MCP serverį ir teikėjo imitatorių
tame pačiame procese, todėl nėra atskiro serverio ar teikėjo prievado.

| Testų grupė | Kriterijus |
| --- | --- |
| „maršrutizavimo antraštės turi sutapti su užklausos turiniu“ | `Mcp-Method`, `Mcp-Name`, o protokolo versija – su užklausos turiniu; `tools/list` be `Mcp-Name` patikra sėkminga. |
| „Mcp-Param-Region atspindi anotuotą regiono argumentą“ | SDK klientas atkartoja `Region`; netinkamos anotacijos ir antraštės/užklausos turinio neatitikimai atmetami. |
| „autorizacija nustatoma pagal žetoną, niekada ne pagal antraštes“ | Leidėjo, auditorijos ir galiojimo pabaigos klaidos (401) atskiriamos nuo aprėpties klaidų (403); tapatybė nustatoma tik pagal žetoną. |
| „papildomo lygio autorizavimas“ | Iššūkis, sutikimas, aprėpčių sąjunga, vienas pakartotinis bandymas, atsisakymas, ribotas pakartotinių bandymų skaičius ir RFC 9207 `iss`. |
| „W3C sekimo kontekstas perduodamas per MCP šuolį“ | Tas pats sekimo ID, nauji tarpo ID, išsaugomas `tracestate`, o jautrūs papildomi duomenys pašalinami. |
| „atmestas atsakymas bandomas dar kartą, nesukeliant antro šalutinio poveikio“ | Naujas užklausos ID su tuo pačiu operacijos raktu sukuria vieną užsakymą. |

Šios pamokos [Elgsenos patikrinimo](../../README.md#verify-the-behavior) lentelė
susieja kiekvieną testo pavadinimą su jo kriterijumi.

## Failai

| Failas | Turinys |
| --- | --- |
| `src/gateway.ts` | Vartų politika, `startStack()`ir atmesto atsakymo gedimo atvejis. |
| `src/mcpParams.ts` | `x-mcp-header` nuskaitymas, `Mcp-Param-*` kodavimas ir antraštės/užklausos turinio tikrinimas. |
| `src/server.ts` | `McpServer` su `get_forecast` ir `book_slot`, idempotentiškas `BookingStore`ir `ProviderStub`. |
| `src/client.ts` | `HostClient`: antraščių atkartojimas, ribotas papildomas autorizavimas, sekimo kontekstas ir saugūs pakartotiniai bandymai. |
| `src/tokens.ts` | Laboratorinio darbo leidėjas: HS256 žetonai, aprėpčių hierarchija, sutikimas ir kodo apsikeitimas su `iss`. |
| `src/tracing.ts` | W3C `traceparent` apdorojimas, papildomų duomenų filtravimas ir atmintyje saugomas tarpų žurnalas. |
| `test/gateway.test.ts` | 27 `node:test` testai vykdomi naudojant `tsx`. |

## Skirtumai nuo Python pavyzdžio

- TypeScript SDK 2.4.0 įrašo įspėjimą apie netinkamą `x-mcp-header`
  anotaciją, bet vis tiek užregistruoja įrankį. Python atveju iškeliama `InvalidSignature`.
  Todėl `src/mcpParams.ts` pats nuskaito anotacijas, o vartai naudoja šio
  nuskaitymo rezultatus.
- SDK maršrutizavimo antraščių tikrinimus atlieka viduje, todėl `src/gateway.ts` tikrina
  `Mcp-Method`, `Mcp-Name`, taip pat ir pačią protokolo versiją.
- Tik Python testai apima `resources/read` URI patikrą, `Origin`
  GET užklausų atmetimą ir dvigubo užsakymo su nauju raktu demonstravimą. O
  TypeScript vartai taip pat atmeta `Origin` antraštes ir ne POST užklausas, tačiau
  joks TypeScript testas šių atvejų netikrina.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->