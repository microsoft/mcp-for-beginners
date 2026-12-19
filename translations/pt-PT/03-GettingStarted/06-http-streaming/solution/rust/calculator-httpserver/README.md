# Servidor Rust de HTTP Streamable

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local de calculadora Rust através de HTTP Streamable.

## O que irá aprender

Disponibilizar e testar uma ferramenta de adição por HTTP.

## Pré-requisitos

Utilize o SDK oficial de Rust `rmcp` 3.12.1 e Node.js para o Inspector.
Utilize Rust 1.100.1 (edição 2024).
Execute os comandos abaixo a partir deste diretório.
Consulte a [lição sobre HTTP Streamable](../../../README.md).

## -1- Instale as dependências e compile o projeto

```bash
cargo build --locked
```

## -2- Execute o exemplo

```bash
cargo run --locked
```

O servidor escuta em `http://127.0.0.1:8000` e disponibiliza o MCP através de HTTP Streamable
em `/mcp`. Prepare a CLI do Inspector 2.18.0 compilada a partir do código-fonte, conforme descrito nas
[primeiras instruções do servidor](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
e teste-a no modo de protocolo moderno:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

A chamada à ferramenta devolve texto `6` com `isError: false`. No PowerShell, utilize
`$env:INSPECTOR_CLI` em vez de `"$INSPECTOR_CLI"` e substitua cada
`\` final por uma crase.

Este é um exemplo local de aprendizagem, sem autenticação, e não uma implementação de produção.
Está associado apenas à interface de loopback e verifica o `Host` Os pedidos do navegador com um
`Origin` são rejeitados; os clientes de linha de comandos sem `Origin` são permitidos.

Cada pedido transporta o seu próprio contexto de protocolo em `_meta` e o cabeçalho padrão
`Mcp-Method` cabeçalho (`Mcp-Name` para chamadas de ferramentas). O servidor utiliza
respostas sem estado, não um handshake de inicialização, IDs de sessão ou um fluxo de eventos GET.

## -3- Teste o exemplo

```bash
cargo test --locked
```

Os testes utilizam uma porta de loopback não ocupada e testam a descoberta, a listagem e a adição
com o cliente oficial de Rust e pedidos HTTP diretos. Verificam os tipos de resultados,
as indicações de cache da listagem, as versões não suportadas, as origens e os anfitriões de navegador rejeitados,
bem como a ausência de um ID de sessão e de um endpoint GET.

## O que aprendeu

Disponibilize uma ferramenta de calculadora através de HTTP Streamable sem estado, com contexto por pedido.

## Resolução de problemas

Se o Inspector não conseguir ligar-se, confirme que o servidor está em execução na porta 8000 e
que nenhum outro processo está a utilizar a porta.

## Verifique a sua compreensão

O servidor de loopback é uma implementação de produção? Não. Não autentica
os clientes e destina-se à aprendizagem local.

## Resumo

O servidor disponibiliza uma ferramenta local de adição, sem autenticação, através de HTTP.

## Próximos passos

Continue com [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->