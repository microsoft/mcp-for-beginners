# Primeiro servidor .NET

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C# SDK oficial 2.4.1.

Execute um servidor .NET local que disponibiliza uma ferramenta de adição.

## O que vai aprender

Iniciar o servidor através de stdio e inspecionar a respetiva ferramenta.

## Pré-requisitos

Utilize o [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Para o Inspector 2.18.0, instale o [Node.js 26.14.0 LTS](https://nodejs.org/).
Execute os comandos abaixo a partir deste diretório.
Consulte a [lição do primeiro servidor](../../README.md).

O SDK trata de `server/discover`, dos metadados de versão e capacidades por pedido, e dos `resultType` campos. O teste automatizado fixa a versão do protocolo para que não haja uma regressão silenciosa para um handshake mais antigo.

## -1- Instalar as dependências

```bash
dotnet restore
```

## -2- Executar o exemplo

```bash
dotnet run
```

O servidor utiliza o transporte stdio: aguarda que um cliente se ligue através do stdin e escreve as mensagens de registo no stderr. Prima `Ctrl+C` para o parar.

## -3- Testar o exemplo

O inspector inicia a sua própria cópia do servidor, pelo que não precisa de manter em execução o servidor do passo 2. Execute o seguinte comando:

Compile primeiro e, em seguida, inicie o servidor compilado para que o restauro dos pacotes ou a saída da compilação não interfiram com o protocolo:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Isto deverá iniciar um servidor Web com uma interface visual que lhe permite testar o exemplo.

Quando o servidor estiver ligado, experimente listar as ferramentas e executar `add`, com os argumentos 2 e 4; deverá ver `Sum 6` no resultado.

### Testar no modo CLI

Pode iniciá-lo diretamente no modo CLI executando o seguinte comando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

A lista deverá incluir `add` e os respetivos argumentos inteiros `a` e `b`. As
respostas completas incluem campos do protocolo, como `resultType`, `ttlMs`, e
`cacheScope`. Os registos do servidor também podem aparecer no stderr.

> [!NOTE]
> O método C# é chamado `Add`, mas o MCP C# SDK publica os nomes das ferramentas em snake_casesnake_case `add`.

Para invocar uma ferramenta, escreva:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

O resultado da ferramenta deverá conter `Sum 3`.

> [!TIP]
> Leia mais sobre o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Teste automatizado do protocolo

A partir de uma cópia completa do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). Estas compilam este servidor e verificam a descoberta, a listagem de ferramentas, `add`, e a rejeição de uma versão de protocolo não suportada.

Se o seu registo npm não incluir a versão fixada do Inspector, as
instruções de teste ligadas explicam como o compilar a partir do código-fonte. Mantenha
`--protocol-era modern` para evitar a predefinição legada da CLI.

## Resolução de problemas

Se o Inspector não conseguir iniciar o servidor, confirme que `dotnet build` foi concluído e que
o DLL compilado existe no caminho indicado acima.

## Verifique o que aprendeu

Por que motivo deve compilar antes de iniciar o Inspector? Iniciar o servidor compilado evita
que a saída da compilação seja escrita no fluxo do protocolo stdio.

## Resumo

O Inspector inicia o servidor e chama a respetiva ferramenta de adição através de stdio.

## O que se segue

Continue com [o seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->