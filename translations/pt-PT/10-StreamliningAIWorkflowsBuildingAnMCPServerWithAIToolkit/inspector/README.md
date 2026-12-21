# Inspecionar os servidores do workshop

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

O MCP Inspector é um cliente opcional para listar e chamar as
capacidades de um servidor. Utilize-o com os [Labs 2–4](../README.md#learning-path) depois de
instalar o ambiente Python do módulo. Precisa do Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git e acesso ao repositório de origem e ao npm.
Mantenha o Inspector separado das dependências de execução dos servidores Python.
Este procedimento utiliza a origem oficial na revisão imutável
`20660ba5501e9a2637f46301782fdb4c595cad7e`, etiquetada `2.18.0`.

Esta compilação a partir do código-fonte evita depender da disponibilidade no registo do
pacote correspondente do Inspector. Se a revisão das dependências ou a instalação falhar, resolva esse
problema antes de continuar, em vez de substituir o Inspector por uma versão mais antiga.

## Compilar a CLI oficial

Execute a partir do diretório Module 10 no PowerShell. Se a sua cópia de trabalho do Windows
se aproximar do limite máximo de comprimento dos caminhos, utilize um caminho de cópia mais curto:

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

Conte com `2.18.0`. A revisão do código-fonte permanece fixa. As substituições explícitas de dependências locais
mantêm a versão oficial imutável 7.1.1 do cross-spawn usada no workshop
e a versão fixada do shell-quote, e atualizam o minimatch. A atualização do ficheiro de bloqueio, de âmbito restrito,
regista a integridade dos artefactos antes de `npm ci`; mantenha o
ficheiro de bloqueio local resultante. As instalações suprimem os scripts de ciclo de vida; a compilação é
um passo explícito e revisto. Não execute `npm audit fix` nem flexibilize as verificações de integridade
para fazer a configuração passar. Uma auditoria falhada ou indisponível exige revisão; não permite afirmar que está tudo em ordem.
Utilize um registo npm aprovado se o registo oficial não estiver
acessível.

## Testar os três laboratórios através de stdio

Defina `$python` para o [ambiente de validação do módulo](../README.md#install-and-test-the-complete-module).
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

A era moderna utiliza `server/discover`, não `initialize`. Conte com que o resultado no browser
inclua `MCP browser lesson`, e que o resultado meteorológico identifique
meteorologia sintética para Seattle. O Inspector normaliza os resultados da CLI e pode omitir o envelope de transporte,
`resultType: "complete"`; os testes com o SDK real verificam esse campo em bruto. O
Git/exemplo do editor
lista intencionalmente ferramentas sem conceder efeitos secundários. Os seus
[testes isolados](../lab4/code/github_mcp_server/README.md#debug-and-test)
testam a clonagem efetiva de um repositório temporário de teste e capturam o arranque do editor.

## Testar Streamable HTTP

Inicie um servidor de cada vez, utilizando o respetivo `http` comando documentado. Noutro
terminal, volte a Module 10 e defina `$inspector` e `$modern` novamente; em seguida,
execute:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Repita para os servidores do browser, meteorologia e/editor Git. Pare cada serviço de escuta
antes de reutilizar a respetiva porta. Inspecione os cabeçalhos de encaminhamento e os metadados nos
[testes HTTP com o SDK real](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); uma resposta HTTP 200, por si só,
não comprova a conformidade com o protocolo.

## Interface Web opcional e depuração visual

A compilação apenas da CLI acima não inclui a interface Web nem o iniciador. Para os compilar
a partir do mesmo código-fonte verificado, instale os respetivos subprojetos e execute os
scripts de compilação do projeto upstream:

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

Abra o URL local completo apresentado pelo Inspector, incluindo qualquer token. Mantenha o
token e o proxy privados, ligue-se ao ponto final de loopback,
liste as capacidades e invoque a ferramenta de teste. Não desative a
autenticação do Inspector nem exponha o proxy publicamente.

As substituições da interface Web são independentes das substituições da raiz porque o npm trata
esse diretório como um projeto separado. Se a interface opcional não estiver disponível,
utilize os comandos da CLI acima. Pare o iniciador e o servidor quando terminar.

## Resolução de problemas

- Se a revisão do código-fonte for diferente, pare e verifique a etiqueta e a origem de rede.
- Se uma instalação ou auditoria falhar, analise o erro de dependência ou de registo
  indicado; não ignore as verificações.
- Se o cliente não conseguir ligar-se através de HTTP, confirme que o servidor está em execução no
  URL apresentado e que nenhum outro processo está a utilizar a porta.

Regresse ao [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)ou ao
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->