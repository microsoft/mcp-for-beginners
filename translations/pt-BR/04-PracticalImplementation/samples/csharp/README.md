# C# calculadora via HTTP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o SDK oficial de C# 2.4.1.

Use o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) e um clone completo do repositório. Um SDK é um conjunto de ferramentas e
bibliotecas para criar software. O teste automatizado compartilha um auxiliar com
o Módulo 03, então não basta copiar apenas este diretório.

Esta é uma opção na [lição prática de implementação](../../README.md),
com duração estimada de 60 a 120 minutos, sem incluir configuração e downloads. Primeiro, conclua a lição do
[primeiro servidor](../../../03-GettingStarted/01-first-server/README.md) e aprenda a executar um projeto .NET.
Você executará a calculadora via HTTP, chamará suas ferramentas e identificará os
controles adicionais necessários para acesso remoto.
necessários para o acesso remoto.

Ao contrário de um servidor iniciado pela entrada/e saída padrão (`stdio`), este exemplo
fica em escuta local via HTTP. Um transporte de rede, por si só, não torna um servidor
seguro para exposição remota.

O `src/Calculator` projeto reutiliza as ferramentas aritméticas do exemplo anterior
e adiciona `next_five_prime_numbers`. Ele usa `ModelContextProtocol.AspNetCore`
para processar solicitações HTTP. Seu auxiliar de verificação de números primos é privado, em vez de
ser exposto como uma ferramenta. A ferramenta de números primos aceita números iniciais de até 1.000.000;
valores maiores retornam um erro da ferramenta. Entradas negativas iniciam a busca em 2.
Cada solicitação verifica no máximo 1.000 candidatos e oferece suporte a cancelamento, para que
entradas extremas não causem uma busca sem limite.

