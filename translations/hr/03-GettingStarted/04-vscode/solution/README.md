# Primjer konfiguracije za VS Code

Ova lekcija prati [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurirajte lokalni poslužitelj za Copilot u VS Codeu, a zatim usporedite naslijeđeni
format konfiguracije kojim upravlja uređivač.

## Što ćete naučiti

Dodati poslužitelj putem stdio sučelja i provjeriti rezultat poziva alata.

## Preduvjeti

Koristite VS Code s Copilotom i [prvi poslužitelj u TypeScriptu](../../01-first-server/solution/typescript/README.md)
izgrađen u potpunom klonu spremišta.

## Trenutačno postavljanje Copilota

Izradite [prvi poslužitelj u TypeScriptu](../../01-first-server/solution/typescript/README.md).
U Copilot sesiji pokrenite **MCP: Add Server**, odaberite **Command (stdio)**,
i unesite `node` nakon čega unesite apsolutnu putanju do izgrađenog `build/index.js`.
Nazovite ga `hello-mcp` i odaberite **Global** > **Copilot Global**. Zatražite od Copilota
da upotrijebi svoj `add` alat i provjerite rezultat alata. Pogledajte [lekciju](../README.md)
za potpune korake.

## Primjer naslijeđene konfiguracije

Konfiguracija u nastavku stariji je primjer kojim upravlja uređivač, a odnosi se na zastarjelo okruženje
Local. Unosi koji ispunjavaju uvjete mogu se proslijediti Copilotu, no
ulazni upit specifičan za Local u primjeru za .NET ne može se proslijediti. Pogledajte
[referencu za konfiguraciju](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
prije ponovne upotrebe.

### Naslijeđeni mcp.json kojim upravlja uređivač

Evo datoteke koju možete koristiti kao referencu, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopirajte je u `.vscode` mapu u radnom prostoru koji otvorite u VS Codeu.

Po potrebi promijenite unos poslužitelja tako da upućuje na vaš poslužitelj, uključujući cijelu naredbu za njegovo pokretanje. Upotrijebite apsolutnu putanju ili `${workspaceFolder}`: relativna putanja, kao što je `build/index.js` funkcionira samo kada je radni prostor koji ste otvorili mapa samog poslužitelja.

U prethodno navedenoj datoteci primjera unos poslužitelja izgleda ovako. Pretpostavlja se da ste ovo spremište otvorili kao radni prostor, a TypeScript poslužitelj pokreće se iz [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), stoga najprije izgradite taj poslužitelj:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Možda ćete morati unijeti korijensku mapu GitHubova spremišta, koju možete dohvatiti naredbom, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Unos node.js odgovara pokretanju `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Unos za .NET funkcionira i s `${workspaceFolder}` umjesto `${input:repository-root}` kada ste spremište otvorili kao radni prostor.

- Prilagodite ovaj unos poslužitelja lokaciji datoteke poslužitelja ili potrebama pokretanja poslužitelja, ovisno o odabranom okruženju izvođenja i lokaciji poslužitelja.

## Korištenje značajki u naslijeđenom poslužitelju

- Kliknite ikonu `play` nakon što dodate *mcp.json* u *.mapu* ,

    Primijetite da se ikona alata mijenja i prikazuje veći broj dostupnih alata. Ikona alata nalazi se odmah iznad polja za razgovor u GitHub Copilotu.

## Pokretanje alata u naslijeđenom sučelju

- U prozor za razgovor upišite upit koji odgovara opisu alata. Na primjer, da biste pokrenuli alat `add` upišite nešto poput „add 3 to 20”.

    Iznad tekstnog okvira za razgovor trebao bi se prikazati alat koji možete odabrati za pokretanje, kao na ovoj slici:

    ![Ranije sučelje za razgovor koje traži odobrenje za pokretanje alata add.](../../../../../translated_images/hr/vscode-agent.d5a0e0b897331060.webp)

    Odabirom alata trebao bi se prikazati brojčani rezultat „23” ako ste upisali upit poput prethodno navedenog.

## Otklanjanje poteškoća

Ako Copilot ne može pokrenuti poslužitelj, provjerite je li poslužitelj izgrađen i upućuje li
konfigurirana apsolutna putanja na `build/index.js`.

## Provjerite jeste li razumjeli

Na što se odnosi `${workspaceFolder}` u primjeru kojim upravlja uređivač? To je
mapa koju ste otvorili u VS Codeu, pa putanja poslužitelja mora biti relativna u odnosu na tu
mapu. Izvorna konfiguracija Copilota koristi drukčiji format.

## Sažetak

Trenutačno postavljanje Copilota i naslijeđena konfiguracija kojom upravlja uređivač koriste različite
formate za registraciju poslužitelja.

## Što slijedi

Nastavite s [stdio prijenosom](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->