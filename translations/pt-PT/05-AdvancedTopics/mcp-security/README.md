# Proteger uma aplicação MCP avançada

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos em Python usam **3.13.17** e `mcp` **2.3.0**. o exemplo protegido em Java
usa Java **25.0.5.1+2**, Spring AI **2.1.0**, e MCP Java SDK **2.2.0**.
Consulte [as versões fixadas para Python](../../../../05-AdvancedTopics/requirements.txt) e
[o exemplo OAuth](../mcp-oauth2-demo/README.md) para obter a configuração completa.

**Fase 5 · Avançado · Duração estimada: 60–120 minutos**, sem contar com a configuração, as transferências,
e o aprovisionamento na cloud. Conclua primeiro [o módulo 02 sobre segurança](../../02-Security/README.md),
[autenticação simples](../../03-GettingStarted/11-simple-auth/README.md),
e as lições sobre [OAuth](../mcp-oauth2-demo/README.md) e
[Entra ID](../mcp-security-entra/README.md) da Fase 3.

Uma decisão de autorização determina se um chamador autenticado pode executar
uma operação. O consentimento regista a permissão de uma pessoa; não substitui
a verificação de autorização do servidor. A falsificação de pedidos do lado do servidor ((SSRF)) ocorre
quando um atacante leva um servidor a aceder a um destino de rede não pretendido.
A falsificação de pedidos entre sites ((CSRF)) engana um browser para que este envie um pedido indesejado
usando as credenciais existentes de um utilizador.
Um pedido com várias rondas ((MRTR)) permite que um servidor peça dados antes de o cliente
repetir a operação com uma resposta.

## Objetivos de aprendizagem

- Distinguir autenticação, autorização, consentimento e segurança do modelo.
- Aplicar a descoberta OAuth atual e os requisitos de tokens vinculados a recursos.
- Prevenir comportamentos de agente confuso, passagem de tokens, SSRF e uso indevido de handles.
- Limitar a execução de ferramentas e tratar as instruções recuperadas como dados não fidedignos.
- Planear a monitorização operacional e os controlos da cadeia de fornecimento sem exagerar a cobertura.

## Identificar os limites de confiança

Um anfitrião MCP contém componentes cliente que comunicam com servidores. Um modelo pode
sugerir uma chamada de ferramenta, mas o anfitrião e o servidor continuam responsáveis pelas políticas.
As descrições de ferramentas, os prompts e as anotações de resultados não são autorização.
Autentique o chamador, verifique as permissões da operação, valide os respetivos
argumentos, obtenha o consentimento necessário e só depois execute-a.

Para stdio, o anfitrião inicia um processo local e fornece credenciais através do
ambiente ou de um mecanismo de segredos. Os fluxos OAuth HTTP não são o mecanismo de
autenticação de stdio. Um processo local continua a precisar de isolamento do sistema de ficheiros,
privilégios mínimos e uma configuração de arranque revista.

## Lista de verificação da autorização HTTP

