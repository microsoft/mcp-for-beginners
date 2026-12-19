# Servidor Rust de HTTP Streamable

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local de calculadora em Rust por Streamable HTTP.

## O que você vai aprender

Disponibilize e teste uma ferramenta de adição por HTTP.

## Pré-requisitos

Use o SDK oficial do Rust `rmcp` 3.12.1 e Node.js para o Inspector.
Use Rust 1.100.1 (edição 2024).
Execute os comandos abaixo neste diretório.
Consulte a [lição sobre Streamable HTTP](../../../README.md).

## -1- Instale as dependências e compile o projeto

```bash
cargo build --locked
```

## -2- Execute o exemplo

```bash
cargo run --locked
```

O servidor escuta em `http://127.0.0.1:8000` e disponibiliza o MCP por Streamable HTTP
em `/mcp`. Prepare a CLI do Inspector 2.18.0 compilada a partir do código-fonte, conforme descrito nas
[instruções do primeiro servidor](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
e teste-a no modo de protocolo moderno:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

A chamada da ferramenta retorna texto `6` com `isError: false`. No PowerShell, use
`$env:INSPECTOR_CLI` no lugar de `"$INSPECTOR_CLI"` e substitua cada
`\` por uma crase.

Este é um exemplo local, sem autenticação, para aprendizado — não uma implantação de produção.
Ele se vincula apenas ao loopback e verifica o cabeçalho `Host` . As solicitações do navegador com um cabeçalho
`Origin` são rejeitadas; clientes de linha de comando sem `Origin` são permitidos.

Cada solicitação carrega seu próprio contexto de protocolo em `_meta` e o cabeçalho padrão
`Mcp-Method` cabeçalho (`Mcp-Name` para chamadas de ferramentas). O servidor usa respostas sem estado, não um handshake de inicialização, IDs de sessão ou um fluxo de eventos GET.
respostas sem estado, não um handshake de inicialização, IDs de sessão ou um fluxo de eventos GET.

## -3- Teste o exemplo

```bash
cargo test --locked
```

Os testes se vinculam a uma porta de loopback não utilizada e exercitam a descoberta, a listagem e a adição
com o cliente oficial Rust e solicitações HTTP brutas. Eles verificam os tipos de resultado,
as dicas de cache da listagem, as versões não compatíveis, as origens e os hosts de navegador rejeitados,
e a ausência de um ID de sessão e de um endpoint GET.

## O que você aprendeu

Disponibilize uma ferramenta de calculadora por Streamable HTTP sem estado, com contexto por solicitação.

## Solução de problemas

Se o Inspector não conseguir se conectar, verifique se o servidor está em execução na porta 8000 e
se nenhum outro processo está usando a porta.

## Verifique o que você aprendeu

O servidor de loopback é uma implantação de produção? Não. Ele não autentica
os chamadores e destina-se ao aprendizado local.

## Resumo

O servidor expõe uma ferramenta local de adição, sem autenticação, por HTTP.

## Próximos passos

Continue com o [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->