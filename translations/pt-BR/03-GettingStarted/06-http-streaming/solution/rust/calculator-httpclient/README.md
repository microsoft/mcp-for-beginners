# Cliente Rust de HTTP Streamable

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um cliente Rust em relação a um servidor de calculadora local separado.

## O que você aprenderá

Descubra e chame uma ferramenta MCP por HTTP Streamable.

## Pré-requisitos

Use o SDK oficial de Rust `rmcp` 3.12.1 e um clone completo do repositório que contenha
o servidor irmão.
Use Rust 1.100.1 (edição 2024).
Consulte a [lição sobre HTTP Streamable](../../../README.md).

## -1- Executar o servidor HTTP Streamable

Neste diretório do cliente, abra um terminal e execute:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Mantenha o terminal do servidor aberto. Abra outro terminal neste diretório do cliente
para as próximas etapas.

## -2- Instalar as dependências e compilar o projeto

```bash
cargo build --locked
```

## -3- Executar o exemplo

```bash
cargo run --locked
```

O cliente lista a `add` ferramenta e informa `Result: 5`. Outros detalhes de descoberta
dependem do servidor.

O endpoint padrão é `http://127.0.0.1:8000/mcp`. Para escolher outro servidor local,
passe a URL dele: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

O cliente seleciona explicitamente o modo de descoberta. O SDK envia a versão do protocolo
e os recursos do cliente em cada solicitação `_meta`, além do padrão
`Mcp-Method` e `Mcp-Name` cabeçalhos. Nenhum handshake de inicialização nem ID de sessão
é usado.

## -4- Testar o exemplo

```bash
cargo test --locked
```

O teste executa este cliente em uma fixture de loopback e verifica os metadados e cabeçalhos reais da solicitação,
a descoberta, a listagem e a adição.

## O que você aprendeu

Descubra e chame ferramentas por HTTP Streamable sem estado.

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor irmão está em execução na
URL fornecida ao cliente e se a porta não está ocupada por outro processo.

## Verifique sua compreensão

O cliente HTTP inicia o servidor? Não. Inicie o servidor em um terminal separado
antes de executar o cliente.

## Resumo

O cliente descobre e chama um servidor de calculadora por HTTP.

## Próximos passos

Continue com o [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->