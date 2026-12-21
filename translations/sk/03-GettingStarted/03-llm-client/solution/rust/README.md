# Spustenie tejto ukážky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto ukážka používa oficiálny Rust SDK `rmcp` 3.12.1.

Spustite klienta, ktorý pripája model k lokálnemu serveru kalkulačky.

## Čo sa naučíte

Umožniť modelu vybrať nástroj a vrátiť jeho výsledok ako záverečnú odpoveď.

## Predpoklady

Používajte Rust 1.100.1 (edícia 2024); pozrite si [oficiálnu príručku na inštaláciu](https://www.rust-lang.org/tools/install).
Použite úplnú kópiu repozitára obsahujúcu súvisiaci server Rust a nasadenie modelu Microsoft
Foundry. Príkazy spúšťajte z tohto adresára. Požiadavky poskytovateľovi
môžu byť spoplatnené.
Pevne daná aritmetická výzva a definície nástrojov sa odosielajú poskytovateľovi, rovnako ako
výsledok nástroja, keď model vyberie nástroj. Ak zmeníte výzvu, používajte
príklady, ktoré neobsahujú citlivé údaje.

Klient volá nasadený model Microsoft Foundry cez koncový bod Azure OpenAI
v1.

> [!NOTE]
> Hodnota zadaná ako `model` je názov vášho nasadenia Foundry, nie nevyhnutne
> názov podkladového modelu.

## -0- Konfigurácia Microsoft Foundry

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

## -1- Zostavenie ukážky

```bash
cargo build --locked
```

## -2- Spustenie ukážky

```bash
cargo run --locked
```

Klient spustí server kalkulačky MCP z `01-first-server/solution/rust`
samotného (pomocou `cargo run`), získa zoznam jeho nástrojov a požiada nasadený model, aby
sčítal dve čísla. Ak model vyberie `add`, klient zobrazí navrhovaný
názov a argumenty na schválenie. Zadaním `y` spustíte
ho; každá iná odpoveď alebo spustenie bez interaktívneho terminálu toto
volanie zamietne. Schválenie nepotvrdzuje, že je nástroj bezpečný. Ak ho klient schváli,
odošle výsledok späť modelu a vypíše záverečnú odpoveď. Formulácia aj správanie modelu
sa môžu líšiť. Výstup môže vyzerať napríklad takto:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Pripojenie MCP používa `server/discover` bez úvodnej výmeny správ pri inicializácii.
SDK ku každej požiadavke pripája verziu a schopnosti klienta.

## -3- Testovanie bez cloudových poverení

```bash
cargo test --locked
```

Test používa lokálnu napodobeninu koncového bodu modelu a skutočný server MCP v Rust.
Overuje, že sa nástroj vybraný modelom zamietne, keď vstup nie je interaktívny.
Pomocná funkcia na schválenie sa testuje aj s kladnými, zamietavými a prázdnymi odpoveďami.
Test nevolá Azure a nevyžaduje kľúč. Spustenie modelu Foundry naživo
vyžaduje vaše vlastné nasadenie a poverenia.

## Čo ste sa naučili

Prevádzať schémy nástrojov MCP na definície funkcií modelu a vracať výsledky nástrojov modelu.

## Riešenie problémov

Ak sa server nedá spustiť, skontrolujte, či úplná kópia repozitára obsahuje súvisiaci server Rust.
Pri chybách poskytovateľa skontrolujte koncový bod, nasadenie a kľúč v
tom istom termináli bez toho, aby ste kľúč niekomu poskytli.

## Overte si, či ste porozumeli

Kontaktuje `cargo test` cloudový model? Nie. Používa lokálnu napodobeninu modelu.

## Zhrnutie

Klient spustí nástroj vybraný modelom a vráti výsledok modelu.

## Čo ďalej

Pokračujte [použitím servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->