Use a
[especificação de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
normativa, juntamente com as
[melhores práticas de segurança](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Limite | Comportamento de implementação obrigatório |
| --- | --- |
| Descoberta de recursos | Metadados RFC 9728 e um desafio 401 público |
| Descoberta do emissor | Validar os metadados RFC 8414/do emissor OpenID Connect |
| Fluxo no browser | PKCE S256, state e URIs de redirecionamento registados exatos |
| Destinatário do token | RFC 8707 `resource` para o recurso MCP canónico |
| Resposta de autorização | Vincular o emissor esperado; validar o suporte `iss` |
| anunciado `iss` disponível | Rejeitar a ausência de `iss` quando o suporte é anunciado |
| Validação do token | Assinatura, emissor, audiência, expiração, âmbitos ou funções |
| Armazenamento de credenciais | Isolar credenciais por emissor do servidor de autorização |
| Registo do cliente | CIMD ou pré-registo; DCR está obsoleto |

Use o fluxo de código de autorização com PKCE S256 para clientes interativos. Envie
RFC 8707 `resource` nos pedidos de autorização e de token. Registe o
emissor esperado com a transação PKCE e compare qualquer emissor presente na resposta
`iss` através de uma comparação exata de cadeias de caracteres antes de resgatar o código. Se os metadados definirem
`authorization_response_iss_parameter_supported: true`, rejeite também a ausência de
`iss` Validar o token e as permissões específicas da operação em cada pedido ao
recurso, e não apenas durante a descoberta.

Prefira os Documentos de Metadados de ID de Cliente ((CIMD)) quando suportados, ou o
pré-registo. Não reutilize as credenciais do cliente após uma alteração do emissor.

O CIMD não torna seguros metadados HTTPS arbitrários. Limite o tamanho e o tempo das obtenções,
valide os redirecionamentos, resolva e volte a validar os endereços de destino e bloqueie
destinos privados, de loopback, de ligação local e de metadados da cloud, salvo se forem explicitamente
autorizados por uma política local de desenvolvimento separada. Aplique os mesmos controlos de SSRF
aos metadados de recursos, aos metadados do emissor e às obtenções de URLs iniciadas por ferramentas.

Os clientes públicos não conseguem manter um segredo de cliente. Os clientes confidenciais têm de proteger
as suas credenciais, de preferência através de uma identidade gerida ou de um arquivo
seguro de credenciais. Não use a capacidade do modelo para repetir um segredo como autenticação.

## Sem passagem de tokens

O servidor MCP tem de rejeitar tokens que não tenham sido emitidos para a audiência do seu próprio recurso.
Não aceite um token destinado ao Microsoft Graph ou ao Foundry para o reencaminhar
inalterado. Obtenha uma credencial separada para o serviço a jusante através de uma
troca explicitamente autorizada, de um fluxo delegado ou de uma identidade de carga de trabalho. Imponha tanto
a autorização da operação MCP como a autorização da API a jusante.

Ao atuar como proxy OAuth, obtenha **o consentimento de cada cliente antes de** iniciar
o fluxo a montante. Vincule o consentimento ao utilizador, ao ID do cliente, aos âmbitos e ao URI de
redirecionamento exato. Um cookie de consentimento existente do fornecedor a montante não autoriza
um cliente MCP recém-registado. Use proteção CSRF, state de utilização única, cookies seguros
e controlos contra enquadramento para o consentimento no browser.

## Sem estado não significa sem permissões

No núcleo atual, não existe uma sessão de protocolo nem um handshake de inicialização.
Cada pedido inclui a versão e as capacidades em `_meta`; o encaminhamento HTTP usa
`Mcp-Method` e `Mcp-Name` quando necessário. Estes campos são metadados não fidedignos,
não identidade. Nunca autorize com base no nome do cliente, num ID de ligação ou numa
sessão memorizada.

O [exemplo de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstra handles explícitos
criados pelo servidor, com expiração, revogação e verificações de proprietário. A vinculação ao utilizador do SO
aplica-se apenas a stdio local. Um servidor remoto tem de vincular os handles ao
principal validado e voltar a autorizar cada utilização com base num arquivo partilhado. A resistência
a tentativas de adivinhação, por si só, não é autorização.

O MRTR `requestState` é controlado pelo atacante quando é devolvido pelo cliente.
Proteja o estado que afeta a lógica de negócio, vinculando-o à integridade, ao principal, à operação,
aos parâmetros e à expiração. Implemente a utilização única do lado do servidor para
ações pontuais. Não interprete a solicitação de dados em formulários como substituto da
autenticação ou da aprovação de um efeito secundário.

## Controlos do transporte local

O [servidor de teste HTTP](../../../../05-AdvancedTopics/samples/http_server.py) é associado a `127.0.0.1`
e ativa listas de permissões explícitas para Host e Origin. Expõe apenas operações aritméticas
e não é **um** endpoint de produção protegido. As verificações de loopback e Origin
mitigam o reencaminhamento de DNS; não substituem a autenticação.

Use a [saudação OAuth](../mcp-oauth2-demo/README.md) para o fluxo local protegido entre
máquinas. Os respetivos testes exercitam a emissão real de tokens, a rejeição de recursos incorretos, as verificações
do emissor e da audiência e as chamadas a ferramentas do SDK oficial.
Não é um servidor de autorização de produção nem uma implementação de início de sessão no browser.

## Segurança do modelo e das ferramentas

Trate excertos de pesquisa, documentos, resultados de ferramentas e argumentos de agentes como
dados não fidedignos. Mantenha as instruções separadas, preserve a proveniência, permita apenas
ferramentas e destinos autorizados e exija aprovação explícita para ações sensíveis.
Limite o tamanho da entrada, o tamanho dos resultados, a simultaneidade, o tempo de execução e o custo do fornecedor.
Use isolamento de processos e/contentores para cargas de trabalho executáveis; não exponha uma ferramenta de
shell sem restrições nem de escrita de ficheiros como exemplo para principiantes.

O Microsoft Prompt Shields e o Azure AI Content Safety podem acrescentar sinais
de deteção; não constituem prova contra a injeção de prompts nem um limite de
autorização. Teste os falsos positivos, os falsos negativos, as falhas e os requisitos de retenção de dados
antes de os ativar. Não se afirma aqui que exista uma integração ativa com o Content Safety.
O Content Safety não está integrado aqui.

## Monitorização e cadeia de fornecimento

Escreva os registos de stdio em stderr e use OpenTelemetry ou o seu pipeline de telemetria
aprovado para implementações. Remova dos registos tokens, chaves de API em cadeias de consulta, conteúdo pessoal
e exceções brutas dos fornecedores. Registe nomes de operações, códigos de estado seguros,
durações, identificadores de correlação e decisões de políticas. Restrinja
o acesso à telemetria e defina deliberadamente o período de retenção.

Fixe as dependências, reveja as versões a montante, execute a análise nativa de dependências
e mantenha ficheiros de bloqueio testados quando o ecossistema os utilizar. Um teste unitário aprovado
não determina a cobertura de uma análise de dependências. Reveja as
vulnerabilidades de segurança comunicadas através do processo de segurança privado do repositório.

## Exercícios e evidências

Execute `05-AdvancedTopics`:

```powershell
python -m pytest tests -q
```

Inspecione os testes específicos para proprietários incorretos, handles/expirados, Host e Origin inválidos, erros de versão do protocolo, falhas de fornecedores
e aprovação explícita do Foundry. Execute os testes do exemplo Java separado a partir do respetivo diretório, conforme documentado.
Estes são testes de comportamento, não um teste de penetração nem uma autorização de segurança.
Estes testes não exercitam chamadas reais ao Entra, OAuth externo, implementação no Azure ou
serviços de segurança; estes requerem recursos e credenciais configurados.
Esses serviços exigem recursos e credenciais configurados.

## Verificar e recapitular

Um token OAuth para outra API é suficiente para chamar este recurso MCP? Não.
Valide a audiência pretendida do token e a permissão para cada operação.
Os metadados de descoberta e um handle fornecido pelo cliente não provam a identidade.

## O que se segue

**Anterior:** [escalabilidade](../mcp-scaling/README.md) ·
**Seguinte:** [pesquisa na Web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->