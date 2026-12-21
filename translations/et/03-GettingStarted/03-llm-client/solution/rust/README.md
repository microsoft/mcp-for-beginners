# Selle näite käivitamine

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See näide kasutab ametlikku Rusti SDK-d `rmcp` 3.12.1.

Käivita klient, mis ühendab mudeli kohaliku kalkulaatoriserveriga.

## Mida õpid

Luba mudelil tööriist valida ja tagasta tööriista tulemus lõpliku vastusena.

## Eeldused

Kasuta Rusti versiooni ((edition 2024)); vaata [ametlikku paigaldusjuhendit](https://www.rust-lang.org/tools/install).
Kasuta täielikku hoidla klooni, mis sisaldab kõrvalasuvat Rusti serverit ja Microsofti
Foundry mudeli juurutust. Käivita käsud sellest kataloogist. Teenusepakkuja päringud
võivad olla tasulised.
Teenusepakkujale saadetakse kindel aritmeetiline viip ja tööriistade määratlused, samuti
tööriista tulemus, kui mudel valib tööriista. Kui muudad viipa, kasuta
mittetundlikke näiteid.

Klient kutsub juurutatud Microsoft Foundry mudelit Azure OpenAI
v1 lõpp-punkti kaudu.

> [!NOTE]
> Väärtus, mis antakse argumendina `model` on sinu Foundry juurutuse nimi, mitte tingimata
> aluseks oleva mudeli nimi.

## -0- Microsoft Foundry konfigureerimine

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

## -1- Näite koostamine

```bash
cargo build --locked
```

## -2- Näite käivitamine

```bash
cargo run --locked
```

Klient käivitab kalkulaatori MCP-serveri asukohast `01-first-server/solution/rust`
ise (kasutades `cargo run`), hangib selle tööriistade loendi ja palub juurutatud mudelil
liita kaks arvu. Kui mudel valib `add`, kuvab klient heakskiitmiseks kavandatud
nime ja argumendid. Sisesta `y` käivitamiseks
see; mis tahes muu vastus või käitamine interaktiivse terminalita keelab
kutse. Heakskiit ei tõesta, et tööriist oleks ohutu. Heakskiidu korral
saadab klient tulemuse mudelile tagasi ja kuvab lõpliku vastuse. Sõnastus ja mudeli käitumine võivad varieeruda. Väljund võib välja näha näiteks nii:
MCP-ühendus kasutab

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

ilma lähtestuskäepigistuseta. `server/discover` SDK lisab igale päringule versiooni ja kliendi võimekused.
-3- Testimine pilvemandaatideta

## Test kasutab mudeli lõpp-punkti kohalikku maketti ja päris Rusti MCP-serverit.

```bash
cargo test --locked
```

See kontrollib, et mudeli valitud tööriist keelatakse, kui sisend pole interaktiivne.
Heakskiidufunktsiooni testitakse samuti heakskiidetud, tagasilükatud ja tühjade vastustega.
See ei kutsu Azure'it ega nõua võtit. Reaalajas Foundry
käitamine nõuab sinu enda juurutust ja mandaate.
Mida õppisid

## Teisenda MCP tööriistade skeemid mudeli funktsioonimääratlusteks ja tagasta tööriistade tulemused mudelile.

Tõrkeotsing

## Kui server ei käivitu, kontrolli, kas täielik kloon sisaldab kõrvalasuvat Rusti

serverit. Teenusepakkuja tõrgete korral kontrolli lõpp-punkti, juurutust ja võtit
samas terminalis, võtit jagamata.
Kontrolli arusaamist

## Kas

võtab ühendust pilvemudeliga? Ei. See kasutab mudeli kohalikku maketti. `cargo test` Kokkuvõte

## Klient käivitab mudeli valitud tööriista ja tagastab tulemuse mudelile.

Järgmiseks

## Jätka

serveri kasutamisega VS Code'is. [serveri kasutamine VS Code'is](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->