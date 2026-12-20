# Korištenje poslužitelja iz GitHub Copilot Agent načina rada

Ova je lekcija usklađena sa specifikacijom [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna razina. **Procijenjeno trajanje:** 45–90 minuta, ne uključujući postavljanje.
**Preduvjet:** [Stvaranje klijenta](../02-client/README.md), lokalnog MCP
poslužitelja, Visual Studio Codea i proširenja GitHub Copilot.
Vježba koristi Node.js 26.14.0 LTS i potpuni klon repozitorija.

**Put učenja:** [Prethodno: klijent s LLM-om](../03-llm-client/README.md) |
[Sljedeće: stdio transport](../05-stdio-server/README.md).

Visual Studio Code s GitHub Copilotom MCP je glavno računalo. Glavno računalo stvara
MCP klijent za svaki poslužitelj, čime alati tog poslužitelja postaju dostupni u vašem
uređivaču. Primjerice, GitHub MCP poslužitelj omogućuje vam rad s GitHubom putem
upita umjesto upisivanja svake naredbe u terminal.

## Pregled

U ovoj ćete lekciji naučiti kako povezati MCP poslužitelj sa sesijom Copilota u
Visual Studio Codeu.

## Ciljevi učenja

Po završetku ove lekcije moći ćete:

- Koristiti MCP poslužitelj putem Visual Studio Codea.
- Pokretati mogućnosti poput alata putem GitHub Copilota.
- Konfigurirati Visual Studio Code da pronađe vaš MCP poslužitelj i upravlja njime.

## Upotreba

Upotrijebite sučelje VS Codea da biste dodali poslužitelj u sesiju Copilota. Prije pokretanja pregledajte
naredbu i dozvole poslužitelja.

### Raniji primjeri sučelja

Ove snimke zaslona prikazuju ranije sučelje. Za sesije Copilota slijedite trenutačne korake
u nastavku.

![Raniji izbornik načina razgovora s odabranim Agentom.](../../../../translated_images/hr/chat-mode-agent.729a22473f822216.webp)
![Raniji birač alata s popisom alata poslužitelja fetch i memory.](../../../../translated_images/hr/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Raniji popis poslužitelja s zaustavljenim poslužiteljima fetch i memory.](../../../../translated_images/hr/mcp-list-servers.fce89eefe3f30032.webp)

U sljedećim odjeljcima detaljnije ćemo objasniti kako upotrebljavamo vizualno sučelje.

## Pristup

Evo kako trebamo pristupiti tome na visokoj razini:

- Konfigurirati datoteku za pronalaženje našeg MCP poslužitelja.
- Pokrenuti/povezivanje s tim poslužiteljem kako bi prikazao svoje mogućnosti.
- Koristiti te mogućnosti putem sučelja GitHub Copilot Chata.

Sjajno, sada kada razumijemo tijek rada, isprobajmo korištenje MCP poslužitelja putem Visual Studio Codea kroz vježbu.

## Vježba: korištenje poslužitelja

U ovoj ćemo vježbi konfigurirati Visual Studio Code da pronađe vaš MCP poslužitelj kako biste ga mogli koristiti putem sučelja GitHub Copilot Chata.

### -1- Izgradite poslužitelj

Ovaj primjer pretpostavlja da ste otvorili ovaj repozitorij u VS Codeu i pokreće
[prvi TypeScript poslužitelj](../01-first-server/solution/typescript/README.md).
Najprije izgradite taj poslužitelj u njegovoj vlastitoj mapi projekta:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Dodajte poslužitelj u Copilot

1. U sesiji razgovora u VS Codeu odaberite **Copilot** kao cilj sesije.
1. Otvorite paletu naredbi, pokrenite **MCP: Add Server**, i odaberite **Command
   (stdio)**.
1. Unesite `node` nakon čega slijedi apsolutna putanja do izgrađene
   `01-first-server/solution/typescript/build/index.js` datoteke u vašoj lokalnoj kopiji repozitorija.
   Stavite putanju u navodnike ako sadrži razmake.
1. Nazovite poslužitelj `hello-mcp`, a zatim odaberite **Global** > **Copilot Global**.
   Prije prihvaćanja pregledajte upit za potvrdu pouzdanosti poslužitelja.

Vođeno postavljanje koristi izvornu konfiguraciju Copilota. Stariji
`.vscode/mcp.json` `servers` formatom upravlja uređivač, a pripada
zastarjelom lokalnom alatu; postojeće stavke koje ispunjavaju uvjete mogu se proslijediti, ali
ne bi se trebale koristiti kao zadana postavka za novo postavljanje Copilota. Pogledajte
[referentni vodič za konfiguraciju](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za dijeljenje u radnom prostoru i kompatibilnost.

### -3- Pokrenite alat

1. Zatražite od Copilota da upotrijebi `hello-mcp` alat addition za zbrajanje brojeva 22 i 1.
1. Pregledajte i odobrite poziv alata ako se to zatraži. Provjerite pojedinosti poziva alata
   kako biste potvrdili da je upotrijebio alat `add` i vratio 23.

Ako se poslužitelj ne pokrene, provjerite apsolutnu putanju i potvrdite da je `node` na
vašem PATH-u, a zatim pregledajte izlaz poslužitelja putem naredbe **MCP: List Servers**. Za
dodatnu pomoć pogledajte [rješavanje problema s MCP-om](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Zadatak

Dodajte poslužitelj u Copilot, pozovite njegov `add` alat i pregledajte rezultat.
Zatim onemogućite poslužitelj kada vam više ne bude potreban.

## Rješenje

[Rješenje](./solution/README.md)

## Ključne napomene

Ključne napomene iz ovog poglavlja su sljedeće:

- Visual Studio Code s GitHub Copilotom glavno je računalo koje stvara klijent za
  svaki MCP poslužitelj s kojim se poveže.
- Sučelje GitHub Copilot Chata služi za interakciju s poslužiteljima.
- Izvorna konfiguracija Copilota razlikuje se od starijeg formata kojim upravlja uređivač.
  Nemojte stavljati API ključeve u dijeljene konfiguracijske datoteke.

## Provjerite svoje razumijevanje

Zašto treba provjeriti poziv alata, kao i odgovor u chatu? Pojedinosti poziva alata
prikazuju koji je MCP alat pozvan i što je vratio.

## Primjeri

- [Java kalkulator](../samples/java/calculator/README.md)
- [.NET kalkulator](../samples/csharp/README.md)
- [JavaScript kalkulator](../samples/javascript/README.md)
- [TypeScript kalkulator](../samples/typescript/README.md)
- [Python kalkulator](../samples/python/README.md)

## Dodatni resursi

- [Dokumentacija za Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Što slijedi

- Sljedeće: [Stvaranje stdio poslužitelja](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->