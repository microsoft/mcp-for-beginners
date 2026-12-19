# Estudo de caso: publicação em redes sociais a partir de um agente com um servidor MCP remoto

> **Aviso legal:** Vários serviços e projetos de código aberto podem publicar em redes sociais, e uma equipe também poderia integrar diretamente a API de cada rede. O cenário abaixo é apresentado como um exemplo prático de como um **servidor MCP remoto com capacidade de escrita** pode ser projetado e utilizado. A Publora é um serviço comercial com um plano gratuito; os padrões descritos aqui se aplicam a qualquer servidor MCP que realize ações irreversíveis em nome de um usuário.

## Visão geral

Esta lição tem como referência [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Duração:** 20–40 minutos, sem contar a configuração da conta.
Conclua o [caso prático da documentação](./docs-mcp/README.md) e consulte a seção de
[segurança](../02-Security/README.md). Este é um exercício teórico;
não é necessário ter uma conta da Publora nem acesso a uma rede social.

Uma ferramenta com *capacidade de escrita* altera dados ou realiza uma ação externa. Um rascunho
não é o mesmo que um bloqueio de aprovação imposto pelo servidor. *Idempotência* significa que a repetição
da mesma solicitação produz o efeito pretendido apenas uma vez, segundo um contrato documentado.
OAuth é uma forma de um usuário conceder acesso limitado a um aplicativo sem
compartilhar uma senha. O PKCE ((Proof Key for Code Exchange)) ajuda a proteger um
código de autorização OAuth contra interceptação.

## Objetivos de aprendizagem

- Distinguir um rascunho de um limite de aprovação imposto pelo servidor.
- Identificar o comportamento seguro quando o resultado de uma solicitação de publicação é incerto.

Os recursos do produto descritos abaixo são atribuídos ao
[README do fornecedor na revisão baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
O instantâneo do código-fonte e o serviço hospedado são diferentes. O protocolo hospedado, a publicação, o
comportamento de novas tentativas e os testes não foram verificados aqui; nenhuma das
versões foi confirmada aqui como uma implementação do MCP 2026-07-28.

Um agente pode criar um rascunho de publicação para várias redes, cada uma com sua própria API e
regras de mídia. Uma ferramenta de publicação pode realizar a próxima etapa, mas uma chamada incorreta
pode tornar o conteúdo público. Este caso se concentra nas proteções para essa escrita.

## Cenário

Uma pequena equipe de relações com desenvolvedores cria rascunhos de publicações dentro de um agente (Claude, VS Code, Cursor — o cliente não importa). A equipe quer que o agente:

- veja quais contas de redes sociais a equipe conectou,
- crie uma publicação e a mantenha como rascunho para aprovação humana,
- anexe uma imagem,
- agende a publicação em várias redes para um horário escolhido
- e, mais tarde, informe o desempenho dela.

O mais importante é que a equipe quer que o agente seja *incapaz* de publicar acidentalmente enquanto ainda estiverem fazendo testes.

## Ferramentas utilizadas

- [Servidor MCP da Publora](https://github.com/publora/mcp-server) — o fornecedor
  documenta um serviço Streamable HTTP hospedado com ferramentas de publicação, agendamento,
  mídia e contas. O README atual informa que a análise do LinkedIn
  está disponível pela API REST, **não pelo** MCP hospedado. Listagens em registros e
  nomes de ferramentas não comprovam conformidade com o protocolo nem segurança da autorização.

## Fluxo de trabalho conceitual

A sequência abaixo descreve um fluxo de trabalho pretendido, não uma execução hospedada
verificada. Confira os esquemas e as permissões atuais das ferramentas antes de confiar em
qualquer operação. Para esta lição, não conecte uma conta nem publique nada.

1. **Conectar o servidor.** O fornecedor documenta o início de sessão pelo navegador para clientes OAuth compatíveis
   e chaves de API para outros ambientes. A execução sem interface gráfica não
   significa, por si só, que o OAuth não é compatível. Verifique os recursos reais do cliente e do
   servidor; não inclua credenciais em configurações versionadas.
2. **Listar conexões.** O agente chama `list_connections` e recebe as contas conectadas e seus identificadores.
3. **Criar um rascunho.** O agente chama `create_post` *sem* um horário agendado. A publicação é armazenada como rascunho — nada é publicado.
4. **Anexar mídia.** URLs públicas de imagens são passadas na mesma chamada; o servidor faz o download e as valida.
5. **Agendar.** Após a aprovação humana, `update_post` define o status como agendado, com um horário no formato ISO 8601.
6. **Medir.** Descubra as ferramentas de estatísticas disponíveis para sua rede.
   O fornecedor documenta `post_stats` para contas compatíveis do Mastodon e do Bluesky;
   consulte a documentação da API REST para a análise do LinkedIn, em vez de presumir
   que a ferramenta MCP `linkedin_post_stats` mais antiga ainda exista no serviço hospedado.

## Exemplo de prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Fluxograma Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Implementação técnica

As lições abaixo são requisitos de projeto a avaliar em uma integração com capacidade de escrita,
não afirmações de que o comportamento do fornecedor, não executado, tenha sido verificado.

### Descoberta aberta, execução autenticada

Uma implementação pode disponibilizar publicamente os esquemas das ferramentas e exigir autorização
para executá-las, ou pode proteger ambos. Não presuma que a Publora permita acesso
anônimo `tools/list`: o instantâneo publicado do código-fonte verifica uma chave de API antes de processar
solicitações MCP
([código-fonte](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Para uma implementação do protocolo atual, use metadados por solicitação e
`server/discover`, não um `initialize` handshake. Para operações protegidas por OAuth,
siga os requisitos da especificação atual para `401` desafio, metadados de recursos protegidos
e descoberta do servidor de autorização. A descoberta aberta é uma escolha de
implantação, não uma permissão para invocar uma ferramenta.

### Registro: registro dinâmico de clientes e o que o substitui

O fornecedor documenta o início de sessão OAuth pelo navegador, mas os metadados hospedados, o PKCE,
o comportamento dos tokens de atualização e os mecanismos de registro não foram verificados aqui.
Inspecione os metadados reais dos recursos protegidos e o servidor de autorização
associado antes de escolher um fluxo de registro.

O registro dinâmico de clientes ((DCR)) permite que um cliente se registre em um servidor de
autorização. No MCP 2026-07-28, trate-o como um comportamento de compatibilidade obsoleto.
A alternativa recomendada é um Documento de Metadados de ID do Cliente ((CIMD)): o cliente
hospeda seus metadados em uma URL HTTPS usada como seu `client_id`. O pré-registro também é
compatível. Os clientes validam o emissor da resposta de autorização, usam PKCE
e solicitam tokens para o recurso pretendido. Verifique o servidor real antes de
presumir que ele é compatível com CIMD.

### Anotações de ferramentas não são enfeite

Na sua implementação, atribua títulos úteis às ferramentas e inclua dicas aplicáveis:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, e `openWorldHint`.

os clientes podem usar essas dicas ao apresentar opções de confirmação. Elas são
dicas não confiáveis, não mecanismos de autorização ou imposição de aprovação; o servidor deve impor
suas próprias regras. Confira os requisitos de revisão atuais de cada diretório de conectores,
em vez de presumir que haja uma política universal.

### Torne impossível inventar identificadores

Copie os identificadores da plataforma de `list_connections` em vez de tentar adivinhá-los.
No seu servidor, valide esses identificadores e sua titularidade antes de alterar
ou publicar uma postagem. O comportamento de rejeição pelo fornecedor não foi verificado aqui.

Rejeite identificadores desconhecidos ou não autorizados, em vez de agir com base em um valor presumido.

### Falhe antes de publicar, com uma mensagem que indique como resolver o problema

Algumas redes exigem mídia. Valide os requisitos específicos da plataforma antes
do agendamento e retorne um erro que identifique o requisito ausente.

Por exemplo, “O Instagram exige mídia — anexe uma imagem ou um vídeo” é mais
útil do que um erro `400` genérico.

### Torne as novas tentativas seguras

Não presuma que `create_post` ou `update_post` aceite ou imponha uma chave de
idempotência: o comportamento hospedado não foi verificado. Consulte os esquemas atuais
e leia o contrato de novas tentativas do provedor. Se um tempo limite deixar incerto o resultado da publicação,
inspecione a postagem existente antes de tentar novamente, em vez de criar
outra.

Em um servidor sob seu controle, aceite uma chave de idempotência, vincule-a ao chamador e à
solicitação, rejeite reutilizações conflitantes e reproduza o resultado registrado em novas tentativas
idênticas. Teste solicitações duplicadas e simultâneas com um provedor de publicação
simulado antes de confiar nessa garantia.

### Ofereça uma forma de testar sem publicar nada

Use um ambiente de testes documentado pelo provedor ou um publicador simulado ao testar
caminhos de escrita. Uma string de destino inventada não é uma barreira de segurança; não presuma que
ela impeça a publicação.

Em um servidor sob seu controle, isole as credenciais e os destinos de teste da
produção, teste a aprovação e o tratamento de solicitações duplicadas e confirme que o
publicador não recebeu nenhuma solicitação de conta real. Não execute sondagens de mutação apenas
para descobrir se existe uma operação sem efeito que não esteja documentada.

## Pratique e confira

Usando o cenário acima, escreva uma proposta de três etapas: mostre o rascunho e o
destino a uma pessoa, registre a aprovação e, em seguida, agende o conteúdo aprovado.
Agora suponha que a chamada de agendamento exceda o tempo limite. Não envie outra solicitação de escrita às cegas:
primeiro inspecione a postagem existente e o contrato de novas tentativas do provedor. Um prompt
por si só não impõe aprovação; uma camada de políticas ou credenciais separadas precisa
impô-la.

Se uma solicitação de descoberta somente leitura falhar, consulte a documentação de autenticação e
protocolo do provedor. Não teste permissões publicando em uma
conta real. Sem um ambiente de testes documentado, faça este exercício apenas no papel.

## Resumo

- A etapa de publicação saiu do navegador e passou para a mesma conversa em que o conteúdo é escrito; começar com um rascunho mantém uma pessoa envolvida. Seja preciso ao descrever isso: um rascunho é uma convenção, não uma barreira. A mesma credencial pode agendar ou publicar, então quem precisa de uma aprovação real deve impô-la fora da superfície da ferramenta — com credenciais separadas ou uma camada de políticas diante do servidor.
- As diferenças entre redes — requisitos de mídia, encadeamento de publicações, controles de resposta — são tratadas uma vez no servidor, em vez de em cada agente que se comunica com ele.
- O fornecedor documenta integrações com vários clientes. É preciso verificar
  independentemente se uma determinada integração é compatível com a descoberta do protocolo atual ou com CIMD;
  nenhuma das duas foi verificada aqui.

## Referências

- [Servidor MCP da Publora (código-fonte)](https://github.com/publora/mcp-server)
- [Documentação da API e do MCP da Publora](https://docs.publora.com)
- [Entrada no MCP Registry: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Especificação MCP — Autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Especificação MCP — Ferramentas e anotações](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Próximos passos

- Caso opcional anterior: [Gerenciamento de APIs](./apimsample.md)
- Voltar para: [Visão geral dos estudos de caso](./README.md)
- Após os casos: [Tópicos avançados](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->