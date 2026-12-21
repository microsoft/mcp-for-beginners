# Alustamine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Koosta oma esimene MCP-server](../../../translated_images/et/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

## Sinu õpitee

Läbi kõigepealt [põhimõisted](../01-CoreConcepts/README.md). Seejärel järgi neid
õppetunde järjest. A **server** pakub tööriistu või andmeid; **klient** ühendub
sellega. Suur keelemudel (LLM) on kahe esimese õppetunni puhul valikuline.
Stdio tähendab standardset sisendit ja väljundit: vooge, mille kaudu host vahetab
sõnumeid kohaliku serveriprotsessiga.

1. [Loo oma esimene server](01-first-server/README.md).
2. [Loo klient](02-client/README.md).
3. [Lisa kliendile LLM](03-llm-client/README.md).
4. [Kasuta serverit Visual Studio Code'is](04-vscode/README.md).
5. [Kasuta kohalikku stdio-transporti](05-stdio-server/README.md).
6. [Kasuta Streamable HTTP-d](06-http-streaming/README.md).
7. [Kontrolli ja silu serverit](13-mcp-inspector/README.md).

Järgmisena tutvu teemadega [MCP turvalisus](../02-Security/README.md), seejärel
[lihtne autentimine](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)ja
[Microsoft Entra turvalisus](../05-AdvancedTopics/mcp-security-entra/README.md).
Naaske siia, et [testida](08-testing/README.md) ja
[juurutada](09-deployment/README.md), seejärel jätkake teemaga
[praktiline rakendamine](../04-PracticalImplementation/README.md).

### Valikulised õpiteed

Tutvu [Microsoft Foundry Toolkitiga](07-aitk/README.md) või
[teiste MCP-hostidega](12-mcp-hosts/README.md) pärast kohaliku serveri käivitamist.
Pärast põhiteekonna läbimist proovi [serveri täpsemaid kasutusviise](10-advanced/README.md),
[olekuta päringuid ja selgesõnalisi käepidemeid](17-stateless-core/README.md),
[mitme edasi-tagasi vooruga kasutajasisendit](18-multi-round-trip/README.md) (sealhulgas
URL-režiimi: küsi brauseris ilma mandaate avaldamata),
[tellimusi ja muudatuste sündmusi](19-subscriptions/README.md),
[migreeri novembrikuu partner ja tõesta, milline protokoll käivitus](20-migrate-legacy-peer/README.md)või
[MCP Appsi](15-mcp-apps/README.md). Need jäävad algajatele mõeldud õpiteest kaugemale.

Eraldiseisvad Samplingu demod eemaldati. Vaata
[kuhu 3.14. õppetund liikus](14-sampling/README.md): küsi kasutajalt 3.18. õppetunnis või kutsu
mudel otse välja 5.6. õppetunnis.

**Valikuline – nõuab pilve:** [Mis on Foundry Toolbox?](16-foundry-toolbox/README.md)
loetleb Microsoft Foundry tööriistakastis olevad tööriistad. See vajab Azure'i (tasulisi ressursse)
ega kuulu tasuta algajate õpperaja juurde.

Model Context Protocol (MCP) on avatud protokoll, mis standardib seda, kuidas rakendused LLM-idele konteksti pakuvad. Mõtle MCP-st kui tehisintellekti rakenduste USB-C-pesast – see pakub standardset viisi AI-mudelite ühendamiseks erinevate andmeallikate ja tööriistadega.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- seadistada MCP arenduskeskkondi keeles C#, Java, Python, TypeScript ja JavaScript
- luua ja juurutada kohandatud funktsioonidega MCP-servereid (ressursid, viibad ja tööriistad)
- luua hostrakendusi, mis ühenduvad MCP-serveritega
- testida ja siluda MCP teostusi
- mõista levinud seadistamisprobleeme ja nende lahendusi
- ühendada MCP teostusi populaarsete LLM-teenustega

## MCP keskkonna seadistamine

Enne MCP-ga töötamist on oluline arenduskeskkond ette valmistada ja põhilisest töövoost aru saada. Selles jaotises juhendame sind esmase seadistuse etappides, et MCP-ga alustamine sujuks tõrgeteta.

### Eeltingimused

Enne MCP arendusega alustamist veendu, et sul on olemas:

- **Arenduskeskkond**: Valitud keele jaoks (C#, Java, Python, TypeScript või JavaScript)
- **IDE/redaktor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm või mõni muu tänapäevane koodiredaktor
- **Paketihaldurid**: NuGet, Maven/Gradle, pip või npm/yarn
- **API-võtmed**: Ainult näidete puhul, mis kutsuvad välist AI-teenust; esimene
  kohalik server ja klient ei vaja võtit. Hoia võtmed lähtekoodihoidlast eemal.


### Ametlikud SDK-d

Järgmistes peatükkides näed Pythoni, TypeScripti,
Java ja .NET-i abil loodud lahendusi. Siin on ametlikud SDK-d.

MCP SDK-de tugi `2026-07-28` lisandub keeliti järk-järgult ja iseseisvalt.
Enne näite käivitamist kontrolli selle paketiversiooni ja SDK väljalaskemärkmeid,
et näha toetatud protokolliversioone. Vaata
[ametlikku SDK-de loendit](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Hooldatakse koostöös Microsoftiga
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Hooldatakse koostöös Spring AI-ga
- [TypeScripti SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Ametlik TypeScripti teostus
- [Pythoni SDK](https://github.com/modelcontextprotocol/python-sdk) - Ametlik Pythoni teostus (`MCPServer`, mida nimetati `FastMCP` enne SDK 2.x-i)
- [Kotlini SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Ametlik Kotlini teostus
- [Swifti SDK](https://github.com/modelcontextprotocol/swift-sdk) - Hooldatakse koostöös Loopwork AI-ga
- [Rusti SDK](https://github.com/modelcontextprotocol/rust-sdk) - Ametlik Rusti teostus
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Ametlik Go teostus

## Kontrolli oma teadmisi

1. Mis vahe on MCP-kliendil ja MCP-serveril?
2. Milline transport käivitab kohaliku serveri alamprotsessina?
3. Mida peaksid õppima enne serveri teistele kasutajatele kättesaadavaks tegemist?

MCP-klient ühendub serveriga, mis pakub selliseid võimalusi nagu tööriistad.
stdio-transport kasutab kohalikku alamprotsessi. Enne serveri
teistele kättesaadavaks tegemist tutvu turvalisuse etapiga.

## Põhipunktid

- MCP arenduskeskkonna seadistamine on keelepõhiste SDK-de abil lihtne
- MCP-serverite loomine hõlmab selgete skeemidega tööriistade loomist ja registreerimist
- MCP-kliendid ühenduvad serverite ja mudelitega, et kasutada laiendatud võimalusi
- Testimine ja silumine on töökindlate MCP teostuste jaoks hädavajalikud
- Juurutusvõimalused ulatuvad kohalikust arendusest pilvepõhiste lahendusteni

## Harjutamine

Oleme koostanud näidete komplekti, mis täiendab harjutusi, mida näed selle jaotise kõigis peatükkides. Lisaks on igal peatükil oma harjutused ja ülesanded.

- [Java kalkulaator](./samples/java/calculator/README.md)
- [.NET-i kalkulaator](./samples/csharp/README.md)
- [JavaScripti kalkulaator](./samples/javascript/README.md)
- [TypeScripti kalkulaator](./samples/typescript/README.md)
- [Pythoni kalkulaator](./samples/python/README.md)

## Lisamaterjalid

- [Loo agente Azure'is Model Context Protocoli abil](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Mis järgmiseks

Alusta esimesest õppetunnist: [Esimese MCP-serveri loomine](01-first-server/README.md)

Pärast Inspectori kasutamist järgi jaotises
[oma õpiteel](#your-learning-path) turvalisuse ja testimise etappe, enne kui jätkad 4. mooduliga.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->