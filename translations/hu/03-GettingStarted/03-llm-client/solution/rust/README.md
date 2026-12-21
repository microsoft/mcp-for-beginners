# A példa futtatása

Ez a lecke az [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a példa a hivatalos Rust SDK-t használja `rmcp` 3.12.1.

Futtasson egy ügyfelet, amely egy modellt egy helyi számológépkiszolgálóhoz csatlakoztat.

## Amit megtanul

Lehetővé teszi, hogy a modell kiválasszon egy eszközt, majd a végső válaszhoz visszaadja az eszköz eredményét.

## Előfeltételek

Használja a Rust 1.100.1-es verzióját (2024-es kiadás); lásd a [hivatalos telepítési útmutatót](https://www.rust-lang.org/tools/install).
Használjon teljes tárházklónt, amely tartalmazza a szomszédos Rust-kiszolgálót és egy Microsoft
Foundry-modelltelepítést. A parancsokat ebből a könyvtárból futtassa. A szolgáltatóhoz intézett kérések
költségekkel járhatnak.
A rögzített számtani promptot és az eszközdefiníciókat elküldi a szolgáltatónak, ahogyan
az eszköz eredményét is, amikor a modell eszközt választ. Ha módosítja a promptot, használjon nem érzékeny példákat
ha módosítja a promptot.

Az ügyfél egy telepített Microsoft Foundry-modellt hív meg az Azure OpenAI
v1 végponton keresztül.

> [!NOTE]
> A következőként átadott érték `model` az Ön Foundry-telepítésének neve, nem feltétlenül
> az alapul szolgáló modell neve.

## -0- A Microsoft Foundry konfigurálása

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

## -1- A példa összeállítása

```bash
cargo build --locked
```

## -2- A példa futtatása

```bash
cargo run --locked
```

Az ügyfél a számológép MCP-kiszolgálót innen indítja el: `01-first-server/solution/rust`
könyvtárából indítja el (a `cargo run`)), lekéri az eszközlistáját, majd arra kéri a telepített modellt, hogy
adjon össze két számot. Ha a modell kiválasztja a(z) `add`, az ügyfél megjeleníti a javasolt
nevet és argumentumokat jóváhagyásra. Írja be `y` a futtatásához
azt; minden más válasz vagy interaktív terminál nélküli futtatás megtagadja a hívást.
A jóváhagyás nem bizonyítja, hogy egy eszköz biztonságos. Jóváhagyás esetén az ügyfél
visszaküldi az eredményt a modellnek, és kiírja a végső választ. A megfogalmazás és a modell viselkedése
változhat. A kimenet például így nézhet ki:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Az MCP-kapcsolat a `server/discover` protokollt használja inicializálási kézfogás nélkül.
Az SDK minden kéréshez verziót és ügyfélképességeket csatol.

## -3- Tesztelés felhőbeli hitelesítő adatok nélkül

```bash
cargo test --locked
```

A teszt a modellvégpont helyi helyettesítőjét és a valódi Rust MCP-kiszolgálót használja.
Ellenőrzi, hogy a modell által kiválasztott eszköz hívása megtagadásra kerül, ha a bemenet nem interaktív.
A jóváhagyási segédprogramot jóváhagyó, elutasító és üres válaszokkal is teszteli.
Nem hívja meg az Azure-t, és nem igényel kulcsot. Egy éles Foundry-futtatáshoz
saját telepítésre és hitelesítő adatokra van szükség.

## Amit megtanult

Az MCP-eszközsémákat modell-függvénydefiníciókká alakítja, majd visszaadja az eszközök eredményeit a modellnek.

## Hibaelhárítás

Ha a kiszolgáló nem indul el, ellenőrizze, hogy a teljes klón tartalmazza-e a szomszédos Rust-kiszolgálót.
Szolgáltatói hibák esetén ellenőrizze a végpontot, a telepítést és a kulcsot ugyanabban a
terminálban, anélkül, hogy megosztaná a kulcsot.

## Ellenőrizze, hogy megértette-e

Kapcsolatba lép-e `cargo test` a felhőmodellel? Nem. Helyi modellhelyettesítőt használ.

## Összefoglalás

Az ügyfél futtatja a modell által kiválasztott eszközt, majd visszaküldi az eredményt a modellnek.

## Mi következik?

Folytassa a következővel: [kiszolgáló használata a VS Code-ban](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->