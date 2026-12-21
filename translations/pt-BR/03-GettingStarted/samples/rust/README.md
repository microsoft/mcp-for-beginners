# Exemplo de calculadora em Rust

Esta lição tem como alvo [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo opcional acompanha [seu primeiro servidor](../../01-first-server/README.md)
e usa o SDK oficial do Rust `rmcp` 3.12.1.

Use Rust 1.100.1 (edição 2024).

## O que você vai aprender

Execute uma calculadora local e identifique como ela informa uma divisão inválida.

## Pré-requisitos

Revise a lição sobre o primeiro servidor acima e use Rust 1.100.1. O Inspector também
requer Node.js.

Aqui está a parte da calculadora de [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Instalar

Em `03-GettingStarted/samples/rust`execute:

```bash
cargo build --locked
```

## Executar

```bash
cargo run --locked
```

O servidor aguarda um cliente em stdin e mantém stdout reservado para mensagens do protocolo.
Stdio é a conexão de entrada e saída padrão usada pelo cliente.
Os clientes incluem a versão do protocolo e os recursos do cliente em cada solicitação,
portanto, não é necessário um handshake de inicialização. Um cliente pode chamar `server/discover`
primeiro para descobrir o que o servidor oferece, ou enviar uma solicitação comum, como
`tools/list` primeiro; ambos são válidos.

## Testar

```bash
cargo test --locked
```

Os testes abrangem operações aritméticas, divisão por zero e um cliente oficial do SDK que
descobre o servidor, lista as ferramentas em ordem determinística e chama cada ferramenta.
Divisão por zero é um erro da ferramenta (`isError: true`), não um resultado de texto bem-sucedido.

Prepare a CLI do Inspector 2.18.0 compilada a partir do código-fonte usando as
[instruções do primeiro servidor](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Para inspecionar uma chamada de ferramenta, execute no modo de protocolo moderno:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

No PowerShell, use `$env:INSPECTOR_CLI` no lugar de `"$INSPECTOR_CLI"` e
substitua o `\` final por uma crase.
O resultado da adição deve conter `5`.

## O que você aprendeu

Exponha várias ferramentas tipadas por stdio e informe explicitamente os erros de cálculo.

## Verifique sua compreensão

O que acontece quando o divisor é zero? A ferramenta retorna um resultado de erro.

## Solução de problemas

Se o servidor não compilar, verifique se Rust e Cargo estão instalados e se
você executou o comando de compilação neste diretório.

## Resumo

O servidor local expõe ferramentas aritméticas e rejeita a divisão por zero.

## Próximos passos

Continue com [seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->