# Pokretanje ovog primjera

Ova je lekcija usklađena sa [specifikacijom MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj primjer koristi službeni Rust SDK `rmcp` 3.12.1.

Pokrenite klijenta koji povezuje model s lokalnim poslužiteljem kalkulatora.

## Što ćete naučiti

Omogućiti modelu da odabere alat i vrati rezultat alata za konačni odgovor.

## Preduvjeti

Koristite Rust 1.100.1 (izdanje 2024.); pogledajte [službeni vodič za instalaciju](https://www.rust-lang.org/tools/install).
Koristite potpuni klon repozitorija koji sadrži susjedni poslužitelj Rust i implementaciju modela u Microsoft
Foundryju. Naredbe pokrećite iz ovog direktorija. Zahtjevi prema pružatelju usluge
mogu se naplaćivati.
Fiksni aritmetički upit i definicije alata šalju se pružatelju usluge, kao i
rezultat alata kada model odabere alat. Ako promijenite upit, koristite
primjere koji ne sadrže osjetljive podatke.

Klijent poziva implementirani model Microsoft Foundryja putem krajnje točke Azure OpenAI
v1.

> [!NOTE]
> Vrijednost koja se prosljeđuje kao `model` naziv je vaše implementacije u Foundryju, a ne nužno naziv
> temeljnog modela.

## -0- Konfiguriranje Microsoft Foundryja

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Izgradnja primjera

```bash
cargo build --locked
```

## -2- Pokretanje primjera

```bash
cargo run --locked
```

Klijent pokreće MCP poslužitelj kalkulatora iz `01-first-server/solution/rust`
samog (pomoću `cargo run`), dohvaća popis njegovih alata i traži od implementiranog modela da
zbroji dva broja. Ako model odabere `add`, klijent prikazuje predloženi
naziv i argumente radi odobrenja. Unesite `y` za pokretanje
alata; svaki drugi odgovor ili pokretanje bez interaktivnog terminala odbija
poziv. Odobrenje ne znači da je alat siguran. Ako odobri poziv, klijent
šalje rezultat natrag modelu i ispisuje konačni odgovor. Formulacija i ponašanje
modela mogu se razlikovati. Izlaz može izgledati ovako:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Veza MCP-a koristi `server/discover` bez rukovanja za inicijalizaciju.
SDK uz svaki zahtjev prilaže verziju i mogućnosti klijenta.

## -3- Testiranje bez vjerodajnica za oblak

```bash
cargo test --locked
```

Test koristi lokalnu zamjenu krajnje točke modela i stvarni Rust MCP poslužitelj.
Provjerava odbija li se alat koji je odabrao model kada unos nije interaktivan.
Pomoćna funkcija za odobravanje testira se i s odobrenim, odbijenim i praznim odgovorima.
Ne poziva Azure niti zahtijeva ključ. Pokretanje uživo u Foundryju
zahtijeva vlastitu implementaciju i vjerodajnice.

## Što ste naučili

Pretvoriti sheme alata MCP-a u definicije funkcija modela i vratiti rezultate alata modelu.

## Otklanjanje poteškoća

Ako se poslužitelj ne može pokrenuti, provjerite sadrži li potpuni klon susjedni Rust
poslužitelj. U slučaju pogrešaka pružatelja usluge provjerite krajnju točku, implementaciju i ključ u
istom terminalu, bez dijeljenja ključa.

## Provjerite svoje razumijevanje

Kontaktira li `cargo test` model u oblaku? Ne. Koristi lokalnu simulaciju modela.

## Sažetak

Klijent pokreće alat koji je odabrao model i vraća rezultat modelu.

## Što slijedi

Nastavite s [korištenjem poslužitelja u VS Codeu](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->