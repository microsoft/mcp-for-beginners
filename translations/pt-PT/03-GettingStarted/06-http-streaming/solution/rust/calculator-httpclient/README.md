# Cliente Rust para Streamable HTTP

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um cliente Rust com um servidor de calculadora local separado.

## O que vai aprender

Descobrir e invocar uma ferramenta MCP através de Streamable HTTP.

## Pré-requisitos

Utilize o SDK oficial de Rust `rmcp` 3.12.1 e um clone completo do repositório que contenha
o servidor irmão.
Utilize Rust 1.100.1 (edição 2024).
Consulte a [lição sobre Streamable HTTP](../../../README.md).

## -1- Executar o servidor Streamable HTTP

A partir deste diretório do cliente, abra um terminal e execute:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Mantenha o terminal do servidor aberto. Abra outro terminal neste diretório do cliente
para os passos seguintes.

## -2- Instalar as dependências e compilar o projeto

```bash
cargo build --locked
```

## -3- Executar o exemplo

```bash
cargo run --locked
```

O cliente lista a `add` ferramenta e comunica `Result: 5`. Os restantes detalhes de descoberta
dependem do servidor.

O ponto final predefinido é `http://127.0.0.1:8000/mcp`. Para escolher outro servidor local
, indique o respetivo URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

O cliente seleciona explicitamente o modo de descoberta. O SDK envia a versão do protocolo
e as capacidades do cliente em cada pedido `_meta`e os cabeçalhos padrão
`Mcp-Method` e `Mcp-Name` cabeçalhos. Não é utilizado qualquer handshake de inicialização nem ID de sessão
.

## -4- Testar o exemplo

```bash
cargo test --locked
```

O teste executa este cliente com um dispositivo de teste de loopback e verifica os metadados e cabeçalhos reais do
pedido, a descoberta, a listagem e a adição.

## O que aprendeu

Descobrir e invocar ferramentas através de Streamable HTTP sem estado.

## Resolução de problemas

Se o cliente não conseguir ligar-se, verifique se o servidor irmão está a ser executado no
URL fornecido ao cliente e se a porta não está ocupada por outro processo.

## Verifique a sua compreensão

O cliente HTTP inicia o servidor? Não. Inicie o servidor num terminal separado
antes de executar o cliente.

## Resumo

O cliente descobre e invoca ferramentas num servidor de calculadora através de HTTP.

## O que se segue

Continue com o [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->