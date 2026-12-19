# Verificações de protocolo em JavaScript e TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## O que vai aprender

Utilize esta referência opcional de nível intermédio com
[Testes e depuração](../../08-testing/README.md).
Está incluída na estimativa de 45–90 minutos dessa lição, sem contar com a configuração.
Vai executar os testes de exemplo e, em seguida, verificar se os servidores respondem corretamente
a um cliente MCP real.

## Pré-requisitos

Conclua a lição [Primeiro servidor em TypeScript](../../01-first-server/solution/typescript/README.md).
Para rever ferramentas, recursos e prompts, consulte
[Conceitos fundamentais](../../../01-CoreConcepts/README.md).
Utilize Node.js 26.14.0 LTS e npm. Os comandos abaixo utilizam Bash (Git Bash no
Windows) a partir da raiz do repositório. Leia [Módulo 02](../../../02-Security/README.md)
antes de trabalhar com os exemplos de autenticação. Os testes não precisam de credenciais reais.

## Como funcionam as verificações

Cada exemplo tem as suas próprias dependências. O executor partilhado importa o SDK 2.4.0
do exemplo first-server, em vez de instalar outra cópia. O adaptador Node
é a versão 2.1.2; os exemplos que utilizam a extensão MCP Apps fixam a versão 2.0.4.

## Passo 1: Instalar e compilar

Instale os pacotes exatos indicados em cada ficheiro de lock antes de compilar. O projeto-pai
[MCP Apps](../../15-mcp-apps/README.md) também compila o launcher `my-app` por isso, ambos
precisam dos respetivos pacotes primeiro. Execute este bloco no Bash:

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

## Passo 2: Testar os exemplos individualmente

Execute os testes próprios dos exemplos a partir da raiz do repositório:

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

## Passo 3: Testar os servidores em conjunto

Execute o conjunto de testes de protocolo partilhado uma vez, a partir da raiz do repositório:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Procure zero falhas no resumo final dos testes do Node. Se o executor indicar
a ausência de um pacote do SDK ou `build/index.js`, verifique que exemplo é indicado pelo erro. Conclua os dois ciclos do passo 1 antes de voltar a executar o passo 3.
Conclua os dois ciclos do passo 1 antes de voltar a executar o passo 3.

O executor inicia nove servidores que utilizam a entrada e a saída padrão (stdio),
três destinos HTTP e um anfitrião de testes para MCP Apps. Os respetivos clientes utilizam a
`2026-07-28` revisão sem recorrer a uma versão anterior. Descobrem
funcionalidades, listam e chamam ferramentas e leem recursos, modelos e prompts
quando disponíveis. Outras verificações inspecionam diretamente as mensagens: por exemplo,
uma versão não suportada devolve `-32022` e um recurso em falta devolve `-32602`.

O mesmo conjunto de testes transpila e executa o
`02-client/client_example_typescript.ts`real, autónomo, bem como executa o cliente básico
compilado.

As verificações HTTP abrangem cabeçalhos de encaminhamento, verificações locais de Host e Origin,
falhas de autenticação e verificações de tokens de
[Autenticação simples](../../11-simple-auth/README.md):
âmbito, utilizador, emissor, audiência e expiração. Também verificam a
ausência de cabeçalhos de sessão do protocolo e confirmam que não existe um
fluxo GET autónomo.
O exercício de JWT utiliza nomes de ficheiros fornecidos explicitamente, não o estado da ligação.
O laboratório autónomo de JWT é um exercício de assinatura de tokens, não um servidor MCP.

Os testes do cliente de modelos simulam o fornecedor enquanto executam o servidor MCP real.
Não são necessárias credenciais na cloud, implementações ou serviços pagos.
A apresentação no browser, as chamadas a fornecedores em tempo real, as integrações com editores externos e a
implementação em contentor/na cloud requerem verificação separada.

## Inspector

Utilize o Inspector 2.18.0 com `--protocol-era modern`. Se um registo devolver 404
para esta versão, compile a
[versão oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
em vez de substituir por um pacote mais antigo. Os testes do SDK não são execuções do Inspector.

O Inspector simplifica os resultados que apresenta. Os testes partilhados também verificam
campos nas mensagens de protocolo originais.

## Verifique o que aprendeu

Um teste do cliente de modelos aprovado significa que o seu fornecedor em tempo real está configurado?
Não. A resposta do modelo é simulada; o cliente continua a chamar um servidor MCP local
real.

## Resumo e passo seguinte

Os testes específicos verificam os exemplos individualmente. O conjunto partilhado verifica as
mensagens trocadas entre clientes e servidores. Regresse a
[Testes e depuração](../../08-testing/README.md) para planear os seus próprios testes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->