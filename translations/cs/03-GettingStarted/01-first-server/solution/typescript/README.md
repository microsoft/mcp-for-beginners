# Spuštění tohoto ukázkového příkladu

Tato lekce odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Co se naučíte

Spustit server a prohlédnout si jeho nástroj, prostředek a výzvu.

## Požadavky

Potřebujete [Node.js](https://nodejs.org/) 26.14.0 LTS, který obsahuje `npm` a `npx`. Použijte podporovanou verzi LTS.
Tento ukázkový příklad doprovází [váš první server](../../README.md). Poskytuje
nástroj pro sčítání, prostředek s pozdravem a výzvu pro kontrolu kódu. Spusťte příkazy
níže z tohoto adresáře.

## Koncepty

Nástroj provádí akci, prostředek poskytuje data a výzva nabízí
znovupoužitelnou zprávu. Stdio přenáší zprávy MCP přes standardní
vstup a výstup procesu.

## -1- Instalace závislostí

```bash
npm ci
```

## -2- Sestavení ukázkového příkladu

```bash
npm run build
```

Tím se zkompiluje `src/index.ts` do `build/index.js`.

## -3- Spuštění ukázkového příkladu

```bash
npm start
```

Server používá přenos stdio, takže nic nevypisuje a čeká na klienta na standardním vstupu. Stisknutím klávesy `Ctrl+C` jej zastavíte.

## -4- Otestování ukázkového příkladu

Server z kroku 3 nemusíte nechávat spuštěný: Inspector spustí vlastní kopii serveru. Spusťte následující příkaz:

```bash
npm run inspector
```

Tím by se měl spustit webový server s vizuálním rozhraním, které vám umožní ukázkový příklad otestovat.

Po připojení serveru:

- zkuste zobrazit seznam nástrojů a spusťte `add`, s argumenty 2 a 4 by se měl ve výsledku zobrazit výsledek 6.
- přejděte do sekcí Resources a Resource templates a vyberte `greeting`, zadejte jméno a měl by se zobrazit pozdrav s tímto jménem.
- přejděte do sekce Prompts a vyberte `review-code`, zadejte nějaký kód a měla by se zobrazit výzva k jeho kontrole.

### Testování v režimu CLI

Inspector, který jste spustili, je aplikace Node.js. Můžete ho spustit také v režimu CLI zadáním následujícího příkazu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Tím se vypíší nástroje serveru. Výstup obsahuje nástroj `add` s číselnými vstupy
`a` a `b` , podobně jako v následujícím příkladu; mohou se zobrazit i další metadata:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Nástroj vyvoláte zadáním:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Vrácený text obsahuje `3`, podobně jako v následujícím příkladu; mohou se zobrazit
i další metadata:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Pozdravový prostředek přečtete zadáním:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Vrácený obsah zahrnuje pozdrav, podobně jako v následujícím příkladu; mohou se zobrazit i další
metadata:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Další informace o nástroji [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Řešení problémů

Pokud váš registr npm nemůže najít Inspector 2.18.0, použijte
[pokyny k sestavení ze zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a sestavte místo toho jeho CLI. CLI sestavené ze zdrojového kódu je oddělené od webového rozhraní.

## Ověřte si, co jste se naučili

Musí server z kroku 3 zůstat spuštěný, aby Inspector fungoval? Ne. Inspector
spustí vlastní server.

## Shrnutí

Server zpřístupňuje prostřednictvím stdio nástroj, šablonu prostředku a výzvu.

## Co dál

Pokračujte lekcí [první klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->