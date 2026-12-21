# Verifique os exemplos de Python do Módulo 03

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** e o SDK Python do MCP **2.3.0**.

## O que você aprenderá

Use esta referência opcional e intermediária com
[Testes e depuração](../../08-testing/README.md).
Ela faz parte da estimativa de 45–90 minutos daquela lição, sem contar a configuração.
Você executará as verificações dos exemplos em Python e distinguirá o tráfego real do MCP das
respostas simuladas do provedor.

## Pré-requisitos

Conclua [Primeiro servidor Python](../../01-first-server/solution/python/README.md)
e leia [Módulo 02](../../../02-Security/README.md) antes dos exemplos de autorização
. Para relembrar clientes, ferramentas e transportes, consulte
[Conceitos básicos](../../../01-CoreConcepts/README.md). Comece na
raiz do repositório, com o ambiente virtual da lição do primeiro servidor ativo. Execute
`python --version` para confirmar o interpretador.

## Como as verificações funcionam

Um *fixture* prepara um teste e faz a limpeza depois. Esses fixtures iniciam
servidores na máquina local e geram chaves de assinatura temporárias. O provedor
de modelo é simulado; as solicitações aos servidores MCP são reais. Você não precisa de
uma conta na nuvem nem de um token de acesso.

## Execute a suíte

### Etapa 1: Instale os pacotes de teste

No ambiente ativo, execute:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Etapa 2: Execute os dois conjuntos de testes

Passe os dois diretórios para o pytest para verificar os exemplos e a calculadora:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Uma execução bem-sucedida termina com a contagem do pytest `passed` e nenhuma falha. Se
o pytest não conseguir importar um pacote, use `python -m pip --version` para verificar o
ambiente antes de repetir a etapa 1. Se um teste falhar, execute novamente a etapa 2 com
`-x` para interromper na primeira falha e ver o nome dela.

## Cobertura por diretório de exemplo

Todos os caminhos abaixo são relativos a `03-GettingStarted`. Para a terminologia de tokens
((JWT e as chaves públicas usadas para verificar um deles)), consulte
[Autenticação simples](../../11-simple-auth/README.md).
MRTR significa [solicitação com várias trocas][mrtr]: o
servidor pode pedir mais informações ao cliente.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Diretório de exemplo | Cobertura |
| --- | --- |
| `01-first-server/solution/python` | Descoberta, as duas ferramentas e um template |
| `02-client/solution/python` | Cliente iniciado fora do próprio diretório; consulta opcional de código por stdio |
| `03-llm-client/solution/python` | Resultado da ferramenta retornado a um modelo simulado |
| `05-stdio-server/solution/python` | Quatro ferramentas e argumentos inválidos |
| `06-http-streaming/solution/python` | Progresso, roteamento e cabeçalhos HTTP |
| `10-advanced/code/python` | Definições de ferramentas, validação e cliente |
| `11-simple-auth/code/basic/python` | Verificação de tokens e `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Assinatura de tokens; nenhum servidor MCP |
| `11-simple-auth/solution/python` | Verificação de tokens e `Admin.Write` |
| `16-foundry-toolbox/python` | Cabeçalho Bearer, listagem de ferramentas e metadados de aprovação contra um substituto local; sem Azure |
| `samples/python` | Ferramentas de calculadora, divisão por zero e cliente |

Alguns exemplos compartilham auxiliares: os dois exemplos de autenticação usam as mesmas
verificações de tokens.
Execute os dois caminhos na etapa 2 para exercitar o código compartilhado e também
a calculadora. A suíte também compila trechos de Python de algumas lições
e executa offline o exemplo de testes e a calculadora do Toolkit.

## Verificações de protocolo e segurança

A descoberta pergunta a um servidor quais recursos ele oferece. Os clientes fixam `mode="2026-07-28"`,
enviam um `server/discover` real
`client.session.send_discover("2026-07-28")`e o validam `DiscoverResult`, e
o adotam. Neste SDK, `session.discover()` sozinho retorna o resultado sintético
armazenado em cache pelo modo fixado. O fallback automático para versões legadas e um
resultado sintético não comprovam o suporte moderno.
Outros testes inspecionam as mensagens diretamente. Eles verificam o tipo do resultado,
se os resultados podem ser reutilizados, se as listagens repetidas de ferramentas permanecem na
mesma ordem e se uma versão não compatível retorna `-32022`.
Os testes exercitam as ferramentas, os recursos e os templates de recursos. Esses
servidores não oferecem prompts.

As verificações HTTP exigem solicitações POST com metadados correspondentes de versão/método/e nome, sem
inicialização legada, cabeçalhos de sessão ou fluxo GET independente.
Os testes de autorização distinguem credenciais ausentes ou inválidas (401)
de credenciais sem permissão para a operação (403). Eles também
verificam assinaturas, validade e o emissor e destinatário pretendido do token.
Os testes de MRTR usam [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), um servidor de elicitação exclusivo para testes,
em vez dos exemplos de Sampling removidos. Eles exercitam
chamadas reais por stdio e HTTP, aprovação/recusa/cancelamento, adulteração, expiração,
argumentos alterados, rejeição de continuações entre ferramentas e entre chamadores e
reprodução idêntica. O teste de sujeito autenticado ainda usa o verificador JWT
real da solução de autenticação.

## Limitações

A suíte não verifica um provedor de modelos real, login nem implantação.
O fixture de teste mantém os registros na memória; uma reinicialização os apaga.
O estado selado não impede que uma reprodução idêntica crie outro
registro. As mutações em produção precisam de idempotência durável vinculada ao chamador e
autorização por operação. O fixture não é um exemplo de implantação.

Para saber mais: [testes oficiais do SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
e [autorização](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifique sua compreensão

Se um teste do cliente de modelo passar, qual caminho ele verificou? O modelo simulado
pode solicitar uma ferramenta e receber seu resultado por meio de um cliente e
servidor MCP reais. Ele não testou sua conta de provedor ativa.

## Resumo e próxima etapa

Você pode usar as verificações locais para exercitar ferramentas, transportes e autorização
sem enviar dados a um provedor. Volte a
[Testes e depuração](../../08-testing/README.md) para criar sua própria verificação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->