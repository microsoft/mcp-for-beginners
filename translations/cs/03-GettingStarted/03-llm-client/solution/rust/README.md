# Spuštění tohoto příkladu

Tato lekce se řídí specifikací [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento příklad používá oficiální Rust SDK verze `rmcp` 3.12.1.

Spusťte klienta, který propojí model s místním kalkulačním serverem.

## Co se naučíte

Umožníte modelu vybrat nástroj a použít jeho výsledek k vytvoření závěrečné odpovědi.

## Předpoklady

Použijte Rust 1.100.1 (edici 2024); viz [oficiální instalační příručka](https://www.rust-lang.org/tools/install).
Použijte úplný klon úložiště, který obsahuje sousední server Rust a nasazení modelu Microsoft
Foundry. Příkazy spouštějte z tohoto adresáře. Požadavky poskytovateli
mohou být zpoplatněny.
Poskytovateli se odesílá pevně daný aritmetický prompt a definice nástrojů, stejně jako
výsledek nástroje, pokud model nějaký vybere. Pokud prompt změníte, používejte
příklady bez citlivých údajů.

Klient volá nasazený model Microsoft Foundry prostřednictvím koncového bodu Azure OpenAI
v1.

> [!NOTE]
> Hodnota předaná jako `model` je název vašeho nasazení ve Foundry, nikoli nutně
> název základního modelu.

## -0- Konfigurace Microsoft Foundry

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

## -1- Sestavení příkladu

```bash
cargo build --locked
```

## -2- Spuštění příkladu

```bash
cargo run --locked
```

Klient spustí server kalkulačky MCP z `01-first-server/solution/rust`
samotného (pomocí `cargo run`)načte jeho seznam nástrojů a požádá nasazený model, aby
sečetl dvě čísla. Pokud model vybere `add`, klient zobrazí navržený
název a argumenty ke schválení. Zadejte `y` pro spuštění
; jakákoli jiná odpověď nebo spuštění bez interaktivního terminálu volání zamítne.
Schválení nezaručuje, že je nástroj bezpečný. Pokud klient volání schválí,
odešle výsledek zpět modelu a vypíše závěrečnou odpověď. Formulace i chování modelu
se mohou lišit. Výstup může vypadat například takto:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Připojení MCP používá `server/discover` bez inicializačního handshaku.
SDK připojuje ke každému požadavku verzi a možnosti klienta.

## -3- Testování bez cloudových přihlašovacích údajů

```bash
cargo test --locked
```

Test používá místní napodobeninu koncového bodu modelu a skutečný server MCP v Rustu.
Ověřuje, že se nástroj vybraný modelem zamítne, když vstup není interaktivní.
Testuje se také pomocná funkce pro schvalování s odpověďmi schváleno, zamítnuto a prázdnou odpovědí.
Nekontaktuje Azure ani nevyžaduje klíč. Spuštění v prostředí Foundry
vyžaduje vlastní nasazení a přihlašovací údaje.

## Co jste se naučili

Převeďte schémata nástrojů MCP na definice funkcí modelu a vraťte výsledky nástrojů modelu.

## Řešení potíží

Pokud se server nespustí, ověřte, že úplný klon obsahuje sousední server
v Rustu. V případě chyb poskytovatele ověřte koncový bod, nasazení a klíč ve
stejném terminálu, aniž byste klíč sdíleli.

## Ověřte si, co jste se naučili

Kontaktuje `cargo test` cloudový model? Ne. Používá místní napodobeninu modelu.

## Shrnutí

Klient spustí nástroj vybraný modelem a vrátí výsledek modelu.

## Co dál

Pokračujte [použitím serveru ve VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->