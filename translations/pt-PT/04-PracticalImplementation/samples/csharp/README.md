# C# calculadora através de HTTP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o SDK oficial de C# 2.4.1.

Utilize o [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) e um clone completo do repositório. Um SDK é um conjunto de ferramentas e
bibliotecas para criar software. O teste automatizado partilha um auxiliar com o
Módulo 03, pelo que não basta copiar apenas este diretório.

Esta é uma opção na [lição prática de implementação](../../README.md),
estimada em 60–120 minutos, sem contar a configuração e as transferências. Primeiro, conclua a
[primeira lição do servidor](../../../03-GettingStarted/01-first-server/README.md) lição
e aprenda a executar um projeto .NET.
Vai executar a calculadora através de HTTP, chamar as respetivas ferramentas e identificar os
controlos adicionais necessários para o acesso remoto.

Ao contrário de um servidor iniciado através da entrada e/saída (`stdio`), este exemplo
escuta localmente através de HTTP. Um transporte de rede não torna, por si só, um servidor
seguro para expor remotamente.

O `src/Calculator` projeto reutiliza as ferramentas aritméticas do exemplo anterior
e acrescenta `next_five_prime_numbers`. Utiliza `ModelContextProtocol.AspNetCore`
para processar pedidos HTTP. O auxiliar de verificação de números primos é privado, em vez de
ser exposto como ferramenta. A ferramenta de números primos aceita números iniciais até 1 000 000;
os valores superiores devolvem um erro da ferramenta. As entradas negativas iniciam a pesquisa em 2.
Cada pedido verifica, no máximo, 1 000 candidatos e suporta o cancelamento, pelo que
entradas extremas não podem desencadear uma pesquisa sem limite.

