# Verificações do protocolo em JavaScript e TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## O que você vai aprender

Use esta referência opcional de nível intermediário junto com
[Testes e depuração](../../08-testing/README.md).
Ela faz parte da estimativa de 45 a 90 minutos dessa lição, sem incluir a configuração.
Você executará os testes de exemplo e, em seguida, verificará se os servidores respondem corretamente
a um cliente MCP real.

## Pré-requisitos

Conclua o [primeiro servidor em TypeScript](../../01-first-server/solution/typescript/README.md).
Para revisar ferramentas, recursos e prompts, consulte
[Conceitos básicos](../../../01-CoreConcepts/README.md).
Use Node.js 26.14.0 LTS e npm. Os comandos abaixo usam Bash ((Git Bash no
Windows) a partir da raiz do repositório. Leia o [Módulo 02](../../../02-Security/README.md)
antes de trabalhar com os exemplos de autenticação. Os testes não precisam de credenciais reais.

## Como as verificações funcionam

Cada exemplo tem suas próprias dependências. O executor compartilhado importa o SDK 2.4.0
do exemplo first-server, em vez de instalar outra cópia. O adaptador Node
é a versão 2.1.2; os exemplos que usam a extensão MCP Apps fixam a versão 2.0.4.

## Etapa 1: instalar e compilar

Instale os pacotes exatos especificados em cada arquivo de bloqueio antes de compilar. O aplicativo pai
[MCP Apps](../../15-mcp-apps/README.md) também compila `my-app` também, então ambos
precisam primeiro de seus pacotes. Execute este bloco no Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Etapa 2: testar os exemplos individualmente

Execute os próprios testes dos exemplos a partir da raiz do repositório:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Etapa 3: testar os servidores em conjunto

Execute o conjunto de testes de protocolo compartilhado uma vez, a partir da raiz do repositório:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Procure zero falhas no resumo final de testes do Node. Se o executor informar
a ausência de um pacote do SDK ou `build/index.js`, verifique qual exemplo o erro
menciona. Conclua os dois loops da etapa 1 antes de executar novamente a etapa 3.

O executor inicia nove servidores que usam entrada e saída padrão (stdio),
três destinos HTTP e um host de teste para MCP Apps. Os clientes usam a
`2026-07-28` revisão sem recorrer a uma versão mais antiga. Eles descobrem
recursos, listam e chamam ferramentas e leem recursos, modelos e prompts
quando disponíveis. Outras verificações inspecionam diretamente as mensagens: por exemplo,
uma versão não compatível retorna `-32022` e um recurso ausente retorna `-32602`.

O mesmo conjunto transpila e executa o
`02-client/client_example_typescript.ts`standalone real, além de executar o
cliente básico compilado.

As verificações HTTP abrangem cabeçalhos de roteamento, verificações locais de Host e Origin,
falhas de autenticação e verificações de token de
[autenticação simples](../../11-simple-auth/README.md):
escopo, usuário, emissor, público e expiração. Elas também verificam a
ausência de cabeçalhos de sessão do protocolo e confirmam que não há um
fluxo GET standalone.
O exercício de JWT usa nomes de arquivo fornecidos explicitamente, não o estado da conexão.
O laboratório standalone de JWT é um exercício de assinatura de token, não um servidor MCP.

Os testes do cliente de modelo simulam o provedor enquanto executam o servidor MCP real.
Não são necessárias credenciais de nuvem, implantação nem serviços pagos.
A renderização no navegador, as chamadas ao provedor em tempo real, as integrações com editores externos e a implantação em
contêineres/na nuvem exigem verificação separada.

## Inspector

Use o Inspector 2.18.0 com `--protocol-era modern`. Se um registro retornar 404
para esta versão, compile a
[versão oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
em vez de substituí-la por um pacote mais antigo. Testes do SDK não são execuções do Inspector.

O Inspector simplifica a saída que exibe. Os testes compartilhados também verificam
os campos nas mensagens originais do protocolo.

## Verifique sua compreensão

Um teste aprovado do cliente de modelo significa que seu provedor em tempo real está configurado?
Não. A resposta do modelo é simulada; o cliente ainda chama um servidor MCP
local real.

## Resumo e próxima etapa

Os testes direcionados verificam exemplos individuais. O conjunto compartilhado verifica as
mensagens trocadas entre clientes e servidores. Volte para
[Testes e depuração](../../08-testing/README.md) para planejar seu próprio teste.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->