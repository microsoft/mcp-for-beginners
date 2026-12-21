# Exemplo de calculadora em Rust

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo opcional acompanha [o seu primeiro servidor](../../01-first-server/README.md)
e utiliza o SDK oficial para Rust `rmcp` 3.12.1.

Utilize Rust 1.100.1 (edição 2024).

## O que vai aprender

Execute uma calculadora local e identifique como esta indica uma divisão inválida.

## Pré-requisitos

Reveja a lição do primeiro servidor acima e utilize Rust 1.100.1. O Inspector também
requer Node.js.

Eis a parte da calculadora de [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

A partir de `03-GettingStarted/samples/rust`, execute:

```bash
cargo build --locked
```

## Executar

```bash
cargo run --locked
```

O servidor aguarda um cliente em stdin e reserva stdout para as mensagens do protocolo.
Stdio é a ligação através da entrada e saída padrão utilizada pelo cliente.
Os clientes incluem a versão do protocolo e as capacidades do cliente em cada pedido,
pelo que não é necessário um handshake de inicialização. Um cliente pode chamar `server/discover`
primeiro para saber o que o servidor suporta, ou enviar um pedido normal, como
`tools/list` em primeiro lugar; ambas as opções são válidas.

## Testar

```bash
cargo test --locked
```

Os testes abrangem operações aritméticas, divisão por zero e um cliente do SDK oficial que
descobre o servidor, lista as ferramentas por uma ordem determinística e chama todas as ferramentas.
A divisão por zero é um erro da ferramenta (`isError: true`), não um resultado de texto bem-sucedido.

Prepare a CLI do Inspector 2.18.0 compilada a partir do código-fonte, seguindo as
[instruções do primeiro servidor](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Para inspecionar uma chamada de ferramenta, execute no modo de protocolo moderno:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

No PowerShell, utilize `$env:INSPECTOR_CLI` em vez de `"$INSPECTOR_CLI"` e
substitua o `\` final por um acento grave.
O resultado da adição deve conter `5`.

## O que aprendeu

Exponha várias ferramentas tipadas através de stdio e comunique explicitamente os erros de cálculo.

## Verifique se compreendeu

O que acontece quando o divisor é zero? A ferramenta devolve um resultado de erro.

## Resolução de problemas

Se o servidor não for compilado, verifique se Rust e Cargo estão instalados e se
executou o comando de compilação neste diretório.

## Resumo

O servidor local disponibiliza ferramentas aritméticas e rejeita a divisão por zero.

## O que se segue

Continue com [o seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->