Os [projetos Aspire](https://aspire.dev/get-started/what-is-aspire/) projetos
orquestram o servidor local e disponibilizam um painel. O Aspire não é necessário
para executar a calculadora diretamente.

A descoberta permite que um cliente saiba o que o servidor suporta. O SDK trata da
descoberta e de pedidos independentes: cada pedido inclui os detalhes do protocolo e
os cabeçalhos HTTP `Mcp-Method`/`Mcp-Name` . Um cabeçalho é informação
associada a um pedido HTTP. O protocolo atual não estabelece uma
sessão ao nível da ligação.

## Compilar e testar sem Azure

Na raiz do repositório:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Os testes verificam a aritmética e utilizam um cliente do SDK oficial através de HTTP loopback,
que permanece na sua máquina. Descobrem o servidor, enumeram e chamam todas as
ferramentas e verificam os erros e os cabeçalhos HTTP. Também verificam os campos de cache, que
descrevem se um cliente pode reutilizar um resultado. O servidor não expõe
recursos nem prompts.

A suite inicia diretamente `Calculator` e, em seguida, inicia o AppHost do Aspire e
repete as verificações através do endereço HTTP atribuído.

Se estiver a utilizar um SDK portátil, defina `DOTNET_HOST_PATH` como o respetivo executável, `DOTNET_ROOT` como o diretório de instalação e acrescente esse diretório ao início do `PATH`processo atual. Os processos subordinados do Aspire invocam `dotnet`; `DOTNET_ROOT` por si só não seleciona o executável do SDK. Não altere as variáveis de ambiente de todo o sistema `PATH`.

Resumo esperado:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Para executar apenas a calculadora sem o Aspire, utilize este comando a partir deste diretório:

```shell
dotnet run --project src/Calculator --launch-profile http
```

O endereço predefinido é `http://127.0.0.1:5058/mcp`. O servidor aceita apenas nomes de anfitrião e endereços locais
configurados. Um cabeçalho `Origin` identifica o
esquema, o anfitrião e a porta da página que iniciou um pedido do navegador. Um pedido
pode omitir `Origin`; se o incluir, tem de corresponder ao esquema e ao
endereço do pedido. Esta é uma demonstração local sem autenticação. Antes de a implementar remotamente, adicione
autorização e
uma política de origem adequada. Defina `AllowedHosts` com o nome de anfitrião da implementação
em vez de `*`.

Mantenha o terminal aberto durante os testes e prima Ctrl+C para parar o servidor. Se
a porta estiver ocupada, pare o outro processo ou configure uma porta loopback diferente
e utilize essa mesma porta no cliente. Se a compilação comunicar um erro do SDK, verifique
se `dotnet --list-sdks` corresponde ao SDK necessário.

## Iniciar o servidor localmente

1. Num terminal, navegue até ao diretório `04-PracticalImplementation/samples/csharp` .
1. Execute o seguinte comando para iniciar o servidor:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   O perfil `http` não requer um certificado HTTPS. Para utilizar o perfil predefinido `https` em vez deste, confie primeiro no certificado de desenvolvimento do .NET com `dotnet dev-certs https --trust`.

1. Abra o painel do Aspire através da ligação de início de sessão apresentada no terminal.
   Na lista de **recursos** , anote o URL do ponto final de `calc-mcp`. A porta
   pode ser diferente da porta do servidor autónomo.

   ![Captura de ecrã do painel do Aspire, com a calculadora em execução e o respetivo ponto final.](../../../../../translated_images/pt-PT/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testar Streamable HTTP com o MCP Inspector

Utilize [Node.js 26.14.0](https://nodejs.org/) e a CLI do Inspector compilada a partir do código-fonte
[. Com a](../../README.md#inspector-cli-setup)calculadora autónoma
em execução, abra um segundo terminal do PowerShell, defina
`INSPECTOR_CLI` conforme descrito nessa configuração e execute:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

A listagem contém cinco ferramentas; a chamada de números primos devolve `[11,13,17,19,23]`.
Utilize o ponto final real do painel e acrescente `/mcp` se estiver a testar com o Aspire
em vez disso. Se a ligação falhar, confirme que o servidor está em execução e que a
porta corresponde.

## Testar com o GitHub Copilot Chat no VS Code

Com o servidor autónomo em execução, selecione o ambiente do Copilot no VS Code.
Execute **Chat: Abrir personalizações**, selecione **Servidores MCP**, e, em seguida, **Adicionar servidor**.
Escolha um servidor HTTP e introduza `http://127.0.0.1:5058/mcp`. Escolha o destino
raiz da área de trabalho `.mcp.json` quando essa opção for apresentada, ou **Global** >
**Copilot Global** para a sua configuração pessoal.

Em alternativa, adicione esta entrada ao objeto `mcpServers` no diretório raiz da área de trabalho
`.mcp.json` ou à configuração de utilizador do Copilot. Preserve as entradas existentes;
consulte a [referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para ver as localizações dos ficheiros e as instruções de configuração:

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

O formato mais antigo `.vscode/mcp.json` utiliza o formato gerido pelo editor `servers` para
Compatibilidade local; as definições elegíveis podem ser encaminhadas para o Copilot, mas
o ambiente do Copilot não lê esse ficheiro diretamente.

No chat, peça «3 números primos depois de 6780» e aprove a chamada da ferramenta, se
lhe for pedido. Verifique os valores devolvidos: a ferramenta devolve cinco números primos, pelo que o
assistente tem de selecionar os três primeiros. Se a ferramenta não estiver disponível, confirme
que o servidor está em execução e verifique o estado do servidor em **Servidores MCP**.
Adicionar apenas uma configuração não confirma que uma chamada de ferramenta funciona.
Também pode pedir sete números primos depois de 111, ou perguntar como dividir 24 rebuçados
igualmente por três crianças, e verificar que ferramentas o assistente utiliza.

## Considerar a implementação no Azure

Os testes locais não implementam no Azure nem executam chamadas reais à nuvem. A implementação
pode implicar custos. Configure a autorização antes de tornar esta demonstração acessível ao público
e verifique separadamente o comportamento na nuvem.

O `azure.yaml` ficheiro incluído descreve uma implementação no Azure Container Apps, mas
o exemplo local não disponibiliza autenticação nem autorização remotas.
Não o publique tal como está nem utilize como seu um URL de implementação de exemplo. Siga
a [lista de verificação da implementação remota](../../README.md#secure-a-remote-deployment),
para configurar e verificar os controlos de acesso e planear a limpeza dos recursos antes
do aprovisionamento.

## E a seguir?

**Verifique::** Um endereço HTTP autoriza um chamador a utilizar estas ferramentas? Não.
O HTTP transporta os pedidos; um servidor acessível remotamente também tem de
autenticar os chamadores e autorizar as respetivas operações.

O servidor HTTP expõe ferramentas aritméticas localmente; o HTTP, por si só, não as protege
para utilizadores remotos. Regresse ao [exercício da lição](../../README.md#exercise)
ou avance para as [boas práticas](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->