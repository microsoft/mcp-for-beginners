# Serviço MCP de calculadora básica

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C oficial# SDK 2.4.1.

Este serviço oferece operações básicas de calculadora por meio do Model Context Protocol (MCP). Foi criado como um exemplo simples para iniciantes que estão aprendendo sobre implementações de MCP.

Para mais informações, consulte [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## O que você vai aprender

Conectar um host a uma calculadora local e inspecionar o resultado de uma ferramenta.

## Pré-requisitos e testes automatizados

Use o [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Em um clone completo do repositório, siga [as instruções de teste do .NET](../../tests/dotnet/README.md) para compilar o exemplo e executar testes unitários de aritmética e um teste rigoroso `2026-07-28` básico de stdio.
Revise a [lição do primeiro servidor](../../01-first-server/README.md).

O SDK gerencia a descoberta, os metadados por solicitação e os envelopes de resultado. O teste básico chama todas as ferramentas e verifica se a divisão por zero retorna um erro da ferramenta.

## Recursos

Este serviço de calculadora oferece os seguintes recursos:

1. **Operações aritméticas básicas**:
   - Adição de dois números
   - Subtração de um número de outro
   - Multiplicação de dois números
   - Divisão de um número por outro (com verificação de divisão por zero)

## Configuração

Para uma nova sessão do Copilot, siga a [lição do VS Code](../../04-vscode/README.md)
para adicionar um servidor do tipo **Command (stdio)** . Use `dotnet run --project` seguido de
o caminho absoluto para `03-GettingStarted/samples/csharp/src/calculator.csproj`
no seu checkout. Coloque o caminho entre aspas se ele contiver espaços.

A configuração a seguir, gerenciada pelo editor, é para o harness Local obsoleto.
Seu prompt de entrada não pode ser encaminhado ao Copilot. Consulte a
[referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
antes de reutilizá-la.

1. **Configurar um servidor MCP legado**:
   - Abra seu workspace no VS Code.
   - Crie um arquivo `.vscode/mcp.json` na pasta do seu workspace para configurar servidores MCP. Exemplo de configuração:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Será solicitado que você informe a raiz do repositório do GitHub, que pode ser obtida com o comando, `git rev-parse --show-toplevel`.

## Usar o serviço

O serviço expõe os seguintes endpoints de API por meio do protocolo MCP:

- `add(numberA, numberB)`: Adiciona dois números
- `subtract(numberA, numberB)`: Subtrai o segundo número do primeiro
- `multiply(numberA, numberB)`: Multiplica dois números
- `divide(numberA, numberB)`: Divide o primeiro número pelo segundo (com verificação de divisão por zero)
- `is_prime(number)`: Verifica se um número é primo

## Testar com o Github Copilot Chat no VS Code

1. Tente fazer uma solicitação ao serviço usando o protocolo MCP. Por exemplo, você pode pedir:
   - "Some 5 e 3"
   - "Subtraia 10 de 4"
   - "Multiplique 6 por 7"
   - "Divida 8 por 2"
   - "37854 é primo?"
2. Selecione as ferramentas do servidor de calculadora configurado no Copilot. Revise os
   detalhes da chamada da ferramenta e o resultado para confirmar que ela foi executada.


## Versão em contêiner

A solução anterior é ótima quando você tem o .NET SDK instalado e todas as dependências estão configuradas. No entanto, se quiser compartilhar a solução ou executá-la em outro ambiente, você pode usar a versão em contêiner.

1. Inicie o Docker e verifique se está em execução.
1. Em um terminal, navegue até a pasta `03-GettingStarted\samples\csharp\src` 
1. Para criar uma imagem Docker local para o serviço de calculadora, execute:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publicar uma imagem é opcional e requer um registro e o acesso apropriado.
O exemplo local não requer um envio.

## Usar a versão em Docker com a configuração legada

O exemplo a seguir `servers` e o `envFile` são gerenciados pelo editor e não constituem uma configuração nativa do Copilot. Para uma nova sessão do Copilot, adicione o comando
usando
`docker run --rm -i mcp-calculator` em vez disso. **MCP: Add Server** ao invés disso.

1. No arquivo `.vscode/mcp.json` , substitua a configuração do servidor pela seguinte:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   A `--rm` opção remove o contêiner depois que ele é encerrado, e `-i` mantém
   a entrada padrão aberta para mensagens MCP. O último argumento é a imagem local.

## Testar a versão em Docker

Na configuração legada gerenciada pelo editor, inicie o servidor usando a ação
**Iniciar** . Em uma sessão do Copilot, use o comando configurado.
Em seguida, peça à calculadora para realizar uma operação e inspecione o resultado da ferramenta.

## Solução de problemas

Se o servidor não iniciar, verifique o caminho do projeto e o .NET SDK selecionado.
Para a opção de contêiner, verifique se o Docker está em execução e se a imagem local
foi criada com sucesso.

## Verifique sua compreensão

Por que o comando Docker usa `-i`? Ele mantém a entrada padrão aberta para mensagens MCP
.

## Resumo

A calculadora local expõe ferramentas de aritmética e verificação de números primos por stdio.

## Próximos passos

Continue com [seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->