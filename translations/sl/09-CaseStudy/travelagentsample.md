# Študija primera: Potovalni agenti Azure AI

## Pregled

[Potovalni agenti Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
je referenčna aplikacija z več agenti. Njen orkestrator interpretira potovalno
zahtevo in prek odjemalcev MCP kliče specializirana orodja. MCP standardizira te
interakcije z orodji; sam ne orkestrira agentov in ne shranjuje pogovorov.

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Čas:** 20–40 minut, brez nastavitve, prenosov,
in zagotavljanja virov v oblaku. Dokončajte [primer iz dokumentacije](./docs-mcp/README.md)
najprej. Ta preiskava zahteva brskalnik in povezano izvorno kodo; zagon
aplikacije ni obvezen.

En *orkestrator* je aplikacijska koda, ki usklajuje korake. Odjemalec MCP
to aplikacijo poveže s strežnikom, ki izpostavlja operacije, imenovane orodja.

Ta opis sledi izvirnemu
[README-ju pri reviziji c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
pregledanemu dne 3. decembra 2026. Združljivost zunanje aplikacije z
MCP 2026-07-28 tukaj ni bila preverjena. Arhitekturni opis ni dokaz
podpore protokolu ali pripravljenosti za produkcijsko uporabo.

## Učni cilji

- Razlikujte orkestracijo aplikacije od dostopa do orodij MCP.
- Spremljajte uporabniško zahtevo skozi specializirane storitve in nazaj do uporabniškega vmesnika.
- Primerjajte ogrodja za orkestracijo, pri tem pa ohranite dosledno mejo orodij.
- Ugotovite, kam sodijo uvajanje, identiteta, sklepanje modela in opazljivost.

## Arhitektura

![Uporabniški vmesnik potovalne aplikacije, orkestratorji in neodvisno gostujoči strežniki orodij MCP](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Izvorna aplikacija dokumentira tri samostojne možnosti za orkestracijo:
**LangChain.js**, **LlamaIndex.TS**, in **Microsoft Agent Framework**. Vsak
orkestrator usklajuje agente in odjemalce MCP. Strežniki MCP so implementirani
neodvisno v Pythonu, Node.js, Javi in .NET.

Dokumentirane odgovornosti agenta so:

| Komponenta | Odgovornost |
|---|---|
| Razumevanje poizvedbe stranke | Iz uporabnikove zahteve razberite želje glede potovanja. |
| Priporočilo destinacije | Na podlagi teh želja predlagajte destinacije. |
| Načrtovanje potovanja | Sestavite načrt poti in potovalni načrt. |
| Echo Ping | Zagotovite majhen primer strežnika MCP za preverjanje povezljivosti. |

Vsebniki podpirajo uvajanje v Azure Container Apps. README izvornega projekta
opisuje tudi instrumentacijo OpenTelemetry in nadzorno ploščo Aspire.
Orkestrator, ponudnik modela in strežniki MCP so ločeni vidiki: sprememba
končne točke modela ne zahteva spremembe vhodne sheme orodja.

Ne predpostavljajte, da vsaka uvedba vključuje Azure AI Search ali da strežnik MCP
upravlja pogovor ali da so mehanizmi za nadzor identitete omogočeni zgolj
zato, ker se aplikacija izvaja v Azureju. Preglejte izbrano različico upstreama
in konfiguracijo uvedbe glede teh lastnosti.

## Sledite potovalni zahtevi

Razmislite o zahtevi: »Načrtujte tridnevni obisk Pariza z muzeji in javnim
prevozom.«

1. Uporabniški vmesnik pošlje zahtevo izbranemu aplikacijskemu orkestratorju.
2. Komponenta za razumevanje poizvedbe izlušči cilj, trajanje in
   preference. Gostitelj ohrani morebitno potrebno stanje pogovora.
3. Orkestrator uporabi odjemalce MCP za klic ustreznih orodij za cilje in
   načrt poti. Vsak strežnik neodvisno preveri argumente svojih orodij.
4. Orkestrator združi rezultate orodij z izhodom modela in vrne načrt
   uporabniškemu vmesniku.
5. Opazljivost beleži posamezne klice, da je mogoče napake
   razločiti od nepopolnega ali nepodprtega priporočila.

To je konceptualni prikaz dokumentiranih komponent, ne pa zabeležena
izvedba. Priporočila za potovanja niso potrjene rezervacije. Vsaka razširitev
ki rezervira ali plača, potrebuje izrecno odobritev in avtorizacijo na strani strežnika;
oznake orodij so namigi, ne pa uveljavljanje dovoljenj.

## Praktična preiskava

Uporabite navodila iz izvornega projekta za
[nastavitev in arhitekturo](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
za izbrano revizijo namesto kopiranja starega namestitvenega skripta.

1. V povezanem README-ju poiščite arhitekturni diagram in izberite enega
   orkestratorja. Na diagramu prepoznajte uporabniški vmesnik, orkestrator in strežnike orodij.
2. Zabeležite pot pariške zahteve od uporabnika do storitve za načrtovanje poti
   in nazaj. Primerjajte jo z [zgornjo konceptualno sledjo](#follow-a-travel-request).
3. Po želji preglejte izbrano implementacijo, da sledite shemi orodja in
   implementaciji. Zabeležite njegove vhode, izhode, vire podatkov in napake.
4. Če ga izvajate v svojem okolju, preverite dejansko različico protokola.
   Za MCP 2026-07-28 pošljite zahtevo z `2026-07-28` različico v
   `_meta` (na primer `server/discover`, nato preverite `supportedVersions`),
   nato navedite in pokličite orodje samo za branje. Delujoče `initialize` rokovanje dokazuje
   le združljivost s starejšimi različicami, ne pa podpore za trenutni protokol.
5. Primerjajte isto mejo orodja v drugi različici orkestracije. Ločite
   stanje, specifično za ogrodje, od sporočil protokola in poslovne logike.

Lokalni predogled izvornega projekta uporablja Docker Model Runner in velik model; je
zunaj zbirke offline testov Python tega modula. Uvajanje v Azure lahko ustvari
plačljive vire. Pred zagonom preglejte predpogoje, ocene stroškov, nastavitve identitete
in navodila za čiščenje.

Če se je izvorna pot spremenila, uporabite zgoraj pripeti README, namesto da predpostavljate
da je najnovejša veja enaka. Če se lokalni model ali vsebnik ne zažene,
preverite predpogoje in dnevnike v izvornem projektu; vaja z diagramom ne
zahteva uvajanja.

## Preverite svoje razumevanje

Katera komponenta usklajuje agente? To počne orkestrator; MCP prenaša
zahteve za orodja med odjemalcem in strežnikom. Priporočilo ni potrjena rezervacija.
Za orodje za rezervacije zahtevajte izrecno odobritev in nadzor dostopa izvajajte na
strežniku, ne le v pozivu.

## Prenosljivi vzorci

Orkestracijo ohranite v aplikaciji, izpostavite ozke vmesnike orodij in
preverjajte podatke na strežniški meji. Za zaščitena orodja HTTP uporabite identiteto in avtorizacijo za posamezno zahtevo
namesto da se zanašate na prejšnjo povezavo ali identifikator
seje. Dajte prednost
[trenutnemu toku avtorizacije MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
za zaščitene oddaljene strežnike; poverilnice stdio pridobite iz okolja.

To so priporočila za načrtovanje vaše izvedbe, ne trditve, da
jih že izvaja vsaka različica v upstreamu.

## Reference

- [Izvorna koda Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Različice MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokalni sodobni odjemalec dokumentacije MCP](./docs-mcp/solution/python/README.md)

## Kaj sledi

- Prejšnje: [Pridobivanje dokumentacije](./docs-mcp/README.md)
- Naslednja neobvezna študija primera: [Posodabljanje elementov Azure DevOps iz YouTuba](./UpdateADOItemsFromYT.md)
- Nazaj na: [Pregled študij primerov](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->