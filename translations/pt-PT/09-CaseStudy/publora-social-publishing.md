# Estudo de caso: Publicar em redes sociais a partir de um agente com um servidor MCP remoto

> **Aviso legal:** Vários serviços e projetos de código aberto permitem publicar em redes sociais, e uma equipa também poderia integrar diretamente a API de cada rede. O cenário abaixo é apresentado como um exemplo prático de como um **servidor MCP remoto com capacidade de escrita** pode ser concebido e utilizado. A Publora é um serviço comercial com um plano gratuito; os padrões aqui descritos aplicam-se a qualquer servidor MCP que execute ações irreversíveis em nome de um utilizador.

## Descrição geral

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Duração:** 20–40 minutos, sem contar com a configuração da conta.
Conclua o [estudo de caso da documentação](./docs-mcp/README.md) e reveja a
[segurança](../02-Security/README.md). Este é um exercício teórico;
não requer uma conta Publora nem acesso a uma rede social.

Uma ferramenta com *capacidade de escrita* altera dados ou executa uma ação externa. Um rascunho
não é o mesmo que um mecanismo de aprovação obrigatório. *Idempotência* significa que a repetição
do mesmo pedido produz o efeito pretendido apenas uma vez, nos termos de um contrato documentado.
OAuth é uma forma de um utilizador conceder a uma aplicação acesso limitado sem
partilhar uma palavra-passe. O PKCE (Proof Key for Code Exchange) ajuda a proteger um
código de autorização OAuth contra interceção.

## Objetivos de aprendizagem

- Distinguir um rascunho de um limite de aprovação imposto pelo servidor.
- Identificar um comportamento seguro quando o resultado de um pedido de publicação é incerto.

