# Servidor .NET Streamable HTTP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o oficial C# SDK 2.4.1.

Execute um servidor de calculadora local por Streamable HTTP.

## O que você vai aprender

Descobrir e chamar a ferramenta de adição de um servidor HTTP.

## Pré-requisitos

Use o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) e o [Node.js 26.14.0 LTS](https://nodejs.org/) (para o Inspector 2.18.0).
Execute os comandos abaixo neste diretório.
Consulte a [lição sobre Streamable HTTP](../../README.md).

O SDK atende solicitações sem estado com `server/discover`, metadados de versão e recursos por solicitação e `resultType` campos. Os clientes HTTP atuais enviam `Mcp-Method` e, para chamadas de ferramentas, `Mcp-Name`; não há handshake de inicialização nem sessão de protocolo.

## -1- Instalar as dependências

```bash
dotnet restore
```

## -2- Executar o exemplo

```bash
dotnet run
```

Por padrão, o servidor se vincula a `127.0.0.1:3001` e disponibiliza o MCP por Streamable
HTTP em `/mcp`. A lista de permissões de Host padrão permite apenas nomes de loopback e
endereços. Solicitações sem um cabeçalho `Origin` são aceitas; um cabeçalho fornecido
`Origin` deve corresponder exatamente ao esquema e à autoridade da solicitação. Esta
demonstração local não tem autenticação. Adicione HTTPS e autorização e configure
`AllowedHosts` para o nome do host da sua implantação antes de expô-la remotamente.

## -3- Testar o exemplo

Abra um terminal separado antes de executar o comando abaixo (para garantir que o servidor ainda esteja em execução).

Com o servidor em execução em um terminal, abra outro terminal e execute o seguinte comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Isso deve iniciar um servidor Web com uma interface visual que permite testar o exemplo.

> Selecione **Streamable HTTP** como tipo de transporte e defina a URL como `http://127.0.0.1:3001/mcp`.

Depois que o servidor estiver conectado: 

- tente listar as ferramentas e executar `add_numbers`, com os argumentos 2 e 4; você deverá ver 6 no resultado.

> [!NOTE]
> O método C# é chamado `AddNumbers`; o SDK C# o publica em snake_case como `add_numbers`.

### Testar no modo CLI

Você pode iniciá-lo diretamente no modo CLI executando o seguinte comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

A lista deve incluir `add_numbers` com entradas inteiras `a` e `b`. As respostas completas
também incluem `resultType`, `ttlMs`, e `cacheScope`.

Para invocar uma ferramenta, digite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

O resultado da ferramenta deve conter `3`.

> [!TIP]
> Leia mais sobre o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Teste automatizado do protocolo

Em um clone completo do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). A suíte verifica a descoberta, a listagem, `add_numbers`, erros de versão não suportada, cabeçalhos de metadados HTTP, ausência de sessões de protocolo e rejeição de origens não confiáveis, hosts não listados e fluxos GET independentes.

Se o registro npm não tiver a versão fixada do Inspector, as
instruções de teste vinculadas explicam como compilá-lo a partir do código-fonte. Mantenha
`--protocol-era modern` para evitar o padrão legado da CLI.

## Solução de problemas

Se o Inspector não conseguir se conectar, verifique se o servidor está em execução na porta 3001 e
se você selecionou Streamable HTTP com o endpoint mostrado acima.

## Verifique o que você aprendeu

Esta demonstração de loopback autentica os chamadores? Não. Adicione autorização adequada
e controles de implantação antes de disponibilizá-la remotamente.

## Resumo

O servidor local processa chamadas da ferramenta de calculadora por Streamable HTTP.

## Próximos passos

Continue com o [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->