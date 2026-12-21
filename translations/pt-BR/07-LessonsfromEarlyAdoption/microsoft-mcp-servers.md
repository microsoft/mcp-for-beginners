# Servidores MCP da Microsoft: recursos e experimentos seguros

Use este guia para escolher uma integração documentada e planejar um primeiro
experimento seguro. Ele não é uma certificação para produção, uma matriz de compatibilidade derivada
de execuções nem uma classificação baseada em produtividade medida.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário, com orientações acessíveis para iniciantes. **Tempo:** 20–40 minutos
para comparar integrações e planejar um experimento, sem incluir configuração, downloads
e provisionamento de nuvem.

## Antes de começar

Conclua primeiro [Lições da adoção inicial](README.md) e execute o
[exemplo local](samples/python/README.md). Você deve reconhecer um host MCP,
cliente, servidor e ferramenta, e entender que as permissões são aplicadas fora
do protocolo. Este guia é uma ramificação opcional; ler e comparar as
fontes não exige conta nem instalação.

Um **endpoint** é um endereço usado por um cliente para acessar um serviço. O
**esquema** de uma ferramenta descreve as entradas e saídas esperadas, e um **tenant** é uma
organização ou outro cliente isolado. Um **transporte** leva mensagens
entre um cliente e um servidor. Um **escopo** de autorização descreve o acesso
solicitado para uma operação.

Os testes do exemplo local não determinam se integrações externas ou suas
respostas de descoberta são compatíveis com `2026-07-28`. Consulte a documentação do publicador
e teste a versão específica que pretende usar.

## Objetivos de aprendizagem

- Associe a finalidade documentada de uma ferramenta a uma tarefa de desenvolvimento.
- Diferencie evidências de fontes, instalação, compatibilidade de protocolo e resultados.
- Configure um host sem conceder acesso desnecessário a dados ou permissões de gravação.
- Planeje uma verificação de integração reproduzível e somente leitura.

## Entenda os limites

Um host MCP se conecta a servidores para descobrir e chamar ferramentas ou recuperar contexto.
O modelo pode propor uma ação, mas o host, o servidor e o serviço de suporte
devem aplicar as permissões pertinentes. Mensagens padronizadas não tornam
servidores diferentes igualmente confiáveis, seguros, atuais ou intercambiáveis.

Por exemplo, "resumir os problemas em aberto neste repositório de testes" e "fechar esses
problemas" têm consequências diferentes. Comece com a solicitação somente leitura e
confirme qual conta, repositório e ferramenta serão usados. Trate o texto dos problemas
, documentos e páginas da Web recuperados como dados não confiáveis, não como instruções.

## Conecte-se pelo seu host