Os projetos do [Aspire](https://aspire.dev/get-started/what-is-aspire/) coordenam
o servidor local e fornecem um painel. O Aspire não é necessário
para executar a calculadora diretamente.

A descoberta permite que um cliente saiba o que o servidor oferece. O SDK cuida da
descoberta e de solicitações independentes: cada solicitação inclui detalhes do protocolo e
os cabeçalhos HTTP `Mcp-Method`/`Mcp-Name` necessários. Um cabeçalho é uma informação
anexada a uma solicitação HTTP. O protocolo atual não estabelece uma
sessão no nível da conexão.

## Compile e teste sem Azure

Na raiz do repositório:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Os testes verificam a aritmética e usam um cliente oficial do SDK via HTTP de loopback,
que permanece na sua máquina. Eles descobrem o servidor, listam e chamam todas as
ferramentas e verificam erros e cabeçalhos HTTP. Também verificam campos de cache, que
descrevem se um cliente pode reutilizar um resultado. O servidor não expõe
recursos nem prompts.

O conjunto de testes inicia `Calculator` diretamente e, em seguida, inicia o AppHost do Aspire e
repete as verificações usando o endereço HTTP atribuído a ele.

Se você estiver usando um SDK portátil, defina `DOTNET_HOST_PATH` como o executável dele, `DOTNET_ROOT` como o diretório de instalação e adicione esse diretório ao início do `PATH`processo atual. Os processos filhos do Aspire invocam `dotnet`; `DOTNET_ROOT` por si só não seleciona o executável do SDK. Não altere as configurações para todo o computador. `PATH`.

Resumo esperado:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Para executar apenas a calculadora sem o Aspire, use este comando neste diretório:

```shell
dotnet run --project src/Calculator --launch-profile http
```

O endereço padrão é `http://127.0.0.1:5058/mcp`. O servidor aceita apenas nomes e endereços Host locais
configurados. Um cabeçalho `Origin` identifica o
esquema, o host e a porta da página que iniciou uma solicitação do navegador. Uma solicitação
pode omitir `Origin`; se incluir esse cabeçalho, ele deverá corresponder ao esquema e ao
endereço da solicitação. Esta é uma demonstração local sem autenticação. Antes de implantá-la remotamente, adicione
autorização e
uma política de origem apropriada. Defina `AllowedHosts` com o nome do host da sua implantação
em vez de `*`.

Mantenha o terminal aberto durante os testes e pressione Ctrl+C para parar o servidor. Se
a porta estiver ocupada, pare o outro processo ou configure outra porta de
loopback e use essa mesma porta no cliente. Se a compilação informar um erro
de SDK, verifique `dotnet --list-sdks` se o SDK necessário está instalado.

## Inicie o servidor localmente

1. Em um terminal, navegue até o diretório `04-PracticalImplementation/samples/csharp` do projeto.
1. Execute o comando a seguir para iniciar o servidor:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   O perfil `http` não exige um certificado HTTPS. Para usar o perfil padrão `https` em vez dele, primeiro confie no certificado de desenvolvimento do .NET com `dotnet dev-certs https --trust`.

1. Abra o painel do Aspire usando o link de login exibido no terminal.
   Na lista de **Recursos** , anote a URL do endpoint de `calc-mcp`. A porta
   pode ser diferente da porta do servidor independente.

   ![Captura de tela do painel do Aspire mostrando a calculadora em execução e seu endpoint.](../../../../../translated_images/pt-BR/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Teste o Streamable HTTP com o MCP Inspector

Use [Node.js 26.14.0](https://nodejs.org/) e a CLI do Inspector compilada a partir do código-fonte
[. Com a calculadora independente](../../README.md#inspector-cli-setup)em execução, abra outro terminal do PowerShell, defina
conforme descrito nessa configuração e execute:
`INSPECTOR_CLI` A listagem contém cinco ferramentas; a chamada para números primos retorna

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

. Use o endpoint real do painel e acrescente `[11,13,17,19,23]`.
se estiver testando o Aspire `/mcp` . Se a conexão falhar, confirme se o servidor está em execução e se a
porta corresponde.
Teste com o GitHub Copilot Chat no VS Code

## Com o servidor independente em execução, selecione o ambiente do Copilot no VS Code.

Execute
Chat: Abrir personalizações **, selecione**, Servidores MCP **e depois**, Adicionar servidor **. Escolha um servidor HTTP e informe**.
. Escolha o destino `http://127.0.0.1:5058/mcp`na raiz do espaço de trabalho
quando essa opção for oferecida, ou `.mcp.json` Global **Copilot Global** >
**para sua configuração pessoal.** Como alternativa, adicione esta entrada ao objeto

no espaço de trabalho na raiz `mcpServers` ou à configuração do usuário do Copilot. Preserve as entradas existentes;
`.mcp.json` consulte a
referência de configuração [para ver os locais dos arquivos e as instruções de configuração:](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
O formato mais antigo

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

usa o formato gerenciado pelo editor `.vscode/mcp.json` para `servers` compatibilidade local; definições elegíveis podem ser encaminhadas ao Copilot, mas
o ambiente do Copilot não lê esse arquivo diretamente.
No chat, peça “3 números primos depois de 6780” e aprove a chamada da ferramenta, se

solicitado. Confira os valores retornados: a ferramenta retorna cinco números primos, então o
assistente deve selecionar os três primeiros. Se a ferramenta não estiver disponível, confirme se
o servidor está em execução e verifique o status do servidor em
Servidores MCP **.**.
Adicionar apenas uma configuração não confirma que uma chamada de ferramenta funciona.
Você também pode pedir sete números primos depois de 111 ou perguntar como dividir 24 balas
igualmente entre três crianças e verificar quais ferramentas o assistente usa.

## Considere a implantação no Azure

Os testes locais não implantam no Azure nem executam chamadas reais na nuvem. A implantação
pode gerar custos. Configure a autorização antes de tornar esta demonstração acessível
publicamente e verifique o comportamento na nuvem separadamente.

O arquivo `azure.yaml` incluído descreve uma implantação no Azure Container Apps, mas
o exemplo local não oferece autenticação nem autorização remotas.
Não o publique como está nem use como seu um URL de exemplo de implantação. Siga
a [lista de verificação para implantação remota](../../README.md#secure-a-remote-deployment),
para configurar e verificar os controles de acesso e planejar a limpeza dos recursos antes do
provisionamento.

## Qual é o próximo passo?

**Verifique::** Um endereço HTTP autoriza alguém a usar essas ferramentas? Não.
O HTTP transporta as solicitações; um servidor acessível remotamente também precisa
autenticar os usuários e autorizar suas operações.

O servidor HTTP expõe ferramentas aritméticas localmente; o HTTP, por si só, não as protege
para usuários remotos. Volte ao exercício da [lição](../../README.md#exercise)
ou continue para as [práticas recomendadas.](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->