# Evidências de validação do Módulo 07

**Verificado:** 2026-12-03. **Âmbito:** código-fonte em inglês e novo Python local
amostra em `07-LessonsfromEarlyAdoption` apenas. Este registo não certifica
outros módulos, cópias traduzidas, servidores externos ou implementações em produção.

## Resultado

O servidor e o cliente Python de substituição são executados com o pacote oficial
`mcp==2.3.0` do pacote. **Nove testes de integração passaram** depois de repor
as dependências diretas fixadas num ambiente limpo. Exercitam subprocessos stdio reais e pedidos modernos não processados, não um SDK simulado.
Exercitam subprocessos stdio reais e pedidos modernos não processados, não um SDK simulado.

Os três cenários empresariais são ilustrativos. Os resultados de clientes anteriormente afirmados e as garantias de conformidade não eram sustentados por evidências nos
artigos e foram removidos. Os resultados reais dos clientes continuam
por verificar **NÃO VERIFICADO**.

## Evidências das conclusões e substituições

As ligações para as fontes originais abaixo estão fixadas na versão de referência analisada,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, e não numa ramificação em constante alteração.

| Conclusão | Evidências originais | Resolução e evidências |
| --- | --- | --- |
| 07-01: Adotantes e resultados numéricos sem fontes | [Resultado de apoio](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) afirma uma redução de 30% nos custos e uma melhoria de 45% na consistência; [resultado financeiro](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) afirma implementações 40% mais rápidas. Nenhum estudo, atribuição a clientes, conjunto de dados ou método de medição acompanha esses valores. | **NÃO VERIFICADO**, não são resultados medidos. [README.md](README.md) identifica agora os cenários inventados, preserva as lições do domínio e especifica como os resultados poderiam ser medidos. Não são afirmados valores de desempenho substitutos. |
| 07-02: O fragmento Python não é um exemplo executável do SDK oficial | [As importações e os manipuladores originais](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) utilizam `modelcontextprotocol.create_server`, `ServerConfig`, e manipuladores da aplicação não definidos. No ambiente limpo do SDK oficial, `find_spec("modelcontextprotocol")` foi devolvido `None`; `mcp.server.mcpserver.MCPServer` importado com êxito. | Substituído por [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) e [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), com base no [exemplo oficial de registo](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), além de testes stdio reais. |
| 07-03: O fragmento de cuidados de saúde e a garantia de conformidade não têm uma base executável | [O fragmento C# original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) utiliza `MCPHostClient`, `EncryptionLevel.Medical`, e `HIPAACompliantAuthProvider` sem uma implementação do projeto do pacote, e depois afirma conformidade total com a HIPAA./Substituído por uma ferramenta de referência sintética para cuidados de saúde que foi executada. A utilidade clínica e a conformidade continuam | Substituído por uma ferramenta de referência sintética para cuidados de saúde que foi executada. A utilidade clínica e a conformidade continuam **NÃO VERIFICADO**; não foi feita qualquer avaliação clínica ou jurídica. Não se afirma que o fragmento removido tenha sido compilado. |
| 07-04: O fragmento financeiro não tem uma implementação executável | [O fragmento Java original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) faz referência a `org.mcp`, `SOCCompliantAccessControl`, e a fornecedores específicos da aplicação sem código-fonte ou manifesto de compilação. | Substituído por aritmética decimal limitada através de MCP. Os testes abrangem um resultado conhecido, probabilidades zero/probabilidades completas e recuperação, exposição máxima, arredondamento de meio cêntimo e dados de entrada inválidos. A compilação Java do fragmento antigo está **NÃO VERIFICADO**; não existia um projeto Java completo neste módulo. |
| 07-05: Os exemplos reconstruídos de Playwright e Azure não são implementações executáveis dos editores | [O código de navegador original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) utiliza `createServer` de `modelcontextprotocol`; [A secção Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) apresenta alojamento gerido e um `mcp.microsoft.com/v1` recurso personalizado sem implementação. | Substituído por ligações para as fontes dos editores e limites concretos de experimentação. A [fonte do Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifica o respetivo pacote real. A [fonte do Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) distingue ferramentas de serviço de alojamento remoto. Nenhuma das implementações externas foi executada. |
| 07-06: As instruções de configuração incluem pacotes incompatíveis e orientações desatualizadas sobre anfitriões | [O guia original do fornecedor](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) encaminha a configuração do VS Code para `settings.json`; as linhas 278, 319 e 338 incluem nomes antigos dos pacotes MarkItDown, Playwright e Dev Box. | [O guia revisto](microsoft-mcp-servers.md) liga às orientações atuais para anfitriões e a evidências fixadas dos editores. As identidades corretas documentadas são Python `markitdown-mcp`, npm `@playwright/mcp`e o nome indicado no diretório `@microsoft/devbox-mcp`. A instalação continua **NÃO VERIFICADO**; os comandos de um clique sem versões fixadas foram removidos em vez de serem substituídos sem indicação. |
| 07-07: O comando antigo do Foundry não corresponde às orientações atuais para o serviço | [A configuração original do Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) instala a implementação experimental baseada em Git. | O [aviso do editor](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) assinala explicitamente essa informação como desatualizada e encaminha os leitores para uma pré-visualização remota. O guia preserva agora essa distinção. A disponibilidade da pré-visualização e o suporte do protocolo continuam **NÃO VERIFICADO**. |
| 07-08: As descrições de servidores externos exageram a compatibilidade e os resultados | [A descrição geral original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) afirma impacto no mundo real sem medições; a [anedota sobre o navegador](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) afirma que um teste gerado passou à primeira execução sem um artefacto executável. | Todas as integrações externas têm agora um limite explícito de **NÃO VERIFICADO** execução do protocolo/. As descrições das fontes não são resultados de descoberta, certificações de segurança nem evidências de produtividade medida. A atribuição indisponível a um blogue SQL e as anedotas sem suporte foram removidas. |

Estas são conclusões sobre a documentação e a reprodutibilidade das amostras. Este registo
não divulga informações privadas sobre vulnerabilidades nem afirma ser uma avaliação de segurança
exaustiva.

## Fontes e verificações de versões

O [URL da especificação mais recente](https://modelcontextprotocol.io/specification/latest)
redirecionou para `2026-07-28.md` durante esta análise. O
[registo de alterações versionado](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
define pedidos sem estado, descoberta, metadados dos resultados, campos de cache e
alterações nos códigos de erro utilizados pelos testes.

A etiqueta oficial do SDK de Python `v2.3.0` foi resolvida através da API de referência Git do GitHub
para a confirmação `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
O pacote instalado indicou a versão `2.3.0`. As ligações para as fontes relativas ao registo, aos pedidos, à
descoberta e à adoção encontram-se no [README da amostra](samples/python/README.md).
Os dados de teste do domínio e a fórmula são código didático original.

As descrições das capacidades externas foram verificadas com base nestas fontes dos editores:

| Repositório do editor | Revisão analisada | Fonte |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Diretório](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) e [README do Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README do MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Aviso de descontinuação](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

As descrições de Dev Box, SQL e Microsoft 365 Agents Toolkit são atribuídas
ao diretório da Microsoft, e não a uma análise das respetivas implementações.
Não se afirma ter executado nenhuma das dez integrações externas.

## Reproduzir as verificações locais

A partir da raiz do repositório no PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Na execução registada, o ambiente virtual foi colocado no armazenamento de artefactos da sessão
em vez de ser submetido ao repositório. Os comandos utilizaram o executável Python absoluto desse
ambiente; a versão com caminho relativo acima corresponde ao
fluxo de trabalho equivalente para contribuidores.

| Verificação | Resultado observado |
| --- | --- |
| Tempo de execução | Windows x64, CPython `3.13.17` |
| Reposição de dependências num ambiente limpo | Código de saída 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Código de saída 0; `No broken requirements found.` |
| Compilação de Python | Código de saída 0 |
| Pytest | Código de saída 0; `9 passed` |
| Cliente documentado | Código de saída 0; campos observados abaixo |
| Lint de Markdown | Código de saída 0; CLI `0.24.2`, motor `0.42.2` |

Campos do cliente observados (excerto, não o resultado completo):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Os [testes de integração](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) demonstram:

- Descoberta real no servidor com a colocação em cache desativada, seguida de verificações tipadas
  de capacidades, ferramentas, recursos e pedidos.
- Ambos os tópicos de apoio e marcadores de revisão humana, o conjunto de dados fixo de cuidados de saúde,
  e o `"12.00"` resultado de perda esperada.
- Cinco casos-limite financeiros, incluindo probabilidades zero/limites de perda total, exposição máxima,
  e comportamento de arredondamento de metade para cima a meio cêntimo.
- Erros explícitos para/argumentos de recursos em falta e catorze valores financeiros inválidos, incluindo valores não finitos, negativos, fora do intervalo,
  com precisão excessiva, tipos incorretos, notação científica e
  caracteres de nova linha finais.
- JSON-RPC para recursos em falta `-32602`.
- O cliente documentado completo, num processo separado.
- Descoberta e listagens stdio não processadas **sem inicialização**, campos de resultado necessários
  e de cache, metadados de identidade do servidor e versão não suportada `-32022`.

Os pedidos não processados são independentes da serialização do cliente de alto nível.
Isto não constitui um teste exaustivo de conformidade com o protocolo.

## Verificação independente com a CLI do Inspector

Em 2026-12-03, a CLI oficial do Inspector indicou a versão `2.17.0` e
listou e chamou com êxito as ferramentas do novo servidor no **modo** moderno.
A confirmação do código-fonte, em modo só de leitura, foi verificada em
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
O Node.js indicou `v26.14.0`. Isto constitui evidência para essa **CLI compilada a partir do código-fonte,**,
não para o pacote npm publicado, a interface de navegador ou uma auditoria da árvore do Inspector.

Ambas as invocações terminaram com código zero. `tools/list` devolveu três ferramentas:
`lookup_support_article`, `get_training_case`, e `estimate_demo_expected_loss`.
A chamada `estimate_demo_expected_loss` devolveu `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, e `formula_version="demo-el-v1"`.

Os comandos abaixo utilizam o mesmo ambiente Python indicado acima. Defina `$node` como o
executável do Node, `$inspector` como o
`clients\cli\build\index.js`da compilação do código-fonte, e `$artifacts` como um diretório temporário privado existente
que contenha `inspector-client.json` com `{}`. A configuração e o estado permanecem
nesse diretório temporário, e não na configuração do Inspector de outro utilizador.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` preserva as entradas decimais como cadeias de caracteres, em vez de depender da
conversão de valores/de chave. Cada comando inicia o seu próprio processo de servidor stdio.
A execução registada guardou os ficheiros JSON completos dos resultados, bem como os correspondentes
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, e
`module07-inspector-loss.stderr.log` no armazenamento de artefactos da sessão. Os
resultados analisados foram verificados para confirmar exatamente três ferramentas e um resultado sintético de perda esperada bem-sucedido de
. `"12.00"`.

Isto acrescenta evidências de validação cruzada entre clientes apenas para o servidor local. Não verifica
integrações externas, HTTP, fluxos de trabalho da interface nem a conformidade integral com o protocolo.

## Limitações e validação contínua

**NÃO VERIFICADO:** Transporte e cabeçalhos HTTP, autorização OAuth/remota, implementação na
nuvem, fluxos de trabalho do navegador, integrações com bases de dados/de registos de saúde eletrónicos, chamadas a fornecedores,
eficácia clínica, validade do modelo de risco, conformidade, revisões de servidores externos,
execução fora do Windows e versões de tempo de execução diferentes de CPython
`3.13.17`. Nenhum destes aspetos foi exigido ou exercitado nos testes das amostras locais.

As dependências têm versões diretas fixadas, mas não constituem um ficheiro de bloqueio transitivo completo.
A disponibilidade futura dos pacotes e futuras reposições em ambientes limpos exigem novas evidências.
A aprovação nestas verificações não demonstra que a atualidade ou a segurança se mantenham no futuro.

O contrato de validação consiste em `requirements-test.txt`, no comando pytest
acima e no comando do cliente documentado. Foi fornecido ao responsável pela CI da raiz que coordena o trabalho; esta alteração limitada ao módulo não edita os fluxos de trabalho da raiz
nem afirma que esses fluxos tenham sido executados.
nem afirma que esses fluxos tenham sido executados.

Alterações em inglês que exigem uma nova tradução automatizada normal:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, e
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Não foram alterados ficheiros em `translations/` ou `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->