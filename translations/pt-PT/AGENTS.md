# AGENTS.md

## Visão geral do projeto

**MCP para Iniciantes** é um currículo educativo de código aberto para aprender o Model Context Protocol (MCP) - uma estrutura normalizada para interações entre modelos de IA e aplicações cliente. Este repositório disponibiliza materiais de aprendizagem abrangentes, com exemplos práticos de código em várias linguagens de programação.

### Tecnologias principais

- **Linguagens de programação**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Estruturas e SDKs**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, anteriormente FastMCP) para Python
  - LangChain4j (Java)
- **Bases de dados**: PostgreSQL com a extensão pgvector
- **Plataformas na cloud**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Ferramentas de compilação**: npm, Maven, pip, Cargo
- **Documentação**: Markdown com tradução automatizada para vários idiomas (mais de 48 idiomas)

### Arquitetura

- **13 módulos curriculares (00-12)**: Percurso de aprendizagem sequencial, dos fundamentos aos tópicos avançados
- **Laboratórios práticos**: Exercícios práticos com código de solução completo em várias linguagens
- **Projetos de exemplo**: Implementações funcionais de servidores e clientes MCP
- **Sistema de tradução**: Fluxo de trabalho automatizado do GitHub Actions para suporte multilingue
- **Recursos de imagem**: Diretório centralizado de imagens com versões traduzidas

## Versões atuais do MCP

Verificado em **2026-12-04 (UTC)** com base nas fontes oficiais abaixo. Estas são
versões de destino para migração, não uma afirmação de que todos os exemplos já foram migrados.
A página inicial da especificação e o histórico completo das versões publicadas
identificam ambas **2026-07-28** como a revisão estável mais recente. Não tenha como objetivo uma
versão preliminar ou candidata a lançamento.

