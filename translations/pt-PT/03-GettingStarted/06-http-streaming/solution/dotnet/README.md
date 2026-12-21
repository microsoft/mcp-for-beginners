# Servidor Streamable HTTP do .NET

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o oficial C# SDK 2.4.1.

Execute um servidor de calculadora local através de Streamable HTTP.

## O que vai aprender

Descobrir e chamar a ferramenta de adição de um servidor HTTP.

## Pré-requisitos

Utilize o [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) e [Node.js 26.14.0 LTS](https://nodejs.org/) (para o Inspector 2.18.0).
Execute os comandos abaixo a partir deste diretório.
Consulte a [lição sobre Streamable HTTP](../../README.md).

O SDK serve pedidos sem estado com `server/discover`, metadados de versão e capacidades por pedido, e `resultType` campos. Os clientes HTTP atuais enviam `Mcp-Method` e, para chamadas de ferramentas, `Mcp-Name`; não existe negociação inicial nem sessão de protocolo.

## -1- Instalar as dependências

```bash
dotnet restore
```

## -2- Executar o exemplo

```bash
dotnet run
```

O servidor escuta em `127.0.0.1:3001` por predefinição e disponibiliza MCP através de Streamable
HTTP em `/mcp`. A lista de permissões predefinida de Host só permite nomes de loopback e
endereços. São aceites pedidos sem um `Origin` cabeçalho
`Origin` tem de corresponder exatamente ao esquema e à autoridade do pedido. Esta demonstração local
não tem autenticação. Adicione HTTPS e autorização e configure
`AllowedHosts` para o nome de anfitrião da sua implementação antes de o expor remotamente.

## -3- Testar o exemplo

Abra um terminal separado antes de executar o comando abaixo (para garantir que o servidor continua em execução).

Com o servidor em execução num terminal, abra outro terminal e execute o seguinte comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Isto deverá iniciar um servidor Web com uma interface visual que lhe permite testar o exemplo.

> Selecione **Streamable HTTP** como tipo de transporte e defina o URL como `http://127.0.0.1:3001/mcp`.

Depois de ligar ao servidor: 

- experimente listar as ferramentas e execute `add_numbers`, com os argumentos 2 e 4, deverá ver 6 no resultado.

> [!NOTE]
> O C# método chama-se `AddNumbers`; o SDK MCP C# publica-o em snake_case como `add_numbers`.

### Testar no modo CLI

Pode iniciá-lo diretamente no modo CLI executando o seguinte comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

A lista deverá incluir `add_numbers` com valores inteiros `a` e `b`. As respostas
completas também incluem `resultType`, `ttlMs`, e `cacheScope`.

Para invocar uma ferramenta, escreva:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

O resultado da ferramenta deverá conter `3`.

> [!TIP]
> Saiba mais sobre o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Teste de protocolo automatizado

A partir de um clone completo do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). O conjunto de testes verifica a descoberta, a listagem, `add_numbers`, os erros de versão não suportada, os cabeçalhos de metadados HTTP, a ausência de sessões de protocolo e a rejeição de origens não fidedignas, anfitriões não listados e fluxos GET autónomos.

Se o seu registo npm não tiver a versão fixada do Inspector, as
instruções de teste explicam como compilar a partir do código-fonte. Mantenha
`--protocol-era modern` para evitar a predefinição antiga da CLI.

## Resolução de problemas

Se o Inspector não conseguir ligar-se, verifique se o servidor está em execução na porta 3001 e
se selecionou Streamable HTTP com o ponto final indicado acima.

## Verifique o que aprendeu

Esta demonstração de loopback autentica os utilizadores? Não. Adicione autorização adequada
e controlos de implementação antes de a disponibilizar remotamente.

## Resumo

O servidor local processa chamadas à ferramenta de calculadora através de Streamable HTTP.

## O que se segue

Continue com o [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->