As capacidades do produto abaixo são atribuídas ao
[README na revisão baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
O snapshot do código-fonte e o serviço alojado são diferentes. O protocolo, a publicação, as
tentativas e o comportamento dos testes no serviço alojado não foram verificados aqui; nenhuma das
versões está aqui confirmada como implementação da especificação MCP 2026-07-28.

Um agente pode redigir uma publicação para várias redes, cada uma com a sua própria API e
regras para conteúdos multimédia. Uma ferramenta de publicação pode executar o passo seguinte, mas uma chamada incorreta
pode tornar o conteúdo público. Este estudo de caso centra-se nas salvaguardas para essa escrita.

## Cenário

Uma pequena equipa de relações com programadores redige publicações num agente (Claude, VS Code, Cursor — o cliente não importa). Pretendem que o agente:

- veja que contas de redes sociais a equipa ligou,
- redija uma publicação e a mantenha como rascunho para aprovação humana,
- anexe uma imagem,
- a agende para várias redes numa hora escolhida,
- e, mais tarde, indique o respetivo desempenho.

É fundamental que pretendam que o agente seja *incapaz* de publicar acidentalmente enquanto ainda estão a experimentar.

## Ferramentas utilizadas

- [Servidor MCP da Publora](https://github.com/publora/mcp-server) — o fornecedor
  documenta um serviço alojado Streamable HTTP com ferramentas de publicação, agendamento,
  conteúdos multimédia e contas. O README atual indica que as estatísticas do LinkedIn
  estão disponíveis através da respetiva API REST, **não** através do MCP alojado. As listagens nos registos e os
  nomes das ferramentas não provam a conformidade com o protocolo nem a segurança da autorização.

## Fluxo de trabalho conceptual

A sequência abaixo descreve um fluxo de trabalho pretendido, não uma execução alojada
verificada. Verifique os esquemas e as permissões atuais das ferramentas antes de confiar em
qualquer operação. Para esta lição, não ligue uma conta nem publique nada.

1. **Ligar o servidor.** O fornecedor documenta o início de sessão através do navegador para clientes
   OAuth compatíveis e chaves de API para outros ambientes. A execução sem interface gráfica não significa, por si só, que o OAuth não seja suportado. Verifique as capacidades reais do cliente e do
   servidor; não inclua credenciais em configurações submetidas ao controlo de versões.
   As credenciais devem ser mantidas fora das configurações submetidas ao controlo de versões.
2. **Listar ligações.** O agente chama `list_connections` e recebe as contas ligadas, juntamente com os respetivos identificadores.
3. **Redigir.** O agente chama `create_post` *sem* uma hora agendada. A publicação é guardada como rascunho — nada é publicado.
4. **Anexar conteúdo multimédia.** Os URLs públicos das imagens são transmitidos na mesma chamada; o servidor transfere-as e valida-as.
5. **Agendar.** Após a aprovação humana, `update_post` define o estado como agendado, com uma hora no formato ISO 8601.
6. **Avaliar.** Descubra as ferramentas de estatísticas disponíveis para a sua rede.
   O fornecedor documenta `post_stats` para contas Mastodon e Bluesky compatíveis;
   consulte a documentação da respetiva API REST para obter estatísticas do LinkedIn, em vez de presumir
   que a ferramenta MCP mais antiga `linkedin_post_stats` ainda existe no serviço alojado.

## Exemplo de pedido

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

As lições abaixo são requisitos de conceção a avaliar numa integração com capacidade de escrita,
não afirmações de que o comportamento do fornecedor, que não foi executado, tenha sido verificado.

### Descoberta aberta, execução autenticada

Uma implementação pode disponibilizar publicamente os esquemas das ferramentas e exigir autorização
para a execução, ou pode proteger ambos. Não presuma que a Publora permite o acesso
anónimo `tools/list`: o snapshot do código-fonte publicado verifica uma chave de API antes de processar
pedidos MCP
([código-fonte](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Para uma implementação que utilize o protocolo atual, use metadados por pedido e
`server/discover`, não um `initialize` handshake. Para operações protegidas por OAuth,
siga os requisitos da especificação atual relativos a `401` desafio, metadados do recurso protegido
e descoberta do servidor de autorização. A descoberta aberta é uma opção de implementação,
não uma autorização para invocar uma ferramenta.

### Registo: registo dinâmico de clientes e a alternativa

O fornecedor documenta o início de sessão OAuth através do navegador, mas os metadados alojados, o PKCE,
o comportamento dos tokens de atualização e os mecanismos de registo não foram verificados aqui.
Inspecione os metadados reais do recurso protegido e o servidor de autorização associado
antes de escolher um fluxo de registo.

O registo dinâmico de clientes ((DCR)) permite que um cliente se registe num servidor de autorização. Na especificação MCP 2026-07-28, considere-o um comportamento de compatibilidade obsoleto.
A alternativa recomendada é um Documento de Metadados do ID do Cliente
(CIMD) (: o cliente)aloja os respetivos metadados num URL HTTPS utilizado como seu
. Também é possível `client_id`o pré-registo. Os clientes validam o emissor da resposta de autorização, usam PKCE,
e pedem tokens para o recurso pretendido. Verifique o servidor real antes de
presumir que suporta CIMD.
Verifique se o servidor real suporta CIMD.

### As anotações das ferramentas não são decorativas

Na sua implementação, atribua às ferramentas títulos úteis e indicações aplicáveis:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, e `openWorldHint`.

Os clientes podem usar estas indicações ao apresentar opções de confirmação. São
indicações não fiáveis, não mecanismos de autorização ou de imposição de aprovação; o servidor tem de impor
as suas próprias regras. Consulte os requisitos de revisão atuais de cada diretório de conectores,
em vez de presumir a existência de uma política universal.

### Torne impossível inventar identificadores

Copie os identificadores da plataforma a partir de `list_connections` em vez de tentar adivinhá-los.
No seu servidor, valide esses identificadores e a respetiva titularidade antes de alterar
ou publicar uma publicação. O comportamento de rejeição do lado do fornecedor não foi verificado aqui.

Rejeite identificadores desconhecidos ou não autorizados em vez de agir com base num valor adivinhado.

### Falhe antes de publicar, com uma mensagem útil

Algumas redes exigem conteúdos multimédia. Valide os requisitos específicos da plataforma antes de
agendar e devolva um erro que identifique o requisito em falta.

Por exemplo, «O Instagram exige conteúdo multimédia — anexe uma imagem ou um vídeo» é mais
útil do que um erro `400` genérico.

### Torne as tentativas seguras

Não presuma que `create_post` ou `update_post` aceita ou impõe uma chave de
idempotência: o comportamento no serviço alojado não foi verificado. Consulte os esquemas atuais
e leia o contrato de novas tentativas do fornecedor. Se um tempo limite deixar incerto o resultado de uma publicação,
inspecione a publicação existente antes de tentar novamente, em vez de criar
outra.

Num servidor que controla, aceite uma chave de idempotência, associe-a ao autor da chamada e ao
pedido, rejeite a reutilização com conflitos e reproduza o resultado registado em
novas tentativas idênticas. Teste pedidos duplicados e simultâneos com um fornecedor de publicação
simulado antes de confiar nessa garantia.

### Disponibilize uma forma de testar sem publicar nada

Use um ambiente de testes documentado pelo fornecedor ou um publicador simulado ao testar os
percursos de escrita. Uma cadeia de destino inventada não é um limite de segurança; não presuma que
impede a publicação.

Num servidor que controla, isole as credenciais e os destinos de teste dos de
produção, teste o tratamento das aprovações e dos pedidos duplicados e confirme que o
publicador não recebeu nenhum pedido dirigido a uma conta real. Não execute testes de mutação apenas
para descobrir se existe uma operação sem efeitos que não esteja documentada.

## Praticar e verificar

Com base no cenário acima, escreva uma proposta em três passos: mostrar o rascunho e o
destino a uma pessoa, registar a aprovação e, em seguida, agendar o conteúdo aprovado.
Agora imagine que a chamada de agendamento excede o tempo limite. Não envie cegamente uma segunda operação de escrita:
inspecione primeiro a publicação existente e o contrato de novas tentativas do fornecedor. Um pedido
por si só não impõe a aprovação; uma camada de políticas ou credenciais separadas têm de
a impor.

Se um pedido de descoberta só de leitura falhar, consulte a documentação de autenticação e de
protocolo do fornecedor. Não teste as permissões publicando numa conta
real. Sem um ambiente de testes documentado, mantenha este exercício teórico.

## Resumo

- O passo de publicação passou do navegador para a mesma conversa em que o conteúdo é escrito, e começar por um rascunho mantém uma pessoa envolvida. Seja rigoroso quanto ao que isso significa: um rascunho é uma convenção, não um limite. As mesmas credenciais podem agendar ou publicar, por isso, quem precisar de um verdadeiro mecanismo de aprovação terá de o impor fora da interface da ferramenta — com credenciais separadas ou uma camada de políticas diante do servidor.
- As diferenças entre redes — requisitos de conteúdos multimédia, encadeamento de publicações, controlos de resposta — são tratadas uma vez no servidor, em vez de em cada agente que comunica com ele.
- O fornecedor documenta integrações com vários clientes. É necessário verificar
  de forma independente se uma determinada integração suporta a descoberta do protocolo atual ou CIMD;
  nenhuma das duas opções foi verificada aqui.

## Referências

- [Servidor MCP da Publora (código-fonte)](https://github.com/publora/mcp-server)
- [Documentação da API e do MCP da Publora](https://docs.publora.com)
- [Entrada no registo MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Especificação MCP — Autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Especificação MCP — Ferramentas e anotações](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## O que se segue

- Estudo de caso opcional anterior: [Gestão de APIs](./apimsample.md)
- Voltar a: [Visão geral dos estudos de caso](./README.md)
- Depois dos estudos de caso: [Tópicos avançados](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->