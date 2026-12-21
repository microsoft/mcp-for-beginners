# MCP u praksi: primjeri iz stvarnog svijeta

[![MCP u praksi: primjeri iz stvarnog svijeta](../../../translated_images/hr/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Kliknite gornju sliku da biste pogledali video ove lekcije)_

Protokol konteksta modela (MCP) mijenja način na koji AI aplikacije komuniciraju s podacima, alatima i uslugama. U ovom su odjeljku prikazani primjeri iz stvarnog svijeta koji pokazuju praktičnu primjenu MCP-a u različitim poslovnim scenarijima.

## Pregled

U ovom su odjeljku prikazani konkretni primjeri implementacija MCP-a i načini na koje organizacije koriste ovaj protokol za rješavanje složenih poslovnih izazova. Proučavanjem ovih primjera steći ćete uvid u svestranost, skalabilnost i praktične prednosti MCP-a u stvarnim scenarijima.

Ova je lekcija usklađena sa specifikacijom [MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Vanjski poslužitelji možda podržavaju drugu reviziju; prije povezivanja provjerite njihovu kompatibilnost
Lokalni primjer u dokumentaciji podržava ciljnu reviziju.

## Vaš put kroz primjere

Nakon [modula 8](../08-BestPractices/README.md), počnite s
[primjerom dokumentacije](./docs-mcp/README.md): za njegovu izvanmrežnu vježbu potreban je Python
ali ne i račun u oblaku. Zatim odaberite primjer koji vas zanima. Ostali su primjeri
prvenstveno analize dizajna; njihovi neobavezni tijekovi rada uživo zahtijevaju
vanjske usluge i mogu uzrokovati troškove.

| Primjer | Što ćete uvježbati | Razina i trajanje |
|---|---|---|
| [Dohvaćanje dokumentacije](./docs-mcp/README.md) | Pokrenite lokalni klijent i usporedite izvanmrežne rezultate s dokumentacijom uživo. | Srednja razina, 45–90 minuta |
| [Putnički agenti](./travelagentsample.md) | Pratite zahtjev kroz aplikaciju i MCP alate. | Srednja razina, 20–40 minuta |
| [Azure DevOps i YouTube](./UpdateADOItemsFromYT.md) | Osmislite odobreno ažuriranje uz provjeru revizije. | Srednja razina, 20–40 minuta |
| [API Management](./apimsample.md) | Izložite REST operaciju kao alat i razmotrite kontrole pristupa. | Srednja razina, 20–40 minuta |
| [Objavljivanje na društvenim mrežama](./publora-social-publishing.md) | Osmislite zaštitne mjere za alat koji mijenja vanjske podatke. | Srednja razina, 20–40 minuta |
| [GitHub MCP imenik](#7-github-mcp-registry--accelerating-agentic-integration) | Procijenite integraciju prije nego što joj ukažete povjerenje. | Srednja razina, 20–40 minuta |

Procjene ne uključuju instalaciju, preuzimanja, postavljanje računa ni dodjelu resursa u oblaku.
Indeks služi za navigaciju, a ne predstavlja dodatnu vremenski ograničenu lekciju.
Prije početka dovršite osnovne vježbe za poslužitelj i klijent u
[modulu 3](../03-GettingStarted/README.md) i ponovite
[sigurnost](../02-Security/README.md). MCP *domaćin* je aplikacija koja
koristi MCP klijent za komunikaciju s poslužiteljem; *alat* je operacija koju
poslužitelj izlaže. Za ponavljanje pogledajte [osnovne koncepte](../01-CoreConcepts/README.md) .

## Ključni ciljevi učenja

Proučavanjem ovih primjera moći ćete:

- Razumjeti kako se MCP može primijeniti za rješavanje konkretnih poslovnih problema
- Upoznati različite obrasce integracije i arhitekturne pristupe
- Prepoznati najbolje prakse za implementaciju MCP-a u poslovnim okruženjima
- Steći uvid u izazove i rješenja iz stvarnih implementacija
- Prepoznati mogućnosti za primjenu sličnih obrazaca u vlastitim projektima

## Istaknuti primjeri

### 1. [Azure AI putnički agenti – referentna implementacija](./travelagentsample.md)

Pratite zahtjev za putovanje kroz aplikacijski orkestrator i MCP alate
koji se hostaju neovisno. Orkestrator koordinira agente; MCP omogućuje
granicu između klijenta i poslužitelja za alate.

### 2. [Ažuriranje stavki u Azure DevOpsu na temelju podataka s YouTubea](./UpdateADOItemsFromYT.md)

Planirajte odobreno ažuriranje radne stavke u Azure DevOpsu na temelju broja pregleda
na YouTubeu. Prije bilo kakvog zapisivanja provjerite izvor, broj, vremensku oznaku i reviziju stavke.

### 3. [Dohvaćanje dokumentacije u stvarnom vremenu uz MCP](./docs-mcp/README.md)

Pokrenite Python klijent s lokalnim, odabranim poslužiteljem dokumentacije. Po želji
usporedite rezultat s pretraživanjem na Microsoft Learnu uživo uz izričitu
kompatibilnost sa starijom verzijom.

### 4. [Interaktivni generator plana učenja uz MCP](./docs-mcp/README.md)

U istom primjeru s dokumentacijom unesite temu i trajanje da biste iz rezultata pretraživanja sastavili tjedne
cjeline. Rezultat nije odgovor koji je generirao LLM niti
provjeren nastavni plan za certifikaciju.

### 5. [Dokumentacija u uređivaču uz MCP poslužitelj u VS Codeu](./docs-mcp/README.md)

Isti primjer s dokumentacijom uključuje i neobavezni vodič za VS Code. Konfigurirajte
udaljeni poslužitelj, zatražite pretraživanje samo za čitanje i provjerite izvore.

### 6. [Stvaranje APIM MCP poslužitelja](./apimsample.md)

Odaberite API operaciju koju želite izložiti kao alat i razmotrite kontrole pristupa.
Neobavezni vodič koristi Azure API Management (APIM), što može uzrokovati troškove.

### 7. [GitHub MCP registar — ubrzavanje agentnih integracija](https://github.com/mcp)

GitHub MCP imenik pomaže vam pronaći integracije poslužitelja.

#### Pregled
Poslužitelji povezuju aplikacije s vanjskim alatima i podacima. Imenik vam može pomoći
pronaći moguće opcije; ne jamči njihovu sigurnost ni kompatibilnost.

#### Opis problema
Poslužitelji se razlikuju po izdavaču, dozvolama, kvaliteti i podržanoj verziji protokola.
Nepoznatu integraciju potrebno je pregledati prije povezivanja.

#### Arhitektura rješenja
Pregledajte popis te izvor i upute za postavljanje izdavača. Prije povezivanja provjerite
zatražene dozvole i kompatibilnost s klijentom.

#### Moguće prednosti
Popisi mogu olakšati pronalaženje pojedinosti o konfiguraciji. Oni su polazišne
točke za procjenu, a ne preporuke.

#### Strateška vrijednost
Zabilježite verziju i dozvole koje ste pregledali kako bi druga osoba mogla
ponoviti procjenu.

#### Isprobajte: procijenite stavku na popisu

Otvorite [GitHub MCP imenik](https://github.com/mcp), odaberite jednu stavku
i zabilježite njezina izdavača, izvorni repozitorij, zatražene dozvole i
dokumentiranu verziju protokola. Za ovu vježbu nemojte je instalirati. Ako neki od
tih podataka nedostaje, označite ga kao nepoznat i prije povezivanja pregledajte
dokumentaciju izdavača. Stavka u imeniku služi za pronalaženje, a ne
dokazuje da je poslužitelj siguran ili da podržava određenu reviziju protokola.

### 8. [Objavljivanje na društvenim mrežama putem agenta](./publora-social-publishing.md)

Ovaj primjer istražuje **udaljeni MCP poslužitelj s mogućnošću pisanja** — onaj čiji alati
mogu poduzimati vanjske radnje — koristeći objavljivanje na društvenim mrežama kao primjer. Razmatra
skicu, ljudsko odobrenje i zakazivanje bez potrebe za stvarnom objavom.

Razmotrite autorizaciju, ljudsko odobrenje, sigurna ponavljanja pokušaja i izolirano testiranje.
Napomene o alatima samo su smjernice, a ne mehanizam provedbe dozvola.

## Zaključak

Ovi primjeri prikazuju različite načine upotrebe MCP-a: čitanje dokumentacije, povezivanje
postojećih API-ja i koordiniranje rada koji može promijeniti vanjske podatke. Koristite ove
obrasce kao polazišne točke, a ne kao potvrdu spremnosti za produkciju.
Provjerite odabranu reviziju protokola, SDK, ponašanje pružatelja usluge i autorizaciju
u okruženju u kojem namjeravate pokrenuti svaku integraciju.

## Dodatni resursi

- [GitHub repozitorij Azure AI putničkih agenata](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP alat](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP alat](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP poslužitelj](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP registar — ubrzavanje agentnih integracija](https://github.com/mcp)
- [Primjeri zajednice MCP-a](https://github.com/microsoft/mcp)

## Provjerite svoje razumijevanje

Odaberite jedan primjer i objasnite koja aplikacija koordinira rad, koja je
operacija MCP alat i koja su dopuštenja potrebna alatu. Primjerice, u
primjeru s dokumentacijom Python klijent poziva alat za pretraživanje samo za čitanje;
poslužitelj ne koordinira plan učenja.

## Što slijedi

- Prethodno: [Modul 8: Najbolje prakse](../08-BestPractices/README.md)
- Započnite: [Dohvaćanje dokumentacije](./docs-mcp/README.md)
- Nakon primjera: [Modul 5: Napredne teme](../05-AdvancedTopics/README.md)
- Neobavezna kasnija vježba: [Modul 10: Tijekovi rada s AI-jem](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->