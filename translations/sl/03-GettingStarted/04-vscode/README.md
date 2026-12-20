# Uporaba strežnika v načinu GitHub Copilot Agent

Ta lekcija temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna. **Ocenjeni čas:** 45–90 minut brez časa za pripravo okolja.
**Predpogoj:** [Ustvarite odjemalca](../02-client/README.md), lokalni MCP
strežnik, Visual Studio Code in razširitev GitHub Copilot.
Vaja uporablja Node.js 26.14.0 LTS in popoln klon repozitorija.

**Pot:** [Prejšnja: Odjemalec z LLM](../03-llm-client/README.md) |
[Naslednja: transport stdio](../05-stdio-server/README.md).

Visual Studio Code z GitHub Copilot je gostitelj MCP. Gostitelj ustvari
odjemalca MCP za vsak strežnik, s čimer so orodja tega strežnika na voljo v
urejevalniku. Strežnik GitHub MCP vam lahko na primer omogoči delo z GitHubom prek
pozivov, namesto da bi vsak ukaz vnašali v terminal.

## Pregled

V tej lekciji je opisano, kako povežete strežnik MCP s sejo Copilota v
Visual Studio Code.

## Cilji učenja

Ob koncu te lekcije boste znali:

- uporabljati strežnik MCP prek Visual Studio Code.
- Zagnati zmogljivosti, kot so orodja, prek GitHub Copilota.
- Konfigurirati Visual Studio Code, da poišče in upravlja vaš strežnik MCP.

## Uporaba

Uporabite vmesnik VS Code, da dodate strežnik v sejo Copilota. Pred zagonom
strežnika preglejte njegove ukaze in dovoljenja.

### Primeri prejšnjega vmesnika

Ti posnetki zaslona prikazujejo prejšnji vmesnik. Pri sejah Copilota upoštevajte
spodnja aktualna navodila.

![Prejšnji meni načina klepeta z izbranim načinom Agent.](../../../../translated_images/sl/chat-mode-agent.729a22473f822216.webp)
![Prejšnji izbirnik orodij s seznamom orodij strežnikov fetch in memory.](../../../../translated_images/sl/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Prejšnji seznam strežnikov, ki prikazuje ustavljena strežnika fetch in memory.](../../../../translated_images/sl/mcp-list-servers.fce89eefe3f30032.webp)

V naslednjih razdelkih bomo podrobneje obravnavali uporabo vizualnega vmesnika.

## Pristop

Na splošno moramo pristopiti takole:

- Konfigurirajte datoteko za iskanje strežnika MCP.
- Zaženite/povezavo s tem strežnikom, da prikaže svoje zmogljivosti.
- Uporabite te zmogljivosti prek vmesnika GitHub Copilot Chat.

Zdaj, ko razumemo potek, poskusimo v vaji uporabiti strežnik MCP prek Visual Studio Code.

## Vaja: Uporaba strežnika

V tej vaji bomo konfigurirali Visual Studio Code, da poišče vaš strežnik MCP, tako da ga boste lahko uporabljali prek vmesnika GitHub Copilot Chat.

### -1- Zgradite strežnik

Ta primer predpostavlja, da ste ta repozitorij odprli v VS Code, in začne z
[prvim strežnikom TypeScript](../01-first-server/solution/typescript/README.md).
Najprej zgradite ta strežnik v njegovi projektni mapi:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Dodajte strežnik v Copilot

1. V seji klepeta v VS Code izberite **Copilot** kot cilj seje.
1. Odprite paleto ukazov, zaženite **MCP: Add Server**, in izberite **Command
   (stdio)**.
1. Vnesite `node` in nato absolutno pot do zgrajene
   `01-first-server/solution/typescript/build/index.js` datoteke v vaši lokalni kopiji repozitorija.
   Če pot vsebuje presledke, jo postavite med narekovaje.
1. Poimenujte strežnik `hello-mcp`in izberite **Global** > **Copilot Global**.
   Preden sprejmete poziv o zaupanju strežniku, ga preglejte.

Vodena nastavitev uporablja izvorno konfiguracijo Copilota. Starejši
`.vscode/mcp.json` `servers` format upravlja urejevalnik in je del
opuščenega lokalnega ogrodja; primerne obstoječe vnose je mogoče posredovati, vendar
naj se ne uporabljajo kot privzeta možnost za novo nastavitev Copilota. Glejte
[referenco konfiguracije](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za skupno rabo v delovnem prostoru in združljivost.

### -3- Zaženite orodje

1. Prosite Copilot, naj uporabi orodje `hello-mcp` addition za seštevanje 22 in 1.
1. Preglejte in odobrite klic orodja, če ste pozvani. Preverite podrobnosti klica
   in se prepričajte, da je uporabil orodje `add` ter vrnil 23.

Če se strežnik ne zažene, preverite absolutno pot in se prepričajte, da je `node` na voljo v
vaši spremenljivki PATH, nato pa preglejte izhod strežnika prek ukaza **MCP: List Servers**. Za
več pomoči glejte [odpravljanje težav z MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Naloga

Dodajte strežnik v Copilot, pokličite njegovo `add` orodje in preglejte rezultat.
Nato strežnik onemogočite, ko ga ne potrebujete več.

## Rešitev

[Rešitev](./solution/README.md)

## Ključne ugotovitve

Ključne ugotovitve tega poglavja so:

- Visual Studio Code z GitHub Copilot je gostitelj, ki ustvari odjemalca za
  vsak strežnik MCP, s katerim se poveže.
- Z vmesnikom GitHub Copilot Chat komunicirate s strežniki.
- Izvorna konfiguracija Copilota se razlikuje od starejšega formata, ki ga upravlja urejevalnik.
  V datoteke s konfiguracijo za skupno rabo ne vnašajte ključev API.

## Preverite svoje razumevanje

Zakaj preveriti klic orodja poleg odgovora v klepetu? Podrobnosti klica orodja
prikazujejo, katero orodje MCP je bilo priklicano in kaj je vrnilo.

## Primeri

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Dodatni viri

- [Dokumentacija za Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Kaj sledi

- Naslednja: [Ustvarjanje strežnika stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->