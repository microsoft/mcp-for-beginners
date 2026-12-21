# Laboratório 4: Automatizar um fluxo de trabalho do GitHub e do VS Code

Crie ferramentas MCP que clonam um repositório do GitHub explicitamente autorizado e abrem
a pasta resultante no VS Code com o SDK MCP **2.3.0**.
Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nível:** Intermédio. **Duração:** 45–90 minutos, sem incluir a configuração, as transferências
e o aprovisionamento na cloud.

## Objetivos de aprendizagem

- Separar a intenção do modelo da autorização do operador.
- Restringir o acesso ao sistema de ficheiros e aos processos antes de adicionar ferramentas a um agente.
- Devolver resultados tipados e erros de execução explícitos.
- Testar ferramentas com efeitos secundários através de rotas MCP reais e com dados de teste isolados.
- Distinguir o código didático local de um serviço de produção autenticado.

## Pré-requisitos

Conclua [os Laboratórios 1–3](../README.md#learning-path). Instale o CPython **3.13.17**
e o Git. Para iniciar o editor também é necessário o VS Code ou o VS Code
Insiders e a aprovação explícita do operador. A depuração utiliza o debugpy opcional
**1.8.22** e o [Inspector **2.18.0**](../inspector/README.md).
Não é necessária uma subscrição de modelo para os testes.

## Conceber as ferramentas

Leia [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Este disponibiliza
`git_clone_repo` e `open_in_vscode`; a ferramenta meteorológica copiada foi removida.
As ferramentas devolvem modelos Pydantic para que os clientes recebam resultados legíveis por máquina.

O operador (a pessoa que executa o servidor) configura um diretório dedicado já existente
`MCP_WORKSPACE`Uma lista de permissões é um conjunto explícito de valores permitidos.
Todas as pastas pedidas têm de estar estritamente dentro desse diretório. A clonagem também
exige um URL HTTPS exato do GitHub em `MCP_ALLOWED_REPOSITORIES`.
Os destinos existentes são rejeitados. O processo Git não percorre recursivamente os submódulos
e tem um tempo limite máximo. Não é utilizada nenhuma shell.

Abrir um projeto é um efeito secundário separado. Exija `MCP_ALLOW_EDITOR=1`
e um executável nativo fidedigno em `MCP_VSCODE_EXE` ou
`MCP_VSCODE_INSIDERS_EXE`. As ferramentas não transformam um caminho fornecido pelo modelo num comando
de shell, nem dependem das associações de ficheiros do Windows.

Uma anotação como `destructiveHint: false` é metadado descritivo, não
uma concessão de autorização. Uma implementação autenticada continua a precisar de
permissões por utilizador e de um fluxo de confirmação antes de clonar ou iniciar um editor.

## Executar o exemplo

Siga [a configuração e os comandos exatos do exemplo](code/github_mcp_server/README.md).
Por predefinição, a descoberta funciona, mas ambas as ferramentas recusam efeitos secundários. Mantenha esta
predefinição enquanto explora os esquemas e os resultados de erro no Inspector.
Experimente `git_clone_repo` com um URL HTTPS do GitHub e uma nova pasta relativa
sem configurar uma lista de permissões. Espere um erro a indicar que o repositório não está
em `MCP_ALLOWED_REPOSITORIES`; a clonagem não deverá ser iniciada.

Para o Agent Builder de ambiente de trabalho ou o modo de agente do Copilot, adicione manualmente o
ponto final HTTP Streamable local ou configure o processo stdio. Utilize apenas uma versão
do anfitrião que suporte o protocolo pretendido e aprove apenas as ferramentas necessárias.
Escolha um modelo disponível na sua conta; não dependa de um nome de modelo do
workshop antigo.

Depois de o operador configurar o espaço de trabalho, a lista de repositórios permitidos e o editor,
um exemplo de instrução é:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

As instruções para ferramentas não substituem a confirmação imposta pelo anfitrião. Não forneça
credenciais nem execute esta instrução num repositório real durante a validação
automatizada.

## Testar sem mutações externas

No [ambiente de validação da raiz do módulo](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

O teste Git cria e clona um repositório local temporário. Substitui apenas
a origem remota do GitHub, pelo que o comportamento real do Git e do sistema de ficheiros é executado
no âmbito dos dados de teste. O teste do editor capta a invocação exata do processo nativo
sem abrir uma aplicação. Os casos de destino repetido, URL inválido, escape do caminho,
permissões e tempo limite devolvem erros explícitos através do MCP.

Estes testes não comprovam uma clonagem real do GitHub nem o funcionamento da interface gráfica. Execute essas
verificações apenas com autorização separada, num diretório dedicado. Consulte os
[limites de produção](../README.md#connect-and-deploy-safely) antes de implementar
qualquer serviço que inicie processos.

## Verificar e resolver problemas

Porque é que a instrução de exemplo não constitui autorização suficiente? O modelo pode solicitar
uma ferramenta, mas o servidor impõe o espaço de trabalho, a lista de URLs permitidos e a opção
do editor; um anfitrião de produção também precisa de confirmação específica do utilizador. Se uma chamada
for recusada após a aprovação, verifique o URL exato, o espaço de trabalho existente e a
pasta relativa, seguindo as [instruções do exemplo](code/github_mcp_server/README.md#troubleshooting).

## Resultados do workshop

Praticou a seleção de modelos, a descoberta moderna de ferramentas, a automatização do browser,
as capacidades meteorológicas tipadas e as ferramentas de fluxo de trabalho com reconhecimento de autorização.
Anterior: [Laboratório 3: Criar e depurar um servidor meteorológico](../lab3/README.md).
Avance para
[o Módulo 11](../../11-MCPServerHandsOnLabs/README.md), ou reveja a
[visão geral do Módulo 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->