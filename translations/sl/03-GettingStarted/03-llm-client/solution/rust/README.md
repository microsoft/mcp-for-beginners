# Zagon tega primera

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta primer uporablja uradni SDK za Rust `rmcp` 3.12.1.

Zaženite odjemalca, ki poveže model z lokalnim strežnikom kalkulatorja.

## Kaj se boste naučili

Modelu omogočite, da izbere orodje in vrne rezultat orodja za končni odgovor.

## Predpogoji

Uporabite Rust 1.100.1 (izdajo 2024); glejte [uradna navodila za namestitev](https://www.rust-lang.org/tools/install).
Uporabite celoten klon repozitorija, ki vsebuje sosednji strežnik Rust in uvedbo modela Microsoft
Foundry. Ukaze zaženite iz tega imenika. Zahteve ponudniku
so lahko plačljive.
Ponudniku se pošljeta fiksni aritmetični poziv in definicije orodij, prav tako
pa rezultat orodja, ko model izbere orodje. Če spremenite poziv, uporabite
nesenzitivne primere.

Odjemalec pokliče uvedeni model Microsoft Foundry prek končne točke Azure OpenAI
v1.

> [!NOTE]
> Vrednost, podana kot `model` je ime vaše uvedbe Foundry, ne nujno
> ime osnovnega modela.

## -0- Konfiguracija Microsoft Foundry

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

## -1- Izdelava primera

```bash
cargo build --locked
```

## -2- Zagon primera

```bash
cargo run --locked
```

Odjemalec zažene strežnik MCP za kalkulator iz `01-first-server/solution/rust`
samega (z `cargo run`), pridobi njegov seznam orodij in uvedeni model pozove, naj
sešteje dve števili. Če model izbere `add`, odjemalec za odobritev prikaže predlagano
ime in argumente. Za izvedbo vnesite `y` zaženi
; vsak drug odgovor ali zagon brez interaktivnega terminala zavrne
klic. Odobritev ne zagotavlja, da je orodje varno. Če odobritev podate, odjemalec
pošlje rezultat nazaj modelu in izpiše končni odgovor. Besedilo in vedenje modela
se lahko razlikujeta. Izhod je lahko podoben temu:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Povezava MCP uporablja `server/discover` brez začetne rokovanja.
SDK vsakemu zahtevku doda različico in zmožnosti odjemalca.

## -3- Preizkus brez poverilnic za oblak

```bash
cargo test --locked
```

Preizkus uporablja lokalni ponaredek končne točke modela in pravi strežnik MCP za Rust.
Preveri, da je orodje, ki ga izbere model, zavrnjeno, kadar vnos ni interaktiven.
Pomočnik za odobritev je preizkušen tudi z odobrenimi, zavrnjenimi in praznimi odgovori.
Ne pokliče Azure in ne zahteva ključa. Za zagon v Foundry v živo
potrebujete lastno uvedbo in poverilnice.

## Kaj ste se naučili

Pretvoriti sheme orodij MCP v definicije funkcij za model in vrniti rezultate orodij modelu.

## Odpravljanje težav

Če se strežnik ne zažene, preverite, ali celoten klon vključuje sosednji strežnik
za Rust. Pri napakah ponudnika v istem terminalu preverite končno točko, uvedbo in ključ,
ne da bi ključ delili.

## Preverite svoje razumevanje

Ali `cargo test` vzpostavi povezavo z modelom v oblaku? Ne. Uporablja lokalni ponaredek modela.

## Povzetek

Odjemalec zažene orodje, ki ga izbere model, in vrne rezultat modelu.

## Kaj sledi

Nadaljujte z [uporabo strežnika v VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->