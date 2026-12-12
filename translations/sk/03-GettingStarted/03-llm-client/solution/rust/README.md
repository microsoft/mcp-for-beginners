# Spustenie tejto ukážky

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto ukážka používa oficiálnu súpravu SDK pre Rust `rmcp` 3.12.1.

Spustite klienta, ktorý prepája model s lokálnym kalkulačným serverom.

## Čo sa naučíte

Umožniť modelu vybrať nástroj a vrátiť výsledok nástroja ako konečnú odpoveď.

## Požiadavky

Použite Rust 1.100.1 (edícia 2024); pozrite si [oficiálnu príručku na inštaláciu](https://www.rust-lang.org/tools/install).
Použite úplnú kópiu repozitára, ktorá obsahuje aj susedný server v jazyku Rust a nasadenie modelu v službe Microsoft
Foundry. Príkazy spúšťajte z tohto adresára. Požiadavky poskytovateľa
môžu byť spoplatnené.
Poskytovateľovi sa odosiela pevne daná aritmetická výzva a definície nástrojov, rovnako
ako výsledok nástroja, keď model vyberie nástroj. Ak výzvu zmeníte, používajte
príklady bez citlivých údajov.

Klient volá nasadený model Microsoft Foundry prostredníctvom koncového bodu Azure OpenAI
v1.

> [!NOTE]
> Hodnota odovzdaná ako `model` je názov vášho nasadenia Foundry, nie nevyhnutne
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

Klient spustí kalkulačný server MCP zo `01-first-server/solution/rust`
samotného (pomocou `cargo run`), načíta jeho zoznam nástrojov a požiada nasadený model, aby
sčítal dve čísla. Ak model vyberie `add`, klient zobrazí navrhovaný
názov a argumenty na schválenie. Ak ich chcete spustiť, zadajte `y` na spustenie
; akákoľvek iná odpoveď alebo spustenie bez interaktívneho terminálu hovor
zamietne. Schválenie neznamená, že je nástroj bezpečný. Ak klient hovor schváli,
odošle výsledok späť modelu a vypíše konečnú odpoveď. Formulácia aj správanie modelu
sa môžu líšiť. Výstup môže vyzerať napríklad takto:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Pripojenie MCP používa `server/discover` bez inicializačného handshake.
Súprava SDK pripája ku každej požiadavke informácie o verzii a možnostiach klienta.

## -3- Testovanie bez cloudových poverení

```bash
cargo test --locked
```

Test používa lokálnu napodobeninu koncového bodu modelu a skutočný server MCP v jazyku Rust.
Overuje, že volanie nástroja vybraného modelom sa zamietne, ak vstup nie je interaktívny.
Pomocná funkcia na schvaľovanie sa testuje aj so schválenými, zamietnutými a prázdnymi odpoveďami.
Test nevolá Azure ani nevyžaduje kľúč. Spustenie naživo v službe Foundry
vyžaduje vaše vlastné nasadenie a poverenia.

## Čo ste sa naučili

Preveďte schémy nástrojov MCP na definície funkcií modelu a vráťte výsledky nástrojov modelu.

## Riešenie problémov

Ak sa server nespustí, skontrolujte, či úplná kópia repozitára obsahuje aj susedný server
v jazyku Rust. V prípade chýb poskytovateľa skontrolujte koncový bod, nasadenie a kľúč v
tom istom termináli bez toho, aby ste kľúč niekomu prezradili.

## Overte si porozumenie

Kontaktuje `cargo test` cloudový model? Nie. Používa lokálnu napodobeninu modelu.

## Zhrnutie

Klient spustí nástroj vybraný modelom a vráti výsledok modelu.

## Čo ďalej

Pokračujte lekciou [o použití servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->