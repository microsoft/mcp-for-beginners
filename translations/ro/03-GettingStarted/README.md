# Cum să începeți

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Construiți primul server MCP](../../../translated_images/ro/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

## Parcursul de învățare

Mai întâi parcurgeți [Conceptele de bază](../01-CoreConcepts/README.md). Apoi urmați aceste
lecții în ordine. Un **server** expune instrumente sau date; un **client** se conectează
la acesta. Un model lingvistic de mari dimensiuni (LLM) este opțional pentru primele două lecții.
Stdio înseamnă intrare și ieșire standard: fluxurile pe care o gazdă le folosește pentru a face schimb de
mesaje cu un proces de server local.

1. [Construiți primul server](01-first-server/README.md).
2. [Creați un client](02-client/README.md).
3. [Adăugați un LLM clientului](03-llm-client/README.md).
4. [Folosiți un server în Visual Studio Code](04-vscode/README.md).
5. [Folosiți transportul local stdio](05-stdio-server/README.md).
6. [Folosiți HTTP cu fluxuri](06-http-streaming/README.md).
7. [Inspectați și depanați un server](13-mcp-inspector/README.md).

Apoi studiați [securitatea MCP](../02-Security/README.md), apoi
[autentificarea simplă](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), și
[securitatea Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Reveniți aici pentru [testare](08-testing/README.md) și
[implementare](09-deployment/README.md), apoi continuați cu
[implementarea practică](../04-PracticalImplementation/README.md).

### Parcursuri opționale

Explorați [Microsoft Foundry Toolkit](07-aitk/README.md) sau
[alte gazde MCP](12-mcp-hosts/README.md) după ce puteți rula un server local.
După parcursul de bază, încercați [utilizarea avansată a serverului](10-advanced/README.md),
[cererile fără stare și gestionarea explicită a referințelor](17-stateless-core/README.md),
[introducerea utilizatorului în mai multe runde](18-multi-round-trip/README.md) (inclusiv
modul URL: solicitați în browser fără a expune acreditările),
[abonamente și evenimente de modificare](19-subscriptions/README.md),
[migrați un partener din noiembrie și demonstrați ce protocol a fost rulat](20-migrate-legacy-peer/README.md), sau
[Aplicații MCP](15-mcp-apps/README.md). Acestea depășesc parcursul pentru începători.

Demonstrațiile autonome Sampling au fost eliminate. Consultați
[unde a fost mutată lecția 3.14](14-sampling/README.md): solicitați informații de la un utilizator în 3.18 sau apelați
direct un model în 5.6.

**Opțional – necesită cloud:** [Ce este Foundry Toolbox?](16-foundry-toolbox/README.md)
listează instrumentele dintr-o trusă de instrumente Microsoft Foundry. Necesită resurse Azure (contra cost)
și nu face parte din parcursul gratuit pentru începători.

Model Context Protocol (MCP) este un protocol deschis care standardizează modul în care aplicațiile furnizează context LLM-urilor. Gândiți-vă la MCP ca la un port USB-C pentru aplicațiile AI – oferă o modalitate standardizată de a conecta modelele AI la diferite surse de date și instrumente.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Configurați medii de dezvoltare MCP în C#, Java, Python, TypeScript și JavaScript
- Construiți și implementați servere MCP de bază cu funcționalități personalizate (resurse, mesaje și instrumente)
- Creați aplicații gazdă care se conectează la servere MCP
- Testați și depanați implementări MCP
- Înțelegeți provocările obișnuite de configurare și soluțiile acestora
- Conectați implementările MCP la servicii LLM populare

## Configurarea mediului MCP

Înainte de a începe să lucrați cu MCP, este important să vă pregătiți mediul de dezvoltare și să înțelegeți fluxul de lucru de bază. Această secțiune vă va ghida prin pașii inițiali de configurare pentru a vă asigura că începeți fără probleme cu MCP.

### Cerințe preliminare

Înainte de a începe dezvoltarea MCP, asigurați-vă că aveți:

- **Mediu de dezvoltare**: Pentru limbajul ales (C#, Java, Python, TypeScript sau JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm sau orice editor de cod modern
- **Manageri de pachete**: NuGet, Maven/Gradle, pip sau npm/yarn
- **Chei API**: Doar pentru exemplele care apelează un serviciu AI extern; primul
  server și client local nu necesită una. Nu includeți cheile în sistemul de control al versiunilor.


### SDK-uri oficiale

În capitolele următoare veți vedea soluții construite folosind Python, TypeScript,
Java și .NET. Iată SDK-urile oficiale.

Suportul SDK pentru MCP `2026-07-28` este lansat independent pentru fiecare limbaj.
Înainte de a rula un exemplu, verificați versiunea pachetului și notele de lansare ale SDK-ului
pentru reviziile de protocol acceptate. Consultați
[lista oficială de SDK-uri](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Întreținut în colaborare cu Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Întreținut în colaborare cu Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Implementarea oficială pentru TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Implementarea oficială pentru Python (`MCPServer`, numită `FastMCP` înainte de SDK 2.x)
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Implementarea oficială pentru Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Întreținut în colaborare cu Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Implementarea oficială pentru Rust
- [SDK Go](https://github.com/modelcontextprotocol/go-sdk) - Implementarea oficială pentru Go

## Verificați-vă cunoștințele

1. Care este diferența dintre un client MCP și un server MCP?
2. Ce transport pornește un server local ca subprocess?
3. Ce ar trebui să studiați înainte de a expune un server altor utilizatori?

Un client MCP se conectează la un server, care expune funcționalități precum instrumentele.
Transportul stdio folosește un subprocess local. Studiați etapa de securitate înainte de
a pune un server la dispoziția altora.

## Idei principale

- Configurarea unui mediu de dezvoltare MCP este simplă cu SDK-uri specifice fiecărui limbaj
- Construirea serverelor MCP presupune crearea și înregistrarea instrumentelor cu scheme clare
- Clienții MCP se conectează la servere și modele pentru a beneficia de funcționalități extinse
- Testarea și depanarea sunt esențiale pentru implementări MCP fiabile
- Opțiunile de implementare variază de la dezvoltarea locală la soluții bazate pe cloud

## Exersare

Avem un set de exemple care completează exercițiile pe care le veți întâlni în toate capitolele acestei secțiuni. În plus, fiecare capitol are propriile exerciții și teme

- [Calculator Java](./samples/java/calculator/README.md)
- [Calculator .NET](./samples/csharp/README.md)
- [Calculator JavaScript](./samples/javascript/README.md)
- [Calculator TypeScript](./samples/typescript/README.md)
- [Calculator Python](./samples/python/README.md)

## Resurse suplimentare

- [Construiți agenți folosind Model Context Protocol pe Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Ce urmează

Începeți cu prima lecție: [Crearea primului server MCP](01-first-server/README.md)

După Inspector, urmați etapele de securitate și testare din
[parcursul de învățare](#your-learning-path) înainte de a continua la Modulul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->