# Začetek

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Ustvarite svoj prvi strežnik MCP](../../../translated_images/sl/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

## Vaša učna pot

Najprej dokončajte [Osnovne koncepte](../01-CoreConcepts/README.md). Nato sledite tem
lekcijam po vrsti. A **strežnik** izpostavlja orodja ali podatke; a **odjemalec** se poveže
z njim. Velik jezikovni model (LLM) je pri prvih dveh lekcijah neobvezen.
Stdio pomeni standardni vhod in izhod: tokova, ki ju gostitelj uporablja za izmenjavo
sporočil z lokalnim procesom strežnika.

1. [Ustvarite svoj prvi strežnik](01-first-server/README.md).
2. [Ustvarite odjemalca](02-client/README.md).
3. [Dodajte LLM svojemu odjemalcu](03-llm-client/README.md).
4. [Uporabite strežnik v Visual Studio Code](04-vscode/README.md).
5. [Uporabite lokalni prenos stdio](05-stdio-server/README.md).
6. [Uporabite Streamable HTTP](06-http-streaming/README.md).
7. [Preglejte strežnik in odpravljajte napake](13-mcp-inspector/README.md).

Nato preučite [varnost MCP](../02-Security/README.md), nato še
[preprosto preverjanje pristnosti](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), in
[varnost Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Vrnite se sem za [preizkušanje](08-testing/README.md) in
[uvajanje](09-deployment/README.md), nato nadaljujte s
[praktično izvedbo](../04-PracticalImplementation/README.md).

### Izbirne poti

Raziščite [Microsoft Foundry Toolkit](07-aitk/README.md) ali
[druge gostitelje MCP](12-mcp-hosts/README.md) potem ko lahko zaženete lokalni strežnik.
Po osnovni učni poti preizkusite [napredno uporabo strežnika](10-advanced/README.md),
[brezstanjske zahteve in izrecne ročice](17-stateless-core/README.md),
[uporabniški vnos z več krožnimi izmenjavami](18-multi-round-trip/README.md) (vključno z
načinom URL: vprašajte v brskalniku, ne da bi razkrili poverilnice),
[naročninami in dogodki ob spremembah](19-subscriptions/README.md),
[selitvijo novembrskega vrstnika in dokazovanjem, kateri protokol je bil uporabljen](20-migrate-legacy-peer/README.md)ali
[MCP Apps](15-mcp-apps/README.md). To presega začetno učno pot.

Samostojni predstavitveni primeri Sampling so bili odstranjeni. Oglejte si
[kam se je preselila lekcija 3.14](14-sampling/README.md): vprašajte uporabnika v lekciji 3.18 ali pokličite
model neposredno v lekciji 5.6.

**Neobvezno – potrebujete oblak:** [Kaj je Foundry Toolbox?](16-foundry-toolbox/README.md)
prikaže orodja v orodni zbirki Microsoft Foundry. Potrebuje Azure (plačljive vire)
in ni del brezplačne začetne učne poti.

Protokol Model Context (MCP) je odprt protokol, ki standardizira, kako aplikacije zagotavljajo kontekst za LLM-je. Na MCP lahko gledate kot na priključek USB-C za aplikacije umetne inteligence – zagotavlja standardiziran način povezovanja modelov umetne inteligence z različnimi viri podatkov in orodji.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pripraviti razvojna okolja za MCP v jezikih C#, Java, Python, TypeScript in JavaScript
- Ustvariti in uvesti osnovne strežnike MCP s funkcijami po meri (viri, pozivi in orodja)
- Ustvariti gostiteljske aplikacije, ki se povezujejo s strežniki MCP
- Preizkušati izvedbe MCP in odpravljati njihove napake
- Razumeti pogoste težave pri nastavitvi in njihove rešitve
- Povezati izvedbe MCP s priljubljenimi storitvami LLM

## Nastavitev okolja MCP

Preden začnete delati z MCP, je pomembno, da pripravite svoje razvojno okolje in razumete osnovni potek dela. Ta razdelek vas bo vodil skozi začetne korake nastavitve in poskrbel za nemoten začetek dela z MCP.

### Predpogoji

Preden se lotite razvoja MCP, poskrbite, da imate:

- **Razvojno okolje**: za izbrani jezik (C#, Java, Python, TypeScript ali JavaScript)
- **IDE//urejevalnik**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ali kateri koli sodoben urejevalnik kode
- **Upravitelji paketov**: NuGet, Maven/Gradle, pip ali npm/yarn
- **Ključe API**: Samo za primere, ki kličejo zunanjo storitev umetne inteligence; prvi
  lokalni strežnik in odjemalec ključa ne potrebujeta. Ključe hranite zunaj sistema za nadzor različic.


### Uradni SDK-ji

V naslednjih poglavjih boste videli rešitve, izdelane s Pythonom, TypeScriptom,
Javo in .NET. Tukaj so uradni SDK-ji.

Podpora SDK za MCP `2026-07-28` se uvaja ločeno za vsak jezik.
Pred zagonom primera preverite različico njegovega paketa in opombe ob izdaji SDK-ja
za podprte revizije protokola. Oglejte si
[uradni seznam SDK-jev](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – vzdrževan v sodelovanju z Microsoftom
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – vzdrževan v sodelovanju s Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – uradna izvedba za TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – uradna izvedba za Python (`MCPServer`, imenovan `FastMCP` pred SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – uradna izvedba za Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – vzdrževan v sodelovanju z Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – uradna izvedba za Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) – uradna izvedba za Go

## Preverite svoje razumevanje

1. Kakšna je razlika med odjemalcem MCP in strežnikom MCP?
2. Kateri prenos zažene lokalni strežnik kot podproces?
3. Kaj morate preučiti, preden strežnik omogočite drugim uporabnikom?

Odjemalec MCP se poveže s strežnikom, ki izpostavlja zmogljivosti, kot so orodja.
Prenos stdio uporablja lokalni podproces. Preden
strežnik omogočite drugim, preučite varnostni del.

## Ključne ugotovitve

- Nastavitev razvojnega okolja MCP je preprosta z SDK-ji za posamezne jezike
- Izdelava strežnikov MCP vključuje ustvarjanje in registracijo orodij z jasnimi shemami
- Odjemalci MCP se povezujejo s strežniki in modeli, da izkoristijo razširjene zmogljivosti
- Preizkušanje in odpravljanje napak sta bistvena za zanesljive izvedbe MCP
- Možnosti uvajanja segajo od lokalnega razvoja do rešitev v oblaku

## Vaja

Pripravili smo nabor primerov, ki dopolnjuje vaje v vseh poglavjih tega razdelka. Poleg tega ima vsako poglavje tudi svoje vaje in naloge

- [Kalkulator v Javi](./samples/java/calculator/README.md)
- [Kalkulator v .NET](./samples/csharp/README.md)
- [Kalkulator v JavaScriptu](./samples/javascript/README.md)
- [Kalkulator v TypeScriptu](./samples/typescript/README.md)
- [Kalkulator v Pythonu](./samples/python/README.md)

## Dodatni viri

- [Ustvarjanje agentov s protokolom Model Context v Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Kaj sledi

Začnite s prvo lekcijo: [Ustvarjanje prvega strežnika MCP](01-first-server/README.md)

Po orodju Inspector sledite korakom za varnost in preizkušanje na
[svoji učni poti](#your-learning-path) preden nadaljujete z modulom 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->