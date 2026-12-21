# Verificar os exemplos Python do Módulo 03

Esta lição visa a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize CPython **3.13.17** e o SDK Python do MCP **2.3.0**.

## O que vai aprender

Utilize esta referência opcional de nível intermédio com
[Testes e depuração](../../08-testing/README.md).
Faz parte da estimativa de 45–90 minutos dessa lição, excluindo a configuração.
Executará as verificações dos exemplos Python e distinguirá o tráfego MCP real das
respostas simuladas do fornecedor.

## Pré-requisitos

Conclua o [primeiro servidor Python](../../01-first-server/solution/python/README.md)
e leia o [Módulo 02](../../../02-Security/README.md) antes dos exemplos de autorização
. Para rever clientes, ferramentas e transportes, consulte
[Conceitos essenciais](../../../01-CoreConcepts/README.md). Comece na raiz do repositório
com o ambiente virtual da lição do primeiro servidor ativo. Execute
`python --version` para confirmar o interpretador.

## Como funcionam as verificações

Uma *fixture* prepara um teste e limpa tudo no final. Estas fixtures iniciam
servidores na máquina local e geram chaves de assinatura temporárias. O fornecedor
do modelo é simulado; os pedidos aos servidores MCP são reais. Não precisa de
uma conta na nuvem nem de um token de acesso.

## Executar a suite

### Passo 1: Instalar os pacotes de teste

No ambiente ativo, execute:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Passo 2: Executar ambos os conjuntos de testes

Passe ambos os diretórios ao pytest para verificar os exemplos e a calculadora:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Uma execução bem-sucedida termina com a contagem do pytest `passed` e sem falhas. Se
o pytest não conseguir importar um pacote, utilize `python -m pip --version` para verificar o
ambiente antes de repetir o passo 1. Se um teste falhar, volte a executar o passo 2 com
`-x` para parar na primeira falha e ver o respetivo nome.

## Cobertura por raiz de exemplo

Todos os caminhos abaixo são relativos a `03-GettingStarted`. Para a terminologia dos tokens
(JWT e as chaves públicas utilizadas para verificar um), consulte
[Autenticação simples](../../11-simple-auth/README.md).
MRTR significa [pedido com várias rondas de ida e volta][mrtr]: o
servidor pode pedir mais dados ao cliente.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Raiz do exemplo | Cobertura |
| --- | --- |
| `01-first-server/solution/python` | Descoberta, ambas as ferramentas e um modelo |
| `02-client/solution/python` | Cliente iniciado fora do respetivo diretório; pesquisa de código opcional via stdio |
| `03-llm-client/solution/python` | Resultado da ferramenta devolvido a um modelo simulado |
| `05-stdio-server/solution/python` | Quatro ferramentas e argumentos inválidos |
| `06-http-streaming/solution/python` | Progresso, encaminhamento e cabeçalhos HTTP |
| `10-advanced/code/python` | Definições de ferramentas, validação e cliente |
| `11-simple-auth/code/basic/python` | Verificação de tokens e `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Assinatura de tokens; sem servidor MCP |
| `11-simple-auth/solution/python` | Verificação de tokens e `Admin.Write` |
| `16-foundry-toolbox/python` | Cabeçalho Bearer, listagem de ferramentas e metadados de aprovação com um substituto local; sem Azure |
| `samples/python` | Ferramentas da calculadora, divisão por zero e cliente |

Alguns exemplos partilham auxiliares: os dois exemplos de autenticação utilizam as mesmas
verificações de tokens.
Execute ambos os caminhos no passo 2 para exercitar o código partilhado, bem como
a calculadora. A suite também compila excertos Python de lições selecionadas
e executa offline o exemplo de testes e a calculadora Toolkit.

## Verificações de protocolo e segurança

A descoberta pergunta a um servidor o que suporta. Os clientes fixam `mode="2026-07-28"`,
enviam um `server/discover` real com
`client.session.send_discover("2026-07-28")`, validam `DiscoverResult`, e
adotam-no. Neste SDK, `session.discover()` por si só devolve o resultado sintético
em cache instalado pelo modo fixado. O fallback legado automático e um
resultado sintético não são provas de suporte moderno.
Outros testes inspecionam diretamente as mensagens. Verificam o tipo de resultado,
se os resultados podem ser reutilizados, se as listas repetidas de ferramentas mantêm a
mesma ordem e se uma versão não suportada devolve `-32022`.
Os testes exercitam as ferramentas, os recursos e os modelos de recursos. Estes
servidores não disponibilizam prompts.

As verificações HTTP exigem pedidos POST com metadados correspondentes de versão,/método,/nome e sem
inicialização legada, cabeçalhos de sessão ou fluxo GET autónomo.
Os testes de autorização distinguem credenciais em falta ou inválidas (401)
de credenciais sem autorização para a operação (403). Também
verificam assinaturas, validade, bem como o emissor e o destinatário pretendido do token.
Os testes MRTR utilizam [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), um servidor de
elicitação apenas para testes, em vez dos exemplos de Sampling removidos. Exercitam
chamadas reais via stdio e HTTP, aprovação,/recusa,/cancelamento, adulteração, expiração,
argumentos alterados, rejeição da continuação entre ferramentas e entre chamadores, e
repetição idêntica. O teste do sujeito autenticado continua a utilizar o verificador JWT real
da solução de autenticação.

## Limitações

A suite não verifica um fornecedor de modelos real, o início de sessão nem a implementação.
A fixture de teste mantém registos em memória; um reinício perde esses dados.
O estado selado não impede que uma repetição idêntica crie outro
registo. As mutações em produção precisam de idempotência duradoura, associada ao chamador, e de
autorização por operação. A fixture não é um exemplo de implementação.

Leitura adicional: [testes oficiais do SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
e [autorização](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifique a sua compreensão

Se um teste de cliente de modelo passar, que caminho verificou? O modelo simulado
pode pedir uma ferramenta e receber o respetivo resultado através de um cliente e
servidor MCP reais. Não testou a sua conta de fornecedor em produção.

## Resumo e passo seguinte

Pode utilizar as verificações locais para exercitar ferramentas, transportes e autorização
sem enviar dados a um fornecedor. Regresse a
[Testes e depuração](../../08-testing/README.md) para conceber a sua própria verificação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->