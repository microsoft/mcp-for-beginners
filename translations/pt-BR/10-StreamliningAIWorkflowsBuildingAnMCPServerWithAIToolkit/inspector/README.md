# Inspecionar os servidores do workshop

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

O MCP Inspector é um cliente opcional para listar e chamar as
capacidades. Use-o com os [Laboratórios 2–4](../README.md#learning-path) após
instalar o ambiente Python do módulo. Você precisa do Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git e acesso ao repositório de código-fonte e ao npm.
Mantenha o Inspector separado das dependências de runtime dos servidores Python.
Este procedimento usa o código-fonte oficial na revisão imutável
`20660ba5501e9a2637f46301782fdb4c595cad7e`, marcada com a tag `2.18.0`.

Esta compilação do código-fonte evita depender da disponibilidade, no registro, do pacote correspondente do
Inspector. Se a revisão ou a instalação de uma dependência falhar, resolva esse
problema antes de continuar, em vez de usar uma versão mais antiga do Inspector.

## Compile a CLI oficial

Execute no diretório Module 10, no PowerShell. Se o caminho do seu checkout no Windows
estiver próximo do limite máximo de tamanho, use um caminho de checkout mais curto:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Espere `2.18.0`. A revisão do código-fonte permanece fixa. As substituições explícitas de dependências locais
mantêm a versão oficial imutável do cross-spawn usada no workshop,
7.1.1, e a versão fixada de shell-quote, além de atualizar o minimatch. A atualização de escopo restrito
do lock registra a integridade dos artefatos antes de `npm ci`; mantenha o
arquivo de lock local resultante. As instalações suprimem os scripts de ciclo de vida; a compilação é
uma etapa explícita e revisada. Não execute `npm audit fix` nem flexibilize as verificações de integridade
para fazer a configuração funcionar. Uma auditoria com falha ou indisponível exige revisão; não permite afirmar que está tudo certo.
Use um registro npm aprovado se o registro oficial não estiver
acessível.

## Execute os três laboratórios usando stdio

Defina `$python` como [ambiente de validação do módulo](../README.md#install-and-test-the-complete-module).
Execute a partir de Module 10, não deste `inspector` diretório de documentação:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

A era moderna usa `server/discover`, não `initialize`. Espere que o resultado do navegador
inclua `MCP browser lesson`, e que o resultado do clima identifique
clima sintético para Seattle. O Inspector normaliza os resultados da CLI e pode omitir o
`resultType: "complete"`; os testes do SDK real verificam esse campo bruto. O exemplo de
Git/do editor
lista intencionalmente ferramentas sem conceder efeitos colaterais. Seus
[testes isolados](../lab4/code/github_mcp_server/README.md#debug-and-test)
realizam a clonagem efetiva de um fixture temporário e capturam a inicialização do editor.

## Execute usando Streamable HTTP

Inicie um servidor por vez usando o `http` comando documentado. Em outro
terminal, volte a Module 10 e defina `$inspector` e `$modern` novamente, depois
execute:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Repita para os servidores do navegador, do clima e do editor do/Git. Pare cada listener
antes de reutilizar a porta. Inspecione os cabeçalhos de roteamento e os metadados nos
[testes HTTP do SDK real](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); uma resposta HTTP 200, por si só,
não comprova a conformidade com o protocolo.

## Interface web opcional e depuração visual

A compilação somente da CLI acima não inclui a interface web nem o iniciador. Para compilá-los
a partir do mesmo código-fonte verificado, instale os subprojetos e execute os scripts de compilação
do projeto original:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Abra o URL local completo exibido pelo Inspector, incluindo qualquer token. Mantenha o
token e o proxy privados, conecte-se ao endpoint
de loopback, liste as capacidades e invoque a ferramenta de fixture. Não desative a
autenticação do Inspector nem exponha o proxy publicamente.

As substituições da web são independentes das substituições da raiz porque o npm trata
esse diretório como um projeto separado. Se a interface opcional não estiver disponível,
use os comandos da CLI acima. Pare o iniciador e o servidor ao terminar.

## Solução de problemas

- Se a revisão do código-fonte for diferente, pare e confira a tag e a origem na rede.
- Se uma instalação ou auditoria falhar, analise o erro de dependência ou de registro
  informado; não contorne as verificações.
- Se o cliente não conseguir se conectar por HTTP, verifique se o servidor está em execução no
  URL exibido e se nenhum outro processo está ocupando a porta.

Volte para [Laboratório 2](../lab2/README.md), [Laboratório 3](../lab3/README.md), ou
[Laboratório 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->