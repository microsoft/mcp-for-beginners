# MCP v praksi: študije primerov iz resničnega sveta

[![MCP v praksi: študije primerov iz resničnega sveta](../../../translated_images/sl/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Protokol konteksta modela (MCP) spreminja način, kako aplikacije umetne inteligence komunicirajo s podatki, orodji in storitvami. V tem razdelku so predstavljene študije primerov iz resničnega sveta, ki prikazujejo praktično uporabo MCP v različnih poslovnih okoljih.

## Pregled

V tem razdelku so predstavljeni konkretni primeri uporabe MCP, ki kažejo, kako organizacije ta protokol uporabljajo za reševanje zapletenih poslovnih izzivov. S preučevanjem teh študij primerov boste spoznali vsestranskost, razširljivost in praktične prednosti MCP v resničnih okoliščinah.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Zunanji strežniki morda podpirajo drugo različico; pred vzpostavitvijo povezave preverite njihovo združljivost
s ciljno različico. Primer lokalne dokumentacije podpira ciljno različico.

## Vaša pot skozi primere

Po [modulu 8](../08-BestPractices/README.md), začnite z
[primerom dokumentacije](./docs-mcp/README.md): za vajo brez povezave potrebujete Python,
ne pa tudi računa v oblaku. Nato izberite primer, ki vas zanima. Drugi primeri
so predvsem raziskave zasnove; njihovi neobvezni poteki v živo zahtevajo
zunanje storitve in lahko povzročijo stroške.

| Primer | Kaj boste vadili | Raven in čas |
|---|---|---|
| [Pridobivanje dokumentacije](./docs-mcp/README.md) | Zaženite lokalnega odjemalca in primerjajte rezultate brez povezave z dokumentacijo v živo. | Srednja, 45–90 minut |
| [Potovalni agenti](./travelagentsample.md) | Sledite zahtevi skozi aplikacijo in orodja MCP. | Srednja, 20–40 minut |
| [Azure DevOps in YouTube](./UpdateADOItemsFromYT.md) | Načrtujte odobreno posodobitev s preverjeno različico. | Srednja, 20–40 minut |
| [Upravljanje API-jev](./apimsample.md) | REST-operacijo izpostavite kot orodje in razmislite o nadzoru dostopa. | Srednja, 20–40 minut |
| [Objavljanje v družbenih omrežjih](./publora-social-publishing.md) | Zasnujte zaščitne ukrepe za orodje, ki spreminja zunanje podatke. | Srednja, 20–40 minut |
| [Imenik GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Preden integraciji zaupate, jo ocenite. | Srednja, 20–40 minut |

Ocene ne vključujejo namestitve, prenosov, nastavitve računa in zagotavljanja
oblačnih virov. Kazalo je namenjeno navigaciji in ni dodatna časovno omejena lekcija.
Pred začetkom opravite osnovne vaje za strežnik in odjemalca v
[modulu 3](../03-GettingStarted/README.md) ter preglejte
[varnost](../02-Security/README.md). Gostitelj MCP *gostitelj* je aplikacija, ki
za komunikacijo s strežnikom uporablja odjemalca MCP; *orodje* je operacija, ki jo
strežnik izpostavi. Za osvežitev si oglejte [osnovne koncepte](../01-CoreConcepts/README.md) .

## Ključni učni cilji

S preučevanjem teh študij primerov boste:

- razumeli, kako je mogoče MCP uporabiti za reševanje konkretnih poslovnih težav
- spoznali različne vzorce integracije in arhitekturne pristope
- prepoznali najboljše prakse za uvedbo MCP v poslovnih okoljih
- pridobili vpogled v izzive in rešitve, s katerimi so se srečali pri uvedbah v resničnem svetu
- prepoznali priložnosti za uporabo podobnih vzorcev v svojih projektih

## Izbrane študije primerov

### 1. [Potovalni agenti Azure AI – referenčna implementacija](./travelagentsample.md)

Sledite potovalni zahtevi skozi aplikacijski orkestrator in neodvisno
gostovana orodja MCP. Orkestrator usklajuje agente; MCP zagotavlja mejo
med odjemalcem in strežnikom za uporabo orodij.

### 2. [Posodabljanje elementov Azure DevOps s podatki iz YouTuba](./UpdateADOItemsFromYT.md)

Načrtujte odobreno posodobitev delovnega elementa Azure DevOps z uporabo števila
ogledov v YouTubu. Pred kakršnim koli zapisom preverite vir, število, časovni žig in različico elementa.

### 3. [Pridobivanje dokumentacije v realnem času z MCP](./docs-mcp/README.md)

Zaženite odjemalca Python v lokalnem, skrbno izbranem strežniku dokumentacije. Po želji
primerjajte rezultat z iskanjem v živo v storitvi Microsoft Learn z izrecno
združljivostjo s starejšo različico.

### 4. [Interaktivni generator učnega načrta z MCP](./docs-mcp/README.md)

V istem primeru z dokumentacijo vnesite temo in trajanje, da iz rezultatov iskanja
ustvarite tedenske sklope. Izhod ni odgovor, ki bi ga ustvaril LLM, niti
preverjen učni načrt za pridobitev certifikata.

### 5. [Dokumentacija v urejevalniku z uporabo strežnika MCP v VS Code](./docs-mcp/README.md)

Isti primer z dokumentacijo vključuje tudi neobvezen vodič za VS Code. Konfigurirajte
oddaljeni strežnik, zahtevajte iskanje samo za branje in preverite vire.

### 6. [Ustvarjanje strežnika APIM MCP](./apimsample.md)

Izberite operacijo API-ja, ki jo želite izpostaviti kot orodje, in razmislite o nadzoru dostopa.
Neobvezni vodič uporablja Azure API Management (APIM), ki lahko povzroči stroške.

### 7. [Register GitHub MCP — pospeševanje agentske integracije](https://github.com/mcp)

Imenik GitHub MCP vam pomaga poiskati integracije strežnikov.

#### Pregled
Strežniki povezujejo aplikacije z zunanjimi orodji in podatki. Imenik vam lahko pomaga
poiskati ustrezne možnosti, vendar ne potrjuje njihove varnosti ali združljivosti.

#### Opredelitev problema
Strežniki se razlikujejo po izdajatelju, dovoljenjih, kakovosti in podprti različici protokola.
Neznano integracijo je treba pregledati, preden vzpostavite povezavo.

#### Arhitektura rešitve
Preglejte vnos v imeniku ter izvor in navodila za namestitev izdajatelja. Pred vzpostavitvijo povezave preverite
zahtevana dovoljenja in združljivost z vašim odjemalcem.

#### Možne prednosti
Vnos v imeniku lahko olajša iskanje podrobnosti o konfiguraciji. Takšni vnosi so
izhodišče za ocenjevanje, ne pa priporočila.

#### Strateška vrednost
Zabeležite različico in dovoljenja, ki ste jih preverili, da bo lahko druga oseba
ponovila ocenjevanje.

#### Preizkusite: ocenite vnos v imeniku

Odprite [imenik GitHub MCP](https://github.com/mcp), izberite en vnos,
ter zabeležite njegovega izdajatelja, izvorni repozitorij, zahtevana dovoljenja in
dokumentirano različico protokola. Za to vajo ga ne namestite. Če katerega od
teh podatkov ni, ga označite kot neznanega in pred vzpostavitvijo povezave preglejte
dokumentacijo izdajatelja. Vnos v imeniku je pripomoček za odkrivanje, ne
dokaz, da je strežnik varen ali podpira določeno različico protokola.

### 8. [Objavljanje v družbenih omrežjih z agentom](./publora-social-publishing.md)

Ta študija primera obravnava **oddaljeni strežnik MCP z možnostjo zapisovanja** — takšen, katerega orodja
lahko izvajajo zunanja dejanja — na primeru objavljanja v družbenih omrežjih. Obravnava
osnutek, človeško odobritev in načrtovanje objave, ne da bi bilo treba kaj dejansko objaviti.

Upoštevajte avtorizacijo, človeško odobritev, varno ponavljanje poskusov in izolirano testiranje.
Opombe o orodjih so namigi, ne pa mehanizem za uveljavljanje dovoljenj.

## Zaključek

Ti primeri prikazujejo različne uporabe MCP: branje dokumentacije, povezovanje
obstoječih API-jev in usklajevanje dela, ki lahko spremeni zunanje podatke. Uporabite te
vzorce kot izhodišče, ne pa kot potrdilo pripravljenosti za produkcijsko okolje.
V okolju, v katerem nameravate zagnati posamezno integracijo, preverite izbrano različico protokola, SDK, vedenje ponudnika in avtorizacijo.
v okolju, v katerem nameravate zagnati posamezno integracijo.

## Dodatni viri

- [Repozitorij Azure AI Travel Agents na GitHubu](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Orodje Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Orodje Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Strežnik Microsoft Docs MCP](https://github.com/MicrosoftDocs/mcp)
- [Register GitHub MCP — pospeševanje agentske integracije](https://github.com/mcp)
- [Primeri skupnosti MCP](https://github.com/microsoft/mcp)

## Preverite svoje razumevanje

Izberite en primer in pojasnite, katera aplikacija usklajuje delo, katera
operacija je orodje MCP in katero dovoljenje orodje potrebuje. V primeru
dokumentacije na primer odjemalec Python pokliče orodje za iskanje, ki omogoča samo branje;
strežnik ne usklajuje priprave učnega načrta.

## Kaj sledi

- Prejšnje: [Modul 8: najboljše prakse](../08-BestPractices/README.md)
- Začetek: [Pridobivanje dokumentacije](./docs-mcp/README.md)
- Po primerih: [Modul 5: napredne teme](../05-AdvancedTopics/README.md)
- Neobvezna poznejša vaja: [Modul 10: poteki dela z umetno inteligenco](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->