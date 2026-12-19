# Serviço MCP de calculadora básica

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o SDK oficial de C# SDK 2.4.1.

Este serviço disponibiliza operações básicas de calculadora através do Model Context Protocol (MCP). Foi concebido como um exemplo simples para principiantes que estão a aprender sobre implementações MCP.

Para mais informações, consulte o [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## O que vai aprender

Ligar um anfitrião a uma calculadora local e inspecionar o resultado de uma ferramenta.

## Pré-requisitos e testes automatizados

Utilize o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). A partir de um clone completo do repositório, siga [as instruções de teste do .NET](../../tests/dotnet/README.md) para compilar o exemplo e executar testes unitários de aritmética e um teste rigoroso de `2026-07-28` stdio.
Consulte a [lição do primeiro servidor](../../01-first-server/README.md).

O SDK trata da deteção, dos metadados por pedido e dos envelopes de resultados. O teste de verificação chama todas as ferramentas e confirma que a divisão por zero devolve um erro da ferramenta.

## Funcionalidades

Este serviço de calculadora oferece as seguintes funcionalidades:

1. **Operações aritméticas básicas**:
   - Adição de dois números
   - Subtração de um número a outro
   - Multiplicação de dois números
   - Divisão de um número por outro (com verificação da divisão por zero)

## Configuração

Para uma nova sessão do Copilot, siga a [lição do VS Code](../../04-vscode/README.md)
para adicionar um servidor de **comando (stdio)** . Utilize `dotnet run --project` seguido de
o caminho absoluto para `03-GettingStarted/samples/csharp/src/calculator.csproj`
no seu checkout. Coloque o caminho entre aspas se contiver espaços.

A seguinte configuração gerida pelo editor destina-se ao harness Local obsoleto. O respetivo pedido de entrada não pode ser encaminhado para o Copilot. Consulte a
referência de configuração
[antes de a reutilizar.](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
Configuração de um servidor MCP legado

1. **Configure um servidor MCP legado**:
   - Abra a sua área de trabalho no VS Code.
   - Crie um ficheiro `.vscode/mcp.json` na pasta da sua área de trabalho para configurar servidores MCP. Exemplo de configuração:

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

   - Ser-lhe-á pedido que introduza a raiz do repositório GitHub, que pode ser obtida através do comando, `git rev-parse --show-toplevel`.

## Utilizar o serviço

O serviço disponibiliza os seguintes pontos finais da API através do protocolo MCP:

- `add(numberA, numberB)`: Somar dois números
- `subtract(numberA, numberB)`: Subtrair o segundo número ao primeiro
- `multiply(numberA, numberB)`: Multiplicar dois números
- `divide(numberA, numberB)`: Dividir o primeiro número pelo segundo (com verificação de divisão por zero)
- `is_prime(number)`: Verificar se um número é primo

## Testar com o Github Copilot Chat no VS Code

1. Experimente enviar um pedido ao serviço através do protocolo MCP. Por exemplo, pode perguntar:
   - «Soma 5 e 3»
   - «Subtrai 10 a 4»
   - «Multiplica 6 por 7»
   - «Divide 8 por 2»
   - «37854 é primo?»
2. Selecione as ferramentas do servidor de calculadora configurado no Copilot. Consulte os
   detalhes da chamada da ferramenta e o resultado para confirmar que a ferramenta foi executada.


## Versão em contentor

A solução anterior é ótima quando tem o SDK do .NET instalado e todas as dependências estão disponíveis. No entanto, se quiser partilhar a solução ou executá-la noutro ambiente, pode utilizar a versão em contentor.

1. Inicie o Docker e certifique-se de que está em execução.
1. A partir de um terminal, navegue até à pasta `03-GettingStarted\samples\csharp\src` 
1. Para criar uma imagem Docker local para o serviço de calculadora, execute:
   ```bash
   docker build -t mcp-calculator .
   ``` 

A publicação de uma imagem é opcional e requer um registo e as permissões adequadas.
O exemplo local não requer qualquer carregamento.

## Utilizar a versão em Docker com a configuração legada

O seguinte `servers` e `envFile` exemplo é gerido pelo editor e não é uma configuração nativa do Copilot. Para uma nova sessão do Copilot, adicione o comando
utilizando
`docker run --rm -i mcp-calculator` MCP: Add Server **em vez disso.** No

1. ficheiro, substitua a configuração do servidor pelo seguinte: `.vscode/mcp.json` O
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
   sinalizador remove o contentor depois de este parar, e `--rm` mantém `-i` a entrada padrão aberta para as mensagens MCP. O último argumento é a imagem local.
   Testar a versão em Docker

## Na configuração legada gerida pelo editor, inicie o servidor através da ação

Iniciar
**. Numa sessão do Copilot, utilize o comando configurado.** Em seguida, peça à calculadora para efetuar uma operação e inspecione o resultado da ferramenta.
Resolução de problemas

## Se o servidor não iniciar, verifique o caminho do projeto e o SDK do .NET selecionado.

Para a opção de contentor, confirme que o Docker está em execução e que a imagem local
foi criada com êxito.
Verifique o que aprendeu

## Porque é que o comando Docker utiliza

? Mantém a entrada padrão aberta para as `-i`mensagens MCP.
Resumo

## A calculadora local disponibiliza ferramentas de aritmética e de verificação de números primos através de stdio.

O que se segue

## Continue com

o seu primeiro cliente [cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->