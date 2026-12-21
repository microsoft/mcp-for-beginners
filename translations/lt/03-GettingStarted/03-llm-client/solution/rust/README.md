# Šio pavyzdžio vykdymas

Ši pamoka atitinka [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šiame pavyzdyje naudojamas oficialus Rust SDK `rmcp` 3.12.1.

Paleiskite klientą, kuris sujungia modelį su vietiniu skaičiuotuvo serveriu.

## Ko išmoksite

Leisti modeliui pasirinkti įrankį ir grąžinti įrankio rezultatą galutiniam atsakymui.

## Būtinosios sąlygos

Naudokite Rust 1.100.1 (2024 m. leidimą); žr. [oficialų diegimo vadovą](https://www.rust-lang.org/tools/install).
Visą saugyklos kloną, kuriame yra gretimas Rust serveris ir Microsoft
Foundry modelio diegimas. Komandas vykdykite iš šio katalogo. Užklausos teikėjui
gali būti apmokestinamos.
Fiksuota aritmetikos užklausa ir įrankių apibrėžtys siunčiamos teikėjui, taip pat
įrankio rezultatas, kai modelis pasirenka įrankį. Jei pakeisite užklausą,
naudokite pavyzdžius, kuriuose nėra jautrios informacijos.

Klientas iškviečia Microsoft Foundry įdiegtą modelį per Azure OpenAI
v1 galinį punktą.

> [!NOTE]
> reikšmė, perduodama kaip `model` yra jūsų Foundry diegimo pavadinimas, nebūtinai
> pagrindinio modelio pavadinimas.

## -0- Microsoft Foundry konfigūravimas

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

## -1- Pavyzdžio kompiliavimas

```bash
cargo build --locked
```

## -2- Pavyzdžio vykdymas

```bash
cargo run --locked
```

Klientas paleidžia skaičiuotuvo MCP serverį iš `01-first-server/solution/rust`
paties katalogo (naudodamas `cargo run`)sudėti du skaičius. Jei modelis pasirenka
du skaičius. Jei modelis pasirenka `add`klientas parodo siūlomą
pavadinimą ir argumentus, kad patvirtintumėte. Įveskite `y` norėdami paleisti
įrankį; bet kuris kitas atsakymas arba vykdymas be interaktyviojo terminalo atmeta iškvietimą.
Patvirtinimas negarantuoja, kad įrankis yra saugus. Jei patvirtinama, klientas
siunčia rezultatą atgal modeliui ir išveda galutinį atsakymą. Formuluotė ir modelio
elgsena gali skirtis. Išvestis gali atrodyti taip:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP ryšiui naudojamas `server/discover` be inicijavimo pasisveikinimo.
SDK prie kiekvienos užklausos prideda versiją ir kliento galimybes.

## -3- Testavimas be debesies kredencialų

```bash
cargo test --locked
```

Testui naudojamas vietinis modelio galinio punkto imitatorius ir tikras Rust MCP serveris.
Tikrinama, ar modelio pasirinktas įrankis atmetamas, kai įvestis nėra interaktyvi.
Taip pat tikrinama patvirtinimo pagalbinė funkcija, pateikiant patvirtintus, atmestus ir tuščius atsakymus.
Ji nesikreipia į Azure ir nereikalauja rakto. Norint vykdyti tiesiogiai Foundry
reikia turėti savo diegimą ir kredencialus.

## Ko išmokote

Konvertuoti MCP įrankių schemas į modelio funkcijų apibrėžtis ir grąžinti įrankių rezultatus modeliui.

## Trikčių šalinimas

Jei serverio nepavyksta paleisti, patikrinkite, ar visame klone yra gretimas Rust
serveris. Jei kyla teikėjo klaidų, tame pačiame terminale patikrinkite galinį punktą, diegimą ir raktą
neatskleisdami rakto.

## Pasitikrinkite, ar supratote

Ar `cargo test` kreipiasi į debesies modelį? Ne. Naudojamas vietinis modelio imitatorius.

## Santrauka

Klientas paleidžia modelio pasirinktą įrankį ir grąžina rezultatą modeliui.

## Kas toliau

Tęskite toliau su [serveriu VS Code aplinkoje](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->