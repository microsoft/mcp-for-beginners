# Laboratório 4: Automatize um fluxo de trabalho do GitHub e do VS Code

Crie ferramentas MCP que clonam um repositório do GitHub explicitamente autorizado e abrem
a pasta resultante no VS Code com o MCP SDK **2.3.0**.
Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nível:** Intermediário. **Duração:** 45–90 minutos, sem incluir configuração, downloads
e provisionamento na nuvem.

## Objetivos de aprendizagem

- Separe a intenção do modelo da autorização do operador.
- Restrinja o acesso ao sistema de arquivos e aos processos antes de adicionar ferramentas a um agente.
- Retorne resultados tipados e erros de execução explícitos.
- Teste ferramentas com efeitos colaterais por meio de rotas MCP reais e fixtures isoladas.
- Diferencie o código didático local de um serviço de produção autenticado.

## Pré-requisitos

Conclua [os Laboratórios 1 a 3](../README.md#learning-path). Instale o CPython **3.13.17**
e o Git. Para iniciar o editor de fato, também é necessário ter o VS Code ou o VS Code
Insiders e a aprovação explícita do operador. A depuração usa o debugpy, que é opcional,
**1.8.22** e o [Inspector **2.18.0**](../inspector/README.md).
Não é necessária uma assinatura de modelo para os testes.

## Projete as ferramentas

Leia [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Ele fornece
`git_clone_repo` e `open_in_vscode`; a ferramenta de clima copiada foi removida.
As ferramentas retornam modelos Pydantic para que os clientes recebam saídas legíveis por máquina.

O operador (a pessoa que executa o servidor) configura um diretório dedicado já existente
`MCP_WORKSPACE`. Uma lista de permissões é um conjunto explícito de valores permitidos.
Todas as pastas solicitadas devem ser resolvidas estritamente dentro dele. A clonagem também
exige uma URL HTTPS exata do GitHub em `MCP_ALLOWED_REPOSITORIES`.
Os destinos existentes são rejeitados. O processo do Git não busca submódulos recursivamente
e tem um tempo limite limitado. Nenhum shell é usado.

Abrir um projeto é um efeito colateral separado. Exija `MCP_ALLOW_EDITOR=1`
e um executável nativo confiável em `MCP_VSCODE_EXE` ou
`MCP_VSCODE_INSIDERS_EXE`. As ferramentas não transformam um caminho fornecido pelo modelo em
um comando de shell nem dependem das associações de arquivos do Windows.

Uma anotação como `destructiveHint: false` é metadado descritivo, não
uma concessão de autorização. Uma implantação autenticada ainda precisa de permissões por usuário
e de um fluxo de confirmação antes de clonar ou iniciar um editor.

## Execute o exemplo

Siga [as instruções e os comandos exatos do exemplo](code/github_mcp_server/README.md).
Por padrão, a descoberta funciona, mas ambas as ferramentas recusam efeitos colaterais. Mantenha esse
padrão enquanto explora os esquemas e os resultados de erro no Inspector.
Experimente `git_clone_repo` com uma URL HTTPS do GitHub e uma nova pasta relativa
sem configurar uma lista de permissões. Espere um erro informando que o repositório não está
em `MCP_ALLOWED_REPOSITORIES`; nenhuma clonagem deve ser iniciada.

Para o Agent Builder para desktop ou o modo de agente do Copilot, adicione manualmente o endpoint
Streamable HTTP local ou configure o processo stdio. Use somente uma versão do host
que ofereça suporte ao protocolo desejado e aprove apenas as ferramentas pretendidas.
Escolha um modelo disponível na sua conta; não dependa de um nome de modelo do
workshop antigo.

Depois que o operador configurar o espaço de trabalho, a lista de permissões de repositórios e o editor,
um exemplo de prompt é:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Os prompts de ferramentas não substituem a confirmação imposta pelo host. Não forneça
credenciais nem execute este prompt em um repositório real durante a validação
automatizada.

## Teste sem alterações externas

No [ambiente de validação na raiz do módulo](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

O teste do Git cria e clona um repositório local temporário. Ele substitui apenas
a origem remota do GitHub, para que o Git e o sistema de arquivos reais sejam executados
dentro da fixture. O teste do editor captura a invocação exata do processo nativo
sem abrir um aplicativo. Casos de destino repetido, URL inválida, escape de caminho,
permissão e tempo limite retornam erros explícitos pelo MCP.

Esses testes não comprovam uma clonagem real do GitHub nem o funcionamento da interface gráfica. Execute essas
verificações somente com permissão separada, em um diretório dedicado. Consulte os
[limites de produção](../README.md#connect-and-deploy-safely) antes de implantar
qualquer serviço que inicie processos.

## Verifique e solucione problemas

Por que o prompt de exemplo não é autorização suficiente? O modelo pode solicitar
uma ferramenta, mas o servidor impõe o espaço de trabalho, a lista de permissões de URLs e a opção de
editor; um host de produção também precisa de confirmação específica do usuário. Se uma chamada
for recusada após a aprovação, verifique a URL exata, o espaço de trabalho existente e a
pasta relativa usando as [instruções do exemplo](code/github_mcp_server/README.md#troubleshooting).

## Resultados do workshop

Você praticou a seleção de modelos, a descoberta moderna de ferramentas, a automação do navegador,
recursos tipados de clima e ferramentas de fluxo de trabalho com autorização.
Anterior: [Laboratório 3: Crie e depure um servidor de clima](../lab3/README.md).
Continue para
[o Módulo 11](../../11-MCPServerHandsOnLabs/README.md), ou consulte novamente a
[visão geral do Módulo 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->