# Pokretanje ovog primjera

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj klijent koristi veliki jezični model (LLM) pružatelja: navodi alate
poslužitelja MCP-a, prosljeđuje ih modelu i poziva alat koji model odabere.

## Što ćete naučiti

Proslijediti definicije alata MCP-a modelu i izvršiti alat koji odabere.

## Preduvjeti

Potrebni su vam [Node.js](https://nodejs.org/) 26.14.0 LTS i implementacija modela u okruženju
Microsoft Foundry (Azure OpenAI). Upotrijebite podržano izdanje Node.js LTS.
Pokrenite naredbe u nastavku iz ovog direktorija. Zahtjevi prema pružatelju mogu se naplaćivati.

## -1- Instalirajte ovisnosti

```bash
npm ci
```

## -2- Konfigurirajte Microsoft Foundry

Za izvanmrežnu provjeru pokrenite `npm test`. Izrađuje primjer, oponaša model
krajnju točku na localhostu te testira odobravanje i odbijanje u neinteraktivnom načinu rada. Ovo
ne provjerava aktivnu implementaciju u okruženju Microsoft Foundry.

Implementirajte aktivni model, primjerice `gpt-5.1` u okruženju Microsoft Foundry, a zatim postavite:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

U PowerShellu postavite iste vrijednosti pomoću:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Zamijenite rezervirane vrijednosti vlastitim vrijednostima. `AZURE_OPENAI_DEPLOYMENT` je
naziv implementacije, koji se može razlikovati od naziva modela. Nemojte predavati ključeve u spremište.
Pružatelj prima upit i opise alata. Upotrebljavajte nesenzitivne
primjere i proučite pravila pružatelja o postupanju s podacima.

## -3- Izradite primjer

```bash
npm run build
```

## -4- Pokrenite klijent

```sh
npm run client
```

Klijent pokreće poslužitelj (`build/index.js`) putem standardnog ulaza i
izlaza (stdio) i završava s radom. Trebali biste vidjeti rezultat sličan ovom:
Ako model odabere alat, provjerite njegov naziv i argumente te unesite `y` kako biste ga
odobrili. Odbijanje ili neinteraktivni unos rezultira sigurnim odbijanjem. Model može
odgovoriti bez odabira alata.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Ovaj primjer ispisuje rezultat alata; ne šalje taj rezultat natrag
modelu radi završnog odgovora. Zapisnici uključuju argumente i rezultate alata, stoga upotrebljavajte
nesenzitivne unose i provjerite zapisnike prije dijeljenja.

## Rješavanje problema

Ako klijent javi da su `AZURE_OPENAI_ENDPOINT` i
`AZURE_OPENAI_API_KEY` obavezni, postavite ih oba u terminalu u kojem pokrećete
klijent. Ako se implementacija ne može pronaći, provjerite krajnju točku i
`AZURE_OPENAI_DEPLOYMENT` u odnosu na svoju implementaciju u okruženju Foundry.

## Provjerite svoje razumijevanje

Dokazuje li izvanmrežni test da vaša implementacija u okruženju Foundry radi? Ne. Oponaša
krajnju točku modela i ne provjerava autorizaciju u oblaku.

## Sažetak

Model odabire alat, a klijent MCP-a ga izvršava.

## Što slijedi

Nastavite s [korištenjem poslužitelja u VS Code-u](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->