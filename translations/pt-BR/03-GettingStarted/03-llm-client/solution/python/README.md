# Conecte um modelo às ferramentas MCP

Esta lição tem como alvo [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conecte um modelo a uma calculadora MCP local por meio de um cliente Python.

## O que você aprenderá

Deixe o modelo selecionar uma ferramenta e retornar o resultado para uma resposta final.

## Pré-requisitos

Use CPython **3.13.17**, **mcp==2.3.0**, e **openai==3.44.0**.
Você precisa de um provedor compatível com OpenAI e de um modelo configurado.
Consulte o [exemplo de cliente Python](../../../02-client/solution/python/README.md)
para descoberta e comunicação via stdio (entrada e saída padrão).

## Configuração e execução

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

No macOS ou Linux, use `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. A etapa de cópia preserva um arquivo
`.env` arquivo.
Preencha `OPENAI_BASE_URL`, `OPENAI_API_KEY`, e `OPENAI_MODEL` em `.env`.
Use um endpoint compatível com OpenAI, como o do seu recurso do Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, e o nome do modelo implantado.
Nunca envie para o controle de versão `.env` nem envie a credencial do provedor para o servidor MCP.
Mantenha o arquivo privado; as solicitações ao provedor podem gerar cobranças.
O provedor recebe o prompt, as descrições das ferramentas e os resultados das ferramentas. Use
exemplos não confidenciais e consulte as políticas de tratamento de dados do seu provedor.

```powershell
python client.py
```

Confira o nome e os argumentos propostos para a ferramenta e, em seguida, digite `y` para aprovar a
chamada. Uma recusa ou uma entrada não interativa faz a operação falhar por segurança, sem chamar a
ferramenta. O cliente imprime a resposta final do modelo em `Add 2 to 20`. O resultado correto
da operação aritmética é `22`, mas a formulação e o comportamento do modelo podem variar.

O cliente inicia `server.py` via stdio, descobre explicitamente o
servidor moderno, anuncia os esquemas de ferramentas ao modelo, solicita aprovação antes de executar a ferramenta MCP selecionada
e retorna o resultado da ferramenta ao provedor para uma resposta final.
Nomes de ferramentas desconhecidos e argumentos JSON malformados geram erros explícitos.

## Solução de problemas

Se uma `OPENAI_` variável obrigatória estiver ausente, verifique se `.env` está neste
diretório e contém o endpoint, a chave de API e o nome do modelo implantado. Se
o provedor rejeitar uma solicitação, confira esses valores e a
disponibilidade da implantação sem compartilhar sua chave.

## O que você aprende e verifica

O modelo seleciona a ferramenta; o cliente MCP a executa. Um esquema de ferramenta descreve
seus parâmetros de entrada. Manter a chamada de ferramenta original do assistente e seu
`tool_call_id` (identificador que vincula um resultado à chamada) na conversa com o provedor
permite que o modelo use o resultado em vez de adivinhá-lo.

Execute os [testes compartilhados de Python](../../../tests/python/README.md) na raiz do
O mock offline do provedor envia solicitações `add(2, 20)` por meio de um
cliente real do SDK e verifica se o resultado `22` retorna ao provedor.
A execução real na nuvem exige credenciais do provedor e um modelo implantado.

Padrão de origem: [cliente oficial do SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Verifique sua compreensão

Quem executa a ferramenta selecionada pelo modelo? O cliente MCP chama o servidor MCP,
e então retorna o resultado ao modelo.

## Resumo

O cliente executa a ferramenta selecionada pelo modelo e retorna seu resultado ao modelo.

## Próximos passos

Continue com [usando um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->