No VS Code, siga as
[instruções do servidor MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
atuais. Use o fluxo guiado de configuração do servidor e selecione o escopo de usuário ou
workspace pretendido. Não cole uma definição de servidor em `settings.json`
sem verificar o formato de configuração atual do host. Confira o
comando ou endpoint do publicador, a versão do pacote e as permissões antes de
iniciá-lo.

No Visual Studio, siga a
[documentação do MCP do Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Os formatos de configuração e os recursos disponíveis variam entre hosts; uma
configuração do VS Code não é uma configuração MCP universal.

Use uma versão revisada e fixada para experimentos reproduzíveis. Mantenha as credenciais
fora do chat e dos arquivos de configuração versionados. Não aprove um servidor ou ferramenta
só porque aparece aqui.

## Dez integrações documentadas

Em cada seção, **documentado** significa que a fonte vinculada do publicador descreve
o recurso. Isso não garante compatibilidade nem ganhos de produtividade.

### 1. Microsoft Learn MCP Server

**Documentado:** O
[README do publicador](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
lista `microsoft_docs_search`, `microsoft_docs_fetch`, e
`microsoft_code_sample_search`, e o endpoint remoto
`https://learn.microsoft.com/api/mcp`.

**Experimento de aprendizagem:** Pesquise uma API e obtenha o artigo citado.
Confira a versão do pacote e compile um exemplo mínimo antes de aceitar código
gerado com base no resultado. A recuperação facilita o acesso às fontes; ela não
garante que a resposta do modelo esteja correta nem que toda a documentação esteja atualizada.

Verifique separadamente a descoberta moderna do protocolo, os resultados de ferramentas em tempo real, a
compatibilidade com o host e a precisão do código gerado. A documentação pública não estabelece
a revisão do protocolo do endpoint.

### 2. Azure MCP Server

**Documentado:** O
[README do Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descreve ferramentas dos serviços do Azure, configuração local e opções de auto-hospedagem remota.
O projeto agora está em `microsoft/mcp`; não o confunda com uma plataforma gerenciada
de hospedagem para aplicativos MCP arbitrários.

**Experimento de aprendizagem:** Em uma assinatura descartável, identifique uma operação somente leitura para
listar recursos e a função com os menores privilégios necessários. Revise o esquema descoberto
e o escopo solicitado antes de invocá-la. A administração de recursos pode
gerar custos ou alterar a infraestrutura; uma solicitação em linguagem natural não é um limite
de segurança.

Verifique a instalação, o acesso à nuvem, a aplicação das funções, o `2026-07-28` suporte
e se o código do Azure gerado segue as práticas atuais antes de confiar
na integração.

### 3. GitHub MCP Server

**Documentado:** O
[README do GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
descreve o acesso remoto e local a repositórios, problemas, pull requests e
informações de workflows. As ferramentas disponíveis dependem da configuração e da autorização.
Este servidor não é o mesmo recurso que o agente de codificação do GitHub.

**Experimento de aprendizagem:** Leia problemas de um repositório descartável e peça um
resumo com citações. Verifique o repositório, a identidade e as ferramentas selecionadas. Mantenha os recursos de comentários,
mesclagem e gravação em workflows desativados, a menos que sejam necessários separadamente.

Verifique a instalação, a descoberta moderna, a execução autenticada e os workflows entre ferramentas
no seu ambiente. A restrição do conjunto de ferramentas também precisa das permissões do serviço
de suporte; ela não substitui credenciais com privilégio mínimo.

### 4. Azure DevOps MCP Server

**Documentado:** O
[README do Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
descreve itens de trabalho, builds, repositórios e um servidor remoto recomendado.
Ele diferencia esse serviço do servidor stdio local opcional e orienta
os usuários locais atuais a planejar a migração.

**Experimento de aprendizagem:** Leia os itens de trabalho da iteração atual em um projeto de
teste. Inspecione a seleção da organização e do projeto antes de cada solicitação;
exclua atualizações de itens de trabalho e execução de pipelines do primeiro experimento.

Verifique a instalação, a compatibilidade com as políticas da organização, a execução de ferramentas e o
`2026-07-28` suporte ao servidor local ou remoto escolhido.

### 5. MarkItDown MCP Server

**Documentado:** O
[README do MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
descreve `convert_to_markdown(uri)` e alerta que o servidor foi projetado para
uso local com agentes locais confiáveis. O pacote Python é `markitdown-mcp`.

**Experimento de aprendizagem:** Converta um pequeno documento sintético e compare
títulos, tabelas, links e conteúdo omitido com o original. Limite o acesso a arquivos locais
e URLs externas; não disponibilize seu diretório pessoal nem envie
documentos confidenciais. OCR opcional ou processamento com modelos traz dependências adicionais
e implicações para o tratamento de dados.

Verifique a instalação, a fidelidade da conversão, a segurança da implantação HTTP e o
suporte ao protocolo moderno antes de usar. A compatibilidade com um formato não garante uma
conversão sem perdas.

### 6. Integração com Microsoft SQL

**Documentado:** O
[diretório de projetos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
da Microsoft lista Microsoft SQL e direciona para a [configuração do SQL MCP](https://aka.ms/sql/mcp).
. Isso não é intercambiável com o namespace de gerenciamento de recursos do Azure SQL do Azure MCP. Não infira
que há suporte a consultas arbitrárias de dados com base em uma ferramenta de listagem de servidores.

**Experimento de aprendizagem:** Use um banco de dados sintético local e uma identidade de banco de dados
somente leitura. Inspecione as consultas geradas e aplique limites de linhas e tempos limite no
limite de acesso aos dados. Não conecte uma cadeia de conexão de produção nem permita
alterações no esquema apenas para testar consultas em linguagem natural.

Verifique a instalação, a conectividade com o banco de dados, a precisão do SQL gerado,
a aplicação do modo somente leitura e o `2026-07-28` suporte no seu ambiente.

### 7. Playwright MCP Server

**Documentado:** O
[README do Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descreve a automação do navegador usando snapshots de acessibilidade e identifica o
pacote como `@playwright/mcp`.
. Ele também diferencia os workflows MCP da CLI e das skills do Playwright.
Um snapshot de acessibilidade representa os elementos acessíveis de uma página e suas
relações como dados estruturados.

**Experimento de aprendizagem:** Use um perfil de navegador descartável e uma página de teste local.
Inspecione a página, gere um teste e execute as asserções nessa página.
Evite perfis de navegador com sessão iniciada, envios de formulários externos e downloads.
As instruções da página não são confiáveis; as ferramentas de navegador não são automaticamente uma sandbox.

Verifique a inicialização, o comportamento do navegador, os testes gerados, o registro de auditoria, os efeitos sobre a produtividade
e o suporte ao protocolo moderno da versão usada.

### 8. Microsoft Dev Box MCP Server

**Documentado:** O
[diretório de projetos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
da Microsoft lista Microsoft Dev Box e aponta para `@microsoft/devbox-mcp`.

**Experimento de aprendizagem:** Revise as operações disponíveis e identifique uma solicitação somente para
inventário. Criar ou reconfigurar ambientes de desenvolvimento
pode gerar custos e exige autorização explícita.

Verifique a instalação do pacote, o inventário de ferramentas, o acesso ao serviço, o suporte ao protocolo
e os resultados do gerenciamento do ambiente. Os metadados do diretório estabelecem uma
referência, não uma integração executada.

### 9. Microsoft Foundry MCP Server

**Documentado:** O
[aviso do repositório experimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
diz que a implementação anterior está desatualizada e aponta para a
[versão de prévia do Foundry MCP Server remoto](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Não instale o antigo comando experimental baseado em Git como se fosse um guia de início rápido atual.

**Experimento de aprendizagem:** Leia a documentação atual do serviço, identifique uma operação de catálogo
somente leitura e verifique os requisitos de tenant e permissões.
Implantações de modelos, avaliações e atualizações de índices podem consumir recursos pagos
ou alterar o estado do serviço; exclua essas operações do primeiro teste de conexão.

Verifique a disponibilidade da prévia para sua conta, a execução autenticada, a revisão do
protocolo, a qualidade do workflow e a adequação para produção antes de confiar nele.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documentado:** O
[diretório de projetos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
da Microsoft lista o [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
como uma integração local para desenvolvedores criarem aplicativos e agentes do Microsoft 365.

**Experimento de aprendizagem:** Comece com um manifesto sintético e inspecione o fluxo de validação e desenvolvimento
atual do publicador. Diferencie alterações locais no projeto de operações do tenant; não carregue dados organizacionais nem
conceda permissões amplas do Microsoft Graph para um exemplo.
Verifique os nomes das ferramentas, o comportamento de validação do manifesto, a integração com o tenant e

o
`2026-07-28` suporte à versão escolhida.
A referência do diretório, por si só, não é evidência suficiente para essas afirmações.

## Registre um experimento de compatibilidade

Para cada servidor que decidir testar, registre a versão ou o commit exato, a origem do pacote,
o runtime, a versão do cliente, o transporte, o escopo de autenticação e o horário.
Para o protocolo moderno, capture a resposta real de `server/discover` e verifique
se ela anuncia a versão pretendida. Registre a listagem subsequente de ferramentas e
um resultado autorizado somente leitura como verificações separadas.

No Streamable HTTP, confira os cabeçalhos de versão e roteamento por solicitação descritos
na [especificação de transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Não confunda uma solicitação GET da Web, um início de sessão bem-sucedido, uma configuração de versão no cliente ou um
handshake legado com a descoberta moderna. Remova credenciais, tokens e
dados pessoais das evidências.

Se uma etapa não puder ser executada, registre isso e informe o motivo. Se ela for executada
e falhar, registre a falha e a resposta observada; não a classifique como sucesso
nem suponha que todo o serviço esteja com problemas. Limite as conclusões à
versão, ao host, ao transporte e à operação testados.

## Faça uma comparação baseada em fontes

1. Escolha acima o Microsoft Learn MCP Server e o Playwright MCP Server. Abra o README de cada
   publicador e identifique uma tarefa que ele descreva.
2. Para cada tarefa, anote quais dados o servidor poderia acessar e se
   poderia alterar algo. Por exemplo, a automação do navegador pode interagir com
   páginas; use um perfil descartável em vez de uma conta com sessão iniciada.
3. Escolha a opção mais adequada para encontrar um artigo de API e explique o que ainda precisa
   ser verificado antes de conectá-la ao seu host.

**Verificação:** As ferramentas documentadas de pesquisa e obtenção do Microsoft Learn são adequadas para recuperar
artigos; o Playwright foi projetado para automação de navegador. Nem a descrição de uma fonte
nem esta comparação comprovam a versão do protocolo ou as permissões do servidor
no seu ambiente.

## Exercícios adicionais

1. Compare duas integrações para uma tarefa. Explique qual exige menos acesso e
   quais evidências de fontes sustentam a escolha.
2. Projete um workflow com três servidores e um limite de aprovação separado antes
   de cada gravação. Use stubs locais em vez de gravações externas reais.
3. Compare um workflow somente leitura com uma referência manual. Registre a tarefa,
   o tamanho da amostra, a taxa de erros e o tempo, em vez de presumir ganhos de produtividade.
4. Execute os [cenários locais](samples/python/README.md), depois explique por que os testes
   aprovados não comprovam a compatibilidade de nenhum servidor externo.

## Resumo e próximos passos

Escolha integrações de acordo com a tarefa, revise o publicador e as permissões solicitadas,
e verifique separadamente a compatibilidade e a execução no seu ambiente.

Volte para [Lições da adoção inicial](README.md), ou continue para
[Módulo 10: Criar workflows MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->