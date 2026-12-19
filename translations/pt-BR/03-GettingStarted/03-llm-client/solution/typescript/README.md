# Executar este exemplo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este cliente usa um modelo de linguagem grande (LLM) de um provedor: ele lista as ferramentas do
servidor MCP, passa-as para o modelo e chama a ferramenta escolhida pelo modelo.

## O que você aprenderá

Passar definições de ferramentas MCP para um modelo e executar a ferramenta selecionada por ele.

## Pré-requisitos

Você precisa do [Node.js](https://nodejs.org/) 26.14.0 LTS e de uma implantação de modelo no
Microsoft Foundry (Azure OpenAI). Use uma versão LTS compatível do Node.js.
Execute os comandos abaixo neste diretório. As solicitações ao provedor podem gerar cobranças.

## -1- Instalar as dependências

```bash
npm ci
```

## -2- Configurar o Microsoft Foundry

Para uma verificação offline, execute `npm test`. Ele compila o exemplo, simula o endpoint do modelo
em localhost e testa a aprovação e a recusa não interativa. Isso
não verifica uma implantação ativa do Microsoft Foundry.

Implante um modelo ativo, como `gpt-5.1` no Microsoft Foundry e, em seguida, defina:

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

Substitua os espaços reservados pelos seus próprios valores. `AZURE_OPENAI_DEPLOYMENT` é
o nome da implantação, que pode ser diferente do nome do modelo. Não faça commit de chaves.
O provedor recebe o prompt e as descrições das ferramentas. Use exemplos não confidenciais
e confira as políticas de tratamento de dados do seu provedor.

## -3- Compilar o exemplo

```bash
npm run build
```

## -4- Executar o cliente

```sh
npm run client
```

O cliente inicia o servidor (`build/index.js`) pela entrada padrão e
saída (stdio) e encerra quando termina. Você deverá ver um resultado semelhante a:
Se o modelo selecionar uma ferramenta, confira o nome e os argumentos dela e digite `y` para
aprová-la. Uma recusa ou entrada não interativa resulta em falha segura. O modelo pode
responder sem selecionar uma ferramenta.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Este exemplo exibe o resultado da ferramenta; ele não envia esse resultado de volta ao
modelo para obter uma resposta final. Os registros incluem os argumentos e os resultados das ferramentas, então use
entradas não confidenciais e confira os registros antes de compartilhá-los.

## Solução de problemas

Se o cliente informar que `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_API_KEY` são obrigatórios, defina ambos no terminal em que você executa
o cliente. Se a implantação não for encontrada, confira o endpoint e
`AZURE_OPENAI_DEPLOYMENT` a implantação no Foundry.

## Verifique o que você aprendeu

O teste offline comprova que sua implantação do Foundry funciona? Não. Ele simula o
endpoint do modelo e não verifica a autorização na nuvem.

## Resumo

O modelo seleciona uma ferramenta e o cliente MCP a executa.

## Próximos passos

Continue com [usando um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->