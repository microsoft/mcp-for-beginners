# Executar este exemplo

Esta lição destina-se à [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este cliente utiliza um modelo de linguagem de grande dimensão (LLM) de um fornecedor: enumera as
ferramentas do servidor MCP, passa-as ao modelo e chama a ferramenta escolhida pelo modelo.

## O que vai aprender

Passar definições de ferramentas MCP a um modelo e executar a ferramenta que este selecionar.

## Pré-requisitos

Precisa de [Node.js](https://nodejs.org/) 26.14.0 LTS e de uma implementação de modelo no
Microsoft Foundry (Azure OpenAI). Utilize uma versão LTS suportada do Node.js.
Execute os comandos abaixo a partir deste diretório. Os pedidos ao fornecedor podem incorrer em custos.

## -1- Instalar as dependências

```bash
npm ci
```

## -2- Configurar o Microsoft Foundry

Para uma verificação offline, execute `npm test`. Compila o exemplo, simula o modelo
endpoint em localhost e testa a aprovação e a recusa em modo não interativo. Isto
não verifica uma implementação ativa do Microsoft Foundry.

Implemente um modelo ativo, como `gpt-5.1` no Microsoft Foundry e, em seguida, defina:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

No PowerShell, defina os mesmos valores com:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Substitua os marcadores de posição pelos seus próprios valores. `AZURE_OPENAI_DEPLOYMENT` é
o nome da implementação, que pode ser diferente do nome do modelo. Não submeta chaves para controlo de versões.
O fornecedor recebe o pedido e as descrições das ferramentas. Utilize exemplos
que não sejam sensíveis e consulte as políticas de tratamento de dados do seu fornecedor.

## -3- Compilar o exemplo

```bash
npm run build
```

## -4- Executar o cliente

```sh
npm run client
```

O cliente inicia o servidor (`build/index.js`) através da entrada padrão e
saída (stdio) e termina quando estiver concluído. Deverá ver um resultado semelhante a:
Se o modelo selecionar uma ferramenta, reveja o respetivo nome e argumentos e introduza `y` para
a aprovar. Uma recusa ou uma entrada não interativa resulta numa falha segura. O modelo pode
responder sem selecionar uma ferramenta.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Este exemplo apresenta o resultado da ferramenta; não o envia de volta ao
modelo para obter uma resposta final. Os registos incluem argumentos e resultados das ferramentas, por isso utilize
dados que não sejam sensíveis e reveja os registos antes de os partilhar.

## Resolução de problemas

Se o cliente indicar que `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_API_KEY` são necessários, defina ambos no terminal onde executa
o cliente. Se não for possível encontrar a implementação, verifique o endpoint e
`AZURE_OPENAI_DEPLOYMENT` em relação à implementação do Foundry.

## Verifique o que aprendeu

O teste offline comprova que a implementação do Foundry funciona? Não. Simula o
endpoint do modelo e não verifica a autorização na cloud.

## Resumo

O modelo seleciona uma ferramenta e o cliente MCP executa-a.

## O que se segue

Continue com [a utilização de um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->