| Componente | Versão de destino | Suporte do protocolo ou política de runtime | Fonte oficial |
|---|---|---|---|
| Especificação MCP | `2026-07-28` | Revisão estável atual | [Especificação](https://modelcontextprotocol.io/specification/2026-07-28), [versões](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Utilize a `MCPServer` API atual e verifique o protocolo de destino | [Versão](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK JavaScript | `2.4.0` | Utilize os pacotes modulares de cliente, servidor e núcleo; não utilize o adaptador legado em novos exemplos | [Versão](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptador JavaScript para Node | `2.1.2` | As versões do adaptador têm a sua própria sequência de versões | [Versões dos pacotes SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK# C (`ModelContextProtocol`) | `2.4.1` | Verifique a deteção moderna e a negociação por pedido, não apenas a versão do pacote; a versão 2.4.1 (2026-12-04) corrige a serialização de conteúdo anotado, grava as propriedades definidas pelo utilizador com valor null e corrige a codificação base64 duplicada na amostragem; a extensão Tasks é um pacote `ModelContextProtocol.Extensions.Tasks` 2.4.1 separado (dependência com versão exata) | [Versão](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Utilize `io.modelcontextprotocol.modern`; a API legada não é o objetivo | [Versão](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Selecione `MODERN` explicitamente; uma predefinição legada não demonstra conformidade | [Versão](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Verifique o comportamento face ao protocolo de destino após migrar a API | [Versão](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, caso seja necessário um substituto em Go | `1.9.0` | Suporta a revisão de destino; não adicione outra linguagem sem uma justificação específica para a lição | [Versão](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Utilize esta versão estável, não uma predefinição mais antiga do espelho de pacotes | [Versão](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Conjunto de testes de conformidade upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fixado em [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); as falhas esperadas estão registadas como linha de base em [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Uma versão preliminar fixada: a etiqueta npm `latest` tag (`0.1.16`) é anterior a `2026-07-28` e não tem requisitos definidos para essa versão. Fixe novamente uma versão estável quando existir uma que a abranja `2026-07-28` | [Repositório de conformidade](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Última versão LTS verificada; utilize o mesmo destino nas instruções dos exemplos e no CI | [Índice de versões](https://nodejs.org/dist/index.json) |
| SDK .NET / runtime | `10.0.404` / `10.0.15` | Canal LTS ativo atual; tenha como destino `net10.0` | [Metadados da versão](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | A família LTS mais recente do Java é a 25 | [Famílias LTS](https://api.adoptium.net/v3/info/available_releases), [versão](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versão do CPython suportada e selecionada para validação reproduzível dos exemplos; não se afirma que a 3.13 seja a versão secundária mais recente | [Versões do Windows](https://www.python.org/downloads/windows/), [versão](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilador estável atual verificado | [Manifesto do canal estável](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Cada lição atual e README de exemplo deve indicar:

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize o [registo de alterações da revisão](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
como lista de verificação para a migração. Uma atualização do SDK, por si só, não é suficiente: teste
`server/discover`, metadados do pedido, `resultType`, erros de versão e cada
funcionalidade disponibilizada pelo exemplo. Atualize ou substitua os exemplos, em vez de apresentar
comportamentos de protocolo legados como atuais. Mantenha visíveis os impedimentos inevitáveis e
assinale as verificações não executadas como **NÃO VERIFICADO** com a respetiva justificação.

Uma chamada bem-sucedida no MCP Inspector, um restauro bem-sucedido de pacotes e a aprovação de um
cenário do conjunto de testes de conformidade upstream respondem a três perguntas diferentes: «este
par responde a esta chamada?», «estes pacotes podem ser resolvidos?» e «esta
implementação cumpre as verificações deste cenário?». Não apresente uma como prova
de outra.

**Histórico de auditorias:** As auditorias e análises de lacunas anteriores, com data, permanecem no histórico
para efeitos de rastreabilidade. Quando uma auditoria mais recente ou esta tabela divergir de uma
mais antiga, a fonte com data mais recente prevalece. Indique-o explicitamente ao atualizar uma
página que cite uma auditoria mais antiga, em vez de eliminar o registo anterior.

## Comandos de configuração

Este repositório centra-se na documentação. A maior parte da configuração é feita nos projetos de exemplo e laboratórios individuais.

### Configuração do repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Trabalhar com projetos de exemplo

Os projetos de exemplo encontram-se em:
- `03-GettingStarted/samples/` - Exemplos específicos de cada linguagem
- `03-GettingStarted/01-first-server/solution/` - Primeiras implementações de servidor
- `03-GettingStarted/02-client/solution/` - Implementações de cliente
- `11-MCPServerHandsOnLabs/` - Laboratórios abrangentes de integração de bases de dados

Cada projeto de exemplo contém as suas próprias instruções de configuração:

#### TypeScript/Projetos JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Projetos Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projetos Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Fluxo de trabalho de desenvolvimento

### Preparação para MCP 7-28

#### Lista de verificação da preparação do repositório

- [x] **Clareza para novos colaboradores**: Este ficheiro define o objetivo do repositório, a
  estrutura, as regras de contribuição e os caminhos de configuração dos exemplos.
- [x] **Comandos de compilação/teste/e análise estática com opções exatas**:
  - Análise de lint da documentação do repositório:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Auditoria dos padrões de ligações da documentação do repositório:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validação dos exemplos TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validação dos exemplos Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validação dos exemplos Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Um fluxo de trabalho realista que possa tornar-se uma ferramenta MCP**:
  `validate_curriculum_change`
- [x] **As entradas e/saídas são explícitas** (ver a especificação abaixo).
- [x] **As permissões e os modos de falha estão documentados** (ver a especificação abaixo).
- [x] **A capacidade de teste no CI é explícita** (comandos determinísticos,
  códigos de saída explícitos e saídas legíveis por máquina).

#### Fluxo de trabalho candidato para uma ferramenta MCP: `validate_curriculum_change`

##### Objetivo

Validar as alterações à documentação curricular e o estado dos exemplos de código representativos
antes da integração.

##### Entradas

- `changed_paths: string[]` (obrigatório) - caminhos relativos alterados no PR.
- `run_docs_lint: boolean` (predefinição `true`)
- `run_links_audit: boolean` (predefinição `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (predefinição: tudo `false`)

##### Saídas

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permissões

- Ler ficheiros da área de trabalho e escrever artefactos gerados pela ferramenta (por exemplo, relatórios de
  lint e registos de testes) apenas; sem escrita em `translations/` ou
  `translated_images/`.
- Executar comandos da shell local.
- Acesso à rede opcional apenas para restaurar pacotes (`npm ci`,
  `python -m pip install`, `mvn` resolução de dependências).
- Sem permissão para enviar alterações, integrar ou modificar `translations/` ou
  `translated_images/`.

##### Modos de falha

- `E_NO_INPUT_PATHS`: `changed_paths` vazio.
- `E_INVALID_PATH`: o caminho de entrada sai da raiz do repositório.
- `E_LINT_FAILED`: o lint de Markdown termina com código diferente de zero.
- `E_LINK_AUDIT_FAILED`: o comando de auditoria de ligações termina com código diferente de zero.
- `E_SAMPLE_TEST_FAILED`: os testes do exemplo ou a/compilação terminam com código diferente de zero.
- `E_TIMEOUT`: o comando excedeu o tempo limite configurado.

##### Contrato recomendado para CI

Para automatizar a validação, configure um trabalho de CI que:

- Seja acionado por pedidos de alteração que afetem `*.md`, código de exemplo ou este ficheiro.
- Execute exatamente os comandos indicados acima.
- Guarde os registos como artefactos.
- Faça o trabalho falhar perante qualquer código de saída diferente de zero.

#### Se distribuir um servidor MCP a partir deste repositório

- [ ] Leia o registo de alterações final do MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifique se a versão selecionada do SDK suporta o MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Remova as pressuposições de sessão e de handshake; trate cada pedido como
  autónomo:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Envie `Mcp-Method` e `Mcp-Name` cabeçalhos para pedidos HTTP em bruto:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Devolva Invalid Params (`-32602`) quando faltar um recurso.
- [ ] Migre Roots, Sampling, Logging e Dynamic Client Registration, que estão obsoletos:
  Utilize a extensão Tasks em vez da antiga API experimental do núcleo:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Reveja o endurecimento da autorização para OAuth e OpenID Connect:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Reveja a autorização para o reforço da segurança de OAuth e OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Estrutura da documentação

- **Módulos 00-12**: Conteúdo curricular principal por ordem sequencial (o módulo 12 é `12-tooling`)
- **traduções/**: Versões específicas de cada idioma (geradas automaticamente; não editar diretamente)
- **translated_images/**: Versões localizadas das imagens (geradas automaticamente)
- **imagens/**: Imagens de origem e diagramas

### Fazer alterações à documentação

1. Edite apenas os ficheiros Markdown em inglês nos diretórios dos módulos na raiz (00-12)
2. Atualize as imagens no diretório `images/` se necessário
3. A ação do GitHub co-op-translator irá gerar automaticamente as traduções
4. As traduções são regeneradas quando se faz push para o ramo main

### Trabalhar com traduções

- **Tradução automatizada**: O fluxo de trabalho do GitHub Actions trata de todas as traduções
- **NÃO edite manualmente os ficheiros** no diretório `translations/` directory
- Os metadados de tradução estão incorporados em cada ficheiro traduzido
- Idiomas suportados: mais de 48, incluindo árabe, chinês, francês, alemão, hindi, japonês, coreano, português, russo, espanhol e muitos outros

## Instruções de teste

### Validação da documentação

Uma vez que se trata principalmente de um repositório de documentação, os testes centram-se em:

1. **Auditoria dos padrões de ligações**: Listar ligações Markdown para revisão

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validação de exemplos de código**: Testar se os exemplos de código compilam/executar

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint de Markdown**: Verificar a consistência da formatação

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testes dos projetos de exemplo

Cada exemplo específico de uma linguagem inclui a sua própria abordagem de teste:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Diretrizes de estilo de código

### Estilo da documentação

- Utilize uma linguagem clara e acessível a principiantes
- Inclua exemplos de código em várias linguagens, quando aplicável
- Siga as boas práticas de Markdown:
  - Utilize cabeçalhos no estilo ATX (`#` sintaxe)
  - Utilize blocos de código delimitados com identificadores de linguagem
  - Inclua texto alternativo descritivo para as imagens
  - Mantenha os comprimentos das linhas razoáveis (sem limite rígido, mas use o bom senso)

### Estilo dos exemplos de código

#### TypeScript/JavaScript
- Utilize módulos ES (`import`/`export`)
- Siga as convenções do modo estrito do TypeScript
- Inclua anotações de tipos
- Utilize como destino o ES2022

#### Python
- Siga as diretrizes de estilo PEP 8
- Utilize sugestões de tipo quando apropriado
- Inclua docstrings para funções e classes
- Utilize funcionalidades modernas do Python (3.10 ou posterior, a versão mínima suportada pelo `mcp` SDK)

#### Java
- Siga as convenções do Spring Boot
- Utilize funcionalidades do Java 21
- Siga a estrutura padrão de projetos Maven
- Inclua comentários Javadoc

### Organização dos ficheiros

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Compilação e implementação

### Implementação da documentação

O repositório utiliza o GitHub Pages ou um serviço semelhante para alojar a documentação (se aplicável). As alterações ao ramo principal desencadeiam:

1. Fluxo de trabalho de tradução (`.github/workflows/co-op-translator.yml`)
2. Tradução automática de todos os ficheiros Markdown em inglês
3. Localização de imagens, conforme necessário

### Não é necessário um processo de compilação

Este repositório contém principalmente documentação em Markdown. Não é necessária qualquer compilação ou etapa de criação para o conteúdo principal do currículo.

### Implementação dos projetos de exemplo

Os projetos de exemplo individuais podem incluir instruções de implementação:
- Consulte `03-GettingStarted/09-deployment/` para obter orientações sobre a implementação de servidores MCP
- Exemplos de implementação do Azure Container Apps em `11-MCPServerHandsOnLabs/`

## Diretrizes para contribuir

### Processo de pull request

1. **Criar uma bifurcação e clonar**: Crie uma bifurcação do repositório e clone-a localmente
2. **Criar um ramo**: Utilize nomes de ramo descritivos (por exemplo, `fix/typo-module-3`, `add/python-example`)
3. **Efetuar alterações**: Edite apenas ficheiros Markdown em inglês (não as traduções)
4. **Testar localmente**: Verifique se o Markdown é apresentado corretamente
5. **Submeter um PR**: Utilize títulos e descrições claros para os PR
6. **CLA**: Assine o Microsoft Contributor License Agreement quando lhe for solicitado

### Formato do título do PR

Utilize títulos claros e descritivos:
- `[Module XX] Brief description` para alterações específicas a módulos
- `[Samples] Description` para alterações a exemplos de código
- `[Docs] Description` para atualizações gerais da documentação

### O que pode contribuir

- Correções de erros na documentação ou nos exemplos de código
- Novos exemplos de código noutras linguagens
- Esclarecimentos e melhorias ao conteúdo existente
- Novos estudos de caso ou exemplos práticos
- Relatórios de problemas sobre conteúdo pouco claro ou incorreto

### O que NÃO deve fazer

- Não edite diretamente ficheiros no `translations/` diretório
- Não edite o `translated_images/` diretório
- Não adicione ficheiros binários de grandes dimensões sem discussão prévia
- Não altere ficheiros do fluxo de trabalho de tradução sem coordenação

## Notas adicionais

### Manutenção do repositório

- **Registo de alterações**: Todas as alterações significativas estão documentadas em `changelog.md`
- **Guia de estudo**: Utilize `study_guide.md` para obter uma visão geral da navegação pelo currículo
- **Modelos de issues**: Utilize os modelos de issues do GitHub para comunicar erros e pedir funcionalidades
- **Código de conduta**: Todos os contribuidores têm de cumprir o Código de Conduta de Código Aberto da Microsoft

### Percurso de aprendizagem

Siga os módulos pela ordem indicada (00-12) para uma aprendizagem ideal:
1. **00-02**: Fundamentos (Introdução, conceitos fundamentais, segurança)
2. **03**: Introdução à implementação prática
3. **04-05**: Implementação prática e tópicos avançados
4. **06-10**: Comunidade, boas práticas e aplicações do mundo real
5. **11**: Laboratórios abrangentes de integração de bases de dados (13 laboratórios sequenciais)
6. **12**: Ferramentas para desenvolvimento MCP

### Recursos de suporte

- **Documentação**: https://modelcontextprotocol.io/
- **Especificação**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunidade e debate**: [Discord do Microsoft Foundry](https://aka.ms/foundry/discord)
- **Cursos relacionados**: Consulte README.md para ver outros percursos de aprendizagem da Microsoft

### Resolução de problemas comuns

**P: O meu PR está a falhar a verificação de tradução**
R: Certifique-se de que editou apenas ficheiros Markdown em inglês nos diretórios dos módulos na raiz, e não as versões traduzidas.

**P: Como posso adicionar um novo idioma?**
R: O suporte de idiomas é gerido através do fluxo de trabalho co-op-translator. Abra uma issue para debater a adição de novos idiomas.

**P: Os exemplos de código não estão a funcionar**
R: Certifique-se de que seguiu as instruções de configuração no README do exemplo específico. Confirme que tem instaladas as versões corretas das dependências.

**P: As imagens não são apresentadas**
R: Verifique se os caminhos das imagens são relativos e utilizam barras normais. As imagens devem estar no `images/` diretório ou `translated_images/` para as versões localizadas.

### Considerações de desempenho

- O fluxo de trabalho de tradução pode demorar vários minutos a concluir
- As imagens de grandes dimensões devem ser otimizadas antes de serem submetidas
- Mantenha os ficheiros Markdown individuais focados e com um tamanho razoável
- Utilize ligações relativas para uma melhor portabilidade

### Governação do projeto

Este projeto segue as práticas de código aberto da Microsoft:
- Licença MIT para código e documentação
- Código de Conduta de Código Aberto da Microsoft
- É obrigatório um CLA para contribuir
- Problemas de segurança: siga as diretrizes de SECURITY.md
- Suporte: consulte SUPPORT.md para obter recursos de ajuda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->