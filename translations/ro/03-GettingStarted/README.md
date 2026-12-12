# Noțiuni introductive

Această lecție urmărește [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Creează primul tău server MCP](../../../translated_images/ro/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Fă clic pe imaginea de mai sus pentru a vedea videoclipul acestei lecții)_

## Parcursul tău de învățare

Parcurge mai întâi [Conceptele de bază](../01-CoreConcepts/README.md). Apoi urmează aceste
lecții în ordine. Un **server** expune instrumente sau date; un **client** se conectează
la acesta. Un model lingvistic de mari dimensiuni (LLM) este opțional pentru primele două lecții.
Stdio înseamnă intrare și ieșire standard: fluxurile pe care o gazdă le folosește pentru a face schimb de
mesaje cu un proces de server local.

1. [Creează primul tău server](01-first-server/README.md).
2. [Creează un client](02-client/README.md).
3. [Adaugă un LLM clientului tău](03-llm-client/README.md).
4. [Folosește un server în Visual Studio Code](04-vscode/README.md).
5. [Folosește transportul local stdio](05-stdio-server/README.md).
6. [Folosește HTTP cu fluxuri](06-http-streaming/README.md).
7. [Inspectează și depanează un server](13-mcp-inspector/README.md).

Apoi, studiază [securitatea MCP](../02-Security/README.md), apoi
[autentificarea simplă](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)și
[securitatea Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Revino aici pentru [testare](08-testing/README.md) și
[implementare](09-deployment/README.md), apoi continuă cu
[implementarea practică](../04-PracticalImplementation/README.md).

### Parcursuri opționale

Explorează [Microsoft Foundry Toolkit](07-aitk/README.md) sau
[alte gazde MCP](12-mcp-hosts/README.md) după ce poți rula un server local.
După parcursul de bază, încearcă [utilizarea avansată a serverelor](10-advanced/README.md),
[solicitările fără stare și gestionarea explicită a identificatorilor](17-stateless-core/README.md),
[intrarea utilizatorului în mai multe etape](18-multi-round-trip/README.md) (inclusiv
modul URL: solicită informații în browser fără a expune datele de autentificare),
[abonamente și evenimente de modificare](19-subscriptions/README.md),
[migrarea unui participant din noiembrie și demonstrarea protocolului utilizat](20-migrate-legacy-peer/README.md)sau
[Aplicațiile MCP](15-mcp-apps/README.md). Acestea depășesc parcursul pentru începători.

Demonstrațiile Sampling independente au fost eliminate. Vezi
[unde a fost mutată lecția 3.14](14-sampling/README.md): solicită informații unui utilizator în 3.18 sau apelează
direct un model în 5.6.

**Opțional – necesită cloud:** [Ce este Foundry Toolbox?](16-foundry-toolbox/README.md)
listează instrumentele dintr-o trusă Microsoft Foundry. Necesită resurse Azure (cu plată)
și nu face parte din parcursul gratuit pentru începători.

Model Context Protocol (MCP) este un protocol deschis care standardizează modul în care aplicațiile furnizează context LLM-urilor. Gândește-te la MCP ca la un port USB-C pentru aplicațiile AI – oferă o modalitate standardizată de conectare a modelelor AI la diferite surse de date și instrumente.

## Obiective de învățare

La finalul acestei lecții, vei putea să:

- Configurezi medii de dezvoltare MCP în C#, Java, Python, TypeScript și JavaScript
- Creezi și implementezi servere MCP de bază cu funcții personalizate (resurse, prompturi și instrumente)
- Creezi aplicații gazdă care se conectează la servere MCP
- Testezi și depanezi implementări MCP
- Înțelegi problemele frecvente de configurare și soluțiile lor
- Conectezi implementările MCP la servicii LLM populare

## Configurarea mediului MCP

Înainte de a începe să lucrezi cu MCP, este important să-ți pregătești mediul de dezvoltare și să înțelegi fluxul de lucru de bază. Această secțiune te va ghida prin pașii inițiali de configurare, pentru a-ți asigura un început fără probleme cu MCP.

### Cerințe preliminare

Înainte de a începe dezvoltarea cu MCP, asigură-te că ai:

- **Mediu de dezvoltare**: Pentru limbajul ales (C#, Java, Python, TypeScript sau JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm sau orice editor de cod modern
- **Manageri de pachete**: NuGet, Maven/Gradle, pip sau npm/yarn
- **Chei API**: Doar pentru exemplele care apelează un serviciu AI extern; primul
  server și client local nu necesită una. Nu include cheile în sistemul de control al versiunilor.


### SDK-uri oficiale

În capitolele următoare vei vedea soluții create folosind Python, TypeScript,
Java și .NET. Iată SDK-urile oficiale.

Suportul SDK pentru MCP `2026-07-28` se lansează independent pentru fiecare limbaj.
Înainte de a rula un exemplu, verifică versiunea pachetului și notele de lansare ale SDK-ului
pentru reviziile de protocol acceptate. Consultă lista
[oficială de SDK-uri](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Menținut în colaborare cu Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Menținut în colaborare cu Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Implementarea oficială pentru TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Implementarea oficială pentru Python (`MCPServer`, denumită `FastMCP` înainte de SDK 2.x)
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Implementarea oficială pentru Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Menținut în colaborare cu Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Implementarea oficială pentru Rust
- [SDK Go](https://github.com/modelcontextprotocol/go-sdk) - Implementarea oficială pentru Go

## Verifică-ți cunoștințele

1. Care este diferența dintre un client MCP și un server MCP?
2. Ce transport pornește un server local ca subprocess?
3. Ce ar trebui să studiezi înainte de a pune un server la dispoziția altor utilizatori?

Un client MCP se conectează la un server, care expune capabilități precum instrumentele.
Transportul stdio folosește un subprocess local. Studiază etapa despre securitate înainte de
a pune un server la dispoziția altor persoane.

## Idei principale

- Configurarea unui mediu de dezvoltare MCP este simplă cu SDK-uri specifice fiecărui limbaj
- Crearea serverelor MCP implică realizarea și înregistrarea instrumentelor cu scheme clare
- Clienții MCP se conectează la servere și modele pentru a beneficia de capabilități extinse
- Testarea și depanarea sunt esențiale pentru implementări MCP fiabile
- Opțiunile de implementare variază de la dezvoltarea locală la soluțiile bazate pe cloud

## Exersare

Avem un set de exemple care completează exercițiile pe care le vei întâlni în toate capitolele acestei secțiuni. În plus, fiecare capitol are propriile exerciții și teme

- [Calculator Java](./samples/java/calculator/README.md)
- [Calculator .NET](./samples/csharp/README.md)
- [Calculator JavaScript](./samples/javascript/README.md)
- [Calculator TypeScript](./samples/typescript/README.md)
- [Calculator Python](./samples/python/README.md)

## Resurse suplimentare

- [Creează agenți folosind Model Context Protocol în Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Ce urmează

Începe cu prima lecție: [Crearea primului tău server MCP](01-first-server/README.md)

După Inspector, urmează etapele despre securitate și testare din
[parcursul tău de învățare](#your-learning-path) înainte de a continua cu Modulul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->