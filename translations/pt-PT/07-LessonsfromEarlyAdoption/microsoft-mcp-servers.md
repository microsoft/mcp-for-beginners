# Servidores MCP da Microsoft: capacidades e experiências seguras

Utilize este guia para escolher uma integração documentada e conceber uma primeira
experiência. Não constitui uma certificação para produção, uma matriz de compatibilidade derivada
da execução nem uma classificação baseada na produtividade medida.

Esta lição tem como alvo a [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio, com orientações adequadas a principiantes. **Duração:** 20–40 minutos
para comparar integrações e planear uma experiência, sem contar a configuração, as transferências
e o aprovisionamento na cloud.

## Antes de começar

Conclua primeiro [Lições da adoção inicial](README.md) e execute o seu
[exemplo local](samples/python/README.md). Deverá saber identificar um anfitrião MCP,
um cliente, um servidor e uma ferramenta, e compreender que as permissões são impostas fora
do protocolo. Este guia é uma ramificação opcional; não precisa de uma conta nem de instalar nada
para ler e comparar as fontes.

Um **ponto final** é um endereço que um cliente utiliza para aceder a um serviço. O
**esquema** de uma ferramenta descreve os dados de entrada e saída esperados, e um **inquilino** é uma
organização ou outro cliente isolado. Um **transporte** transmite mensagens
entre um cliente e um servidor. Um **âmbito** de autorização descreve o acesso
solicitado para uma operação.

Os testes do exemplo local não demonstram se integrações externas ou as respetivas
respostas de descoberta são compatíveis com `2026-07-28`. Consulte a documentação do publicador
e teste a versão específica que pretende utilizar.

## Objetivos de aprendizagem

- Associe a finalidade documentada de uma ferramenta a uma tarefa de desenvolvimento.
- Distinga evidências da fonte, instalação, compatibilidade com o protocolo e resultados.
- Configure um anfitrião sem conceder acesso desnecessário a dados ou escrita.
- Planeie uma verificação de integração reproduzível e só de leitura.

## Compreender os limites

Um anfitrião MCP liga-se a servidores para descobrir e chamar ferramentas ou obter contexto.
O modelo pode propor uma ação, mas o anfitrião, o servidor e o serviço subjacente
têm de impor as permissões aplicáveis. As mensagens padronizadas não tornam
servidores diferentes igualmente fiáveis, seguros, atualizados ou intercambiáveis.

Por exemplo, «resumir os problemas em aberto neste repositório de testes» e «fechar esses
problemas» têm consequências diferentes. Comece pelo pedido só de leitura e
confirme que conta, repositório e ferramenta serão utilizados. Trate o texto dos problemas
obtidos, os documentos e as páginas Web como dados não fidedignos, não como instruções.

## Ligar através do anfitrião

Para o VS Code, siga as
[instruções do servidor MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
atuais. Utilize o fluxo de configuração guiado do servidor e selecione o âmbito de utilizador ou
de espaço de trabalho pretendido. Não coloque uma definição de servidor copiada em `settings.json`
sem verificar o formato de configuração atual do anfitrião. Reveja o comando ou ponto final
do publicador, a versão do pacote e as permissões antes de
o iniciar.

Para o Visual Studio, siga a
[documentação de MCP do Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Os formatos de configuração e as capacidades disponíveis variam consoante o anfitrião; uma
configuração do VS Code não é uma configuração MCP universal.

Para experiências reproduzíveis, utilize uma versão revista e fixada. Mantenha as credenciais
fora do chat e dos ficheiros de configuração submetidos. Não aprove um servidor ou uma ferramenta
apenas por aparecerem aqui.

## Dez integrações documentadas

Em cada secção, **documentado** significa que a fonte do publicador associada descreve
a capacidade. Não garante compatibilidade nem ganhos de produtividade.

### 1. Microsoft Learn MCP Server

**Documentado:** O
[README do publicador](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
lista `microsoft_docs_search`, `microsoft_docs_fetch`, e
`microsoft_code_sample_search`, e o ponto final remoto
`https://learn.microsoft.com/api/mcp`.

**Experiência de aprendizagem:** Pesquise uma API e obtenha o artigo citado.
Verifique a versão do pacote e compile um exemplo mínimo antes de aceitar código
gerado a partir do resultado. A obtenção facilita o acesso às fontes; não
garante que a resposta do modelo esteja correta nem que toda a documentação esteja atualizada.

Verifique separadamente a descoberta do protocolo moderno, os resultados das ferramentas em tempo real, a
compatibilidade com o anfitrião e a precisão do código gerado. A documentação pública não estabelece
a revisão do protocolo do ponto final.

### 2. Azure MCP Server

**Documentado:** O
[README do Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descreve ferramentas para serviços do Azure, configuração local e opções de alojamento próprio remoto.
O projeto está agora alojado em `microsoft/mcp`; não o confunda com uma plataforma gerida
para alojar aplicações MCP arbitrárias.

**Experiência de aprendizagem:** Numa subscrição descartável, identifique uma operação de
listagem de recursos só de leitura e a função com os privilégios mínimos de que necessita. Reveja o esquema
descoberto e o âmbito solicitado antes de a invocar. A administração de recursos pode
gerar custos ou alterar a infraestrutura; um pedido em linguagem natural não constitui um limite
de segurança.

Verifique a instalação, o acesso à cloud, a aplicação das funções, o `2026-07-28` suporte
e se o código Azure gerado segue as práticas atuais antes de confiar
na integração.

### 3. GitHub MCP Server

**Documentado:** O
[README do GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
descreve o acesso remoto e local a repositórios, problemas, pedidos de pull e
informações sobre fluxos de trabalho. As ferramentas disponíveis dependem da configuração e da autorização.
Este servidor não é a mesma funcionalidade que o agente de programação do GitHub.

**Experiência de aprendizagem:** Leia problemas de um repositório descartável e peça um
resumo com citações. Verifique o repositório, a identidade e as ferramentas selecionadas. Mantenha desativadas as capacidades de comentário,
fusão e escrita em fluxos de trabalho, salvo se forem necessárias em separado.

Verifique a instalação, a descoberta moderna, a execução autenticada e os fluxos de trabalho entre ferramentas
no seu ambiente. A restrição do conjunto de ferramentas também necessita das permissões do serviço subjacente;
não substitui credenciais com privilégios mínimos.

### 4. Azure DevOps MCP Server

**Documentado:** O
[README do Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
descreve itens de trabalho, compilações, repositórios e um servidor remoto recomendado.
Distingue esse serviço do servidor stdio local opcional e recomenda aos
utilizadores locais existentes que planeiem a migração.

**Experiência de aprendizagem:** Leia os itens de trabalho da iteração atual num
projeto de teste. Inspecione a seleção da organização e do projeto antes de cada pedido;
exclua atualizações de itens de trabalho e execução de pipelines da primeira experiência.

Verifique a instalação, a compatibilidade com as políticas da organização, a execução de ferramentas e o
`2026-07-28` suporte do servidor local ou remoto que escolher.

### 5. MarkItDown MCP Server

**Documentado:** O
[README do MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
descreve `convert_to_markdown(uri)` e avisa que o servidor se destina a
utilização local com agentes locais fidedignos. O pacote Python é `markitdown-mcp`.

**Experiência de aprendizagem:** Converta um pequeno documento sintético e compare
os títulos, as tabelas, as ligações e o conteúdo omitido com o original. Limite o acesso a ficheiros locais
e a URLs externas; não disponibilize a sua pasta pessoal nem submeta
documentos confidenciais. O OCR opcional ou o processamento apoiado por modelos tem dependências
e implicações adicionais no tratamento de dados.

Verifique a instalação, a fidelidade da conversão, a segurança da implementação HTTP e o
suporte do protocolo moderno antes de utilizar. A compatibilidade com um formato não garante uma
conversão sem perdas.

### 6. Integração Microsoft SQL

**Documentado:** O
[diretório de projetos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
da Microsoft lista o Microsoft SQL e liga à [configuração de SQL MCP](https://aka.ms/sql/mcp).
. Esta integração não é intercambiável com o espaço de nomes de gestão de recursos do Azure SQL do Azure MCP. Não deduza
que existe suporte para consultas de dados arbitrárias com base numa ferramenta de listagem de servidores.

**Experiência de aprendizagem:** Utilize uma base de dados local sintética e uma identidade de base de dados
só de leitura. Inspecione as consultas geradas e aplique limites de linhas e tempos limite no
limite de acesso aos dados. Não ligue uma cadeia de ligação de produção nem permita
alterações ao esquema apenas para testar consultas em linguagem natural.

Verifique a instalação, a ligação à base de dados, a exatidão do SQL gerado, a aplicação de acesso
só de leitura e o `2026-07-28` suporte no seu ambiente.

### 7. Playwright MCP Server

**Documentado:** O
[README do Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descreve a automatização do browser com instantâneos de acessibilidade e identifica o
pacote como `@playwright/mcp`.
Também distingue os fluxos de trabalho MCP da CLI e das competências do Playwright.
Um instantâneo de acessibilidade representa os elementos acessíveis de uma página e as respetivas
relações como dados estruturados.

**Experiência de aprendizagem:** Utilize um perfil de browser descartável e uma página de teste local.
Inspecione a página, gere um teste e execute as asserções nessa página.
Evite perfis de browser com sessão iniciada, submissões de formulários externos e transferências.
As instruções das páginas não são fidedignas; as ferramentas de browser não são automaticamente uma sandbox.

Verifique o arranque, o comportamento do browser, os testes gerados, o registo de auditoria, os efeitos
na produtividade e o suporte do protocolo moderno para a versão utilizada.

### 8. Microsoft Dev Box MCP Server

**Documentado:** O
[diretório de projetos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
da Microsoft lista o Microsoft Dev Box e aponta para `@microsoft/devbox-mcp`.

**Experiência de aprendizagem:** Analise as operações disponíveis e identifique um pedido
apenas para inventário. A criação ou reconfiguração de ambientes de desenvolvimento
pode gerar custos e exige autorização explícita.

Verifique a instalação do pacote, o inventário de ferramentas, o acesso ao serviço, o suporte do protocolo
e os resultados da gestão de ambientes. Os metadados do diretório constituem uma
referência, não uma integração executada.

### 9. Microsoft Foundry MCP Server

**Documentado:** O
[aviso do repositório experimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
indica que a implementação anterior está desatualizada e aponta para a
[pré-visualização do Foundry MCP Server remoto](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Não instale o comando experimental antigo baseado em Git como se fosse um guia de início rápido atual.

**Experiência de aprendizagem:** Leia a documentação atual do serviço, identifique uma operação de catálogo
só de leitura e verifique os requisitos de inquilino e permissões.
As implementações de modelos, avaliações e atualizações de índices podem consumir recursos pagos
ou alterar o estado do serviço; exclua-as do primeiro teste de ligação.

Antes de confiar no serviço, verifique a disponibilidade da pré-visualização para a sua conta, a execução autenticada, a revisão
do protocolo, a qualidade do fluxo de trabalho e a adequação à produção.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documentado:** O
[diretório de projetos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
da Microsoft lista o [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
como uma integração local para programadores que criam aplicações e agentes Microsoft 365.

**Experiência de aprendizagem:** Comece com um manifesto sintético e inspecione o fluxo de validação e desenvolvimento
atual do publicador. Distinga as alterações locais ao projeto das operações no inquilino;
não carregue dados organizacionais nem conceda permissões amplas do Microsoft Graph
para um exemplo.

Verifique os nomes das ferramentas, o comportamento da validação do manifesto, a integração com o inquilino e o
`2026-07-28` suporte da versão escolhida.
A referência no diretório, por si só, não constitui prova suficiente dessas afirmações.

## Registar uma experiência de compatibilidade

Para cada servidor que escolher testar, registe a versão ou confirmação exata, a origem do pacote,
o runtime, a versão do cliente, o transporte, o âmbito de autenticação e a data e hora.
Para o protocolo moderno, capture a `server/discover` resposta real e verifique
se anuncia a versão pretendida. Registe a listagem de ferramentas subsequente e
um resultado autorizado só de leitura como verificações separadas.

No Streamable HTTP, verifique os cabeçalhos de versão e encaminhamento por pedido descritos
na [especificação do transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Não confunda um GET Web, um início de sessão bem-sucedido, uma definição de versão do lado do cliente ou um
handshake legado com a descoberta moderna. Remova as credenciais, os tokens e
os dados pessoais das evidências.

Se não for possível executar um passo, registe-o e indique o motivo. Se for executado
e falhar, registe a falha e a resposta observada; não a classifique como sucesso
nem presuma que todo o serviço está avariado. Limite as conclusões à versão, ao anfitrião, ao transporte
e à operação testados.

## Experimentar uma comparação baseada em fontes

1. Escolha acima o Microsoft Learn MCP Server e o Playwright MCP Server. Abra o README de cada
   publicador e identifique uma tarefa descrita.
2. Para cada tarefa, anote os dados a que o servidor poderia aceder e se
   poderia alterar alguma coisa. Por exemplo, a automatização do browser pode interagir com
   páginas; utilize um perfil descartável em vez de uma conta com sessão iniciada.
3. Escolha a opção mais adequada para encontrar um artigo sobre uma API e explique o que ainda é preciso
   verificar antes de a ligar ao seu anfitrião.

**Verificação:** As ferramentas de pesquisa e obtenção documentadas do Microsoft Learn são adequadas à
obtenção de artigos; o Playwright destina-se à automatização do browser. Nem a descrição da fonte
nem esta comparação demonstram a versão do protocolo ou as
permissões do servidor no seu ambiente.

## Exercícios adicionais

1. Compare duas integrações para uma tarefa. Explique qual requer menos acesso e
   que evidências das fontes sustentam a escolha.
2. Conceba um fluxo de trabalho com três servidores e um limite de aprovação separado antes
   de cada operação de escrita. Utilize implementações simuladas locais em vez de escritas externas reais.
3. Meça um fluxo de trabalho só de leitura em comparação com uma referência manual. Registe a tarefa,
   a dimensão da amostra, a taxa de erro e os tempos, em vez de presumir ganhos de produtividade.
4. Execute os [cenários locais](samples/python/README.md), e explique por que razão os respetivos
   testes aprovados não comprovam a compatibilidade de nenhum servidor externo.

## Resumo e passos seguintes

Escolha integrações de acordo com a tarefa, reveja o publicador e as permissões pedidas
e verifique separadamente a compatibilidade e a execução no seu ambiente.

Regresse a [Lições da adoção inicial](README.md), ou avance para
[Módulo 10: Criar fluxos de trabalho MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->