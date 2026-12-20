# Početak

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Izradite svoj prvi MCP poslužitelj](../../../translated_images/hr/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

## Vaš put učenja

Najprije dovršite [osnovne koncepte](../01-CoreConcepts/README.md). Zatim pratite ove
lekcije redom. Jedan **poslužitelj** izlaže alate ili podatke, dok se **klijent** povezuje
s njim. Veliki jezični model (LLM) nije obavezan za prve dvije lekcije.
Stdio označava standardni ulaz i izlaz: tokove koje domaćin koristi za razmjenu
poruka s lokalnim procesom poslužitelja.

1. [Izradite svoj prvi poslužitelj](01-first-server/README.md).
2. [Izradite klijenta](02-client/README.md).
3. [Dodajte LLM klijentu](03-llm-client/README.md).
4. [Koristite poslužitelj u Visual Studio Codeu](04-vscode/README.md).
5. [Koristite lokalni stdio prijenos](05-stdio-server/README.md).
6. [Koristite Streamable HTTP](06-http-streaming/README.md).
7. [Pregledajte i otklonite pogreške na poslužitelju](13-mcp-inspector/README.md).

Zatim proučite [sigurnost MCP-a](../02-Security/README.md), a potom
[jednostavnu autentifikaciju](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), i
[sigurnost Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Vratite se ovdje radi [testiranja](08-testing/README.md) i
[implementacije](09-deployment/README.md), a zatim nastavite s
[praktičnom implementacijom](../04-PracticalImplementation/README.md).

### Izborne mogućnosti

Istražite [Microsoft Foundry Toolkit](07-aitk/README.md) ili
[druge MCP domaćine](12-mcp-hosts/README.md) nakon što budete mogli pokrenuti lokalni poslužitelj.
Nakon osnovnog puta isprobajte [napredno korištenje poslužitelja](10-advanced/README.md),
[zahtjeve bez stanja i izričite ručice](17-stateless-core/README.md),
[višekružni unos korisnika](18-multi-round-trip/README.md) (uključujući
način rada URL: pitajte u pregledniku bez izlaganja vjerodajnica),
[pretplate i događaje promjena](19-subscriptions/README.md),
[migrirajte prosinačkog sudionika i provjerite koji je protokol korišten](20-migrate-legacy-peer/README.md), ili
[MCP Apps](15-mcp-apps/README.md). To nadilazi početnički put.

Samostalne demonstracije Samplinga uklonjene su. Pogledajte
[kamo je premještena lekcija 3.14](14-sampling/README.md): zatražite unos od korisnika u lekciji 3.18 ili pozovite
model izravno u lekciji 5.6.

**Izborno – potreban je oblak:** [Što je Foundry Toolbox?](16-foundry-toolbox/README.md)
navodi alate u paketu alata Microsoft Foundry. Potrebni su mu Azureovi (resursi koji se plaćaju)
i nije dio besplatnog početničkog programa.

Model Context Protocol (MCP) otvoreni je protokol koji standardizira način na koji aplikacije pružaju kontekst LLM-ovima. Zamislite MCP kao USB-C priključak za aplikacije umjetne inteligencije – pruža standardiziran način povezivanja modela umjetne inteligencije s različitim izvorima podataka i alatima.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Postaviti razvojna okruženja za MCP u jezicima C#, Java, Python, TypeScript i JavaScript
- Izraditi i implementirati osnovne MCP poslužitelje s prilagođenim značajkama (resursima, upitima i alatima)
- Izraditi aplikacije domaćine koje se povezuju s MCP poslužiteljima
- Testirati implementacije MCP-a i otklanjati njihove pogreške
- Razumjeti česte izazove pri postavljanju i njihova rješenja
- Povezati svoje implementacije MCP-a s popularnim LLM uslugama

## Postavljanje okruženja za MCP

Prije nego što počnete raditi s MCP-om, važno je pripremiti razvojno okruženje i razumjeti osnovni tijek rada. U ovom će vas odjeljku voditi kroz početne korake postavljanja kako bi početak rada s MCP-om protekao glatko.

### Preduvjeti

Prije nego što se upustite u razvoj za MCP, provjerite imate li:

- **Razvojno okruženje**: Za odabrani jezik (C#, Java, Python, TypeScript ili JavaScript)
- **IDE/Uređivač**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ili bilo koji suvremeni uređivač koda
- **Upravitelji paketa**: NuGet, Maven/Gradle, pip ili npm/yarn
- **API ključeve**: Samo za primjere koji pozivaju vanjsku uslugu umjetne inteligencije; prvi
  lokalni poslužitelj i klijent ne zahtijevaju ključ. Nemojte pohranjivati ključeve u sustav za upravljanje izvornim kodom.


### Službeni SDK-ovi

U sljedećim poglavljima vidjet ćete rješenja izrađena pomoću Pythona, TypeScripta,
Jave i .NET-a. Ovo su službeni SDK-ovi.

Podrška za MCP u SDK-ovima `2026-07-28` uvodi se neovisno za svaki jezik.
Prije pokretanja primjera provjerite verziju paketa i napomene o izdanju SDK-a
kako biste saznali koje su revizije protokola podržane. Pogledajte
[službeni popis SDK-ova](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Održava se u suradnji s Microsoftom
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Održava se u suradnji sa Spring AI-jem
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Službena implementacija za TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Službena implementacija za Python (`MCPServer`, koja se zvala `FastMCP` prije SDK-a 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Službena implementacija za Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Održava se u suradnji s Loopwork AI-jem
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Službena implementacija za Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Službena implementacija za Go

## Provjerite svoje razumijevanje

1. Koja je razlika između MCP klijenta i MCP poslužitelja?
2. Koji prijenos pokreće lokalni poslužitelj kao potproces?
3. Što biste trebali proučiti prije nego što poslužitelj učinite dostupnim drugim korisnicima?

MCP klijent povezuje se s poslužiteljem koji izlaže mogućnosti kao što su alati.
Prijenos stdio koristi lokalni potproces. Prije nego što
poslužitelj učinite dostupnim drugima, proučite sigurnosnu fazu.

## Ključne napomene

- Postavljanje razvojnog okruženja za MCP jednostavno je uz SDK-ove za pojedine jezike
- Izrada MCP poslužitelja uključuje stvaranje i registraciju alata s jasnim shemama
- MCP klijenti povezuju se s poslužiteljima i modelima kako bi iskoristili proširene mogućnosti
- Testiranje i otklanjanje pogrešaka nužni su za pouzdane implementacije MCP-a
- Mogućnosti implementacije obuhvaćaju lokalni razvoj i rješenja u oblaku

## Vježbanje

Pripremili smo skup primjera koji nadopunjuju vježbe u svim poglavljima ovog odjeljka. Osim toga, svako poglavlje ima i vlastite vježbe i zadatke

- [Kalkulator u Javi](./samples/java/calculator/README.md)
- [Kalkulator za .NET](./samples/csharp/README.md)
- [Kalkulator u JavaScriptu](./samples/javascript/README.md)
- [Kalkulator u TypeScriptu](./samples/typescript/README.md)
- [Kalkulator u Pythonu](./samples/python/README.md)

## Dodatni resursi

- [Izradite agente pomoću protokola Model Context Protocol na platformi Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Što slijedi

Započnite s prvom lekcijom: [Izrada prvog MCP poslužitelja](01-first-server/README.md)

Nakon Inspectora pratite sigurnosne i testne faze na
[svom putu učenja](#your-learning-path) prije nego što nastavite s modulom 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->