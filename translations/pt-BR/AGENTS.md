# AGENTS.md

## Visão geral do projeto

**MCP para iniciantes** é um currículo educacional de código aberto para aprender o Model Context Protocol (MCP) - uma estrutura padronizada para interações entre modelos de IA e aplicativos cliente. Este repositório oferece materiais de aprendizagem abrangentes com exemplos práticos de código em várias linguagens de programação.

### Tecnologias principais

- **Linguagens de programação**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks e SDKs**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, anteriormente FastMCP) para Python
  - LangChain4j (Java)
- **Bancos de dados**: PostgreSQL com extensão pgvector
- **Plataformas de nuvem**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Ferramentas de compilação**: npm, Maven, pip, Cargo
- **Documentação**: Markdown com tradução automatizada para vários idiomas (mais de 48 idiomas)

### Arquitetura

- **13 módulos curriculares (00-12)**: Trilha de aprendizagem sequencial, dos fundamentos aos tópicos avançados
- **Laboratórios práticos**: Exercícios práticos com código completo de solução em várias linguagens
- **Projetos de exemplo**: Implementações funcionais de servidores e clientes MCP
- **Sistema de tradução**: Fluxo de trabalho automatizado do GitHub Actions para suporte a vários idiomas
- **Recursos de imagem**: Diretório centralizado de imagens com versões traduzidas

## Versões atuais do MCP

Verificado em **2026-12-04 (UTC)** com base nas fontes oficiais abaixo. Estas são
metas de migração, não uma afirmação de que todos os exemplos já foram migrados.
A página inicial da especificação e o histórico completo de versões publicadas
identificam ambas **2026-07-28** como a revisão estável mais recente. Não use como meta uma
versão preliminar ou candidata a lançamento.

| Componente | Versão-alvo | Suporte ao protocolo ou política de runtime | Fonte oficial |
|---|---|---|---|
| Especificação do MCP | `2026-07-28` | Revisão estável atual | [Especificação](https://modelcontextprotocol.io/specification/2026-07-28), [versões](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [registro de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK do Python (`mcp`) | `2.3.0` | Use a `MCPServer` API atual e verifique o protocolo-alvo | [Versão](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK do JavaScript | `2.4.0` | Use os pacotes modulares de cliente, servidor e núcleo; não use o adaptador legado em novos exemplos | [Versão](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptador Node.js para JavaScript | `2.1.2` | As versões do adaptador têm sua própria sequência | [Versões dos pacotes do SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK de# C (`ModelContextProtocol`) | `2.4.1` | Verifique a descoberta moderna e a negociação por solicitação, não apenas a versão do pacote; a versão 2.4.1 (2026-12-04) corrige a serialização de conteúdo anotado, grava propriedades definidas pelo usuário com valor null e corrige a codificação base64 duplicada em sampling; a extensão Tasks é o pacote separado `ModelContextProtocol.Extensions.Tasks` versão 2.4.1 (dependência com versão exata) | [Versão](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK do Java | `2.2.0` | Use `io.modelcontextprotocol.modern`; a API legada não é a meta | [Versão](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Selecione `MODERN` explicitamente; um padrão legado não comprova conformidade | [Versão](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK do Rust (`rmcp`) | `3.12.1` | Verifique o comportamento do protocolo-alvo após migrar a API | [Versão](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK do Go, caso uma substituição precise usar Go | `1.9.0` | Oferece suporte à revisão-alvo; não adicione outra linguagem sem um motivo específico da lição | [Versão](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Use esta versão estável, não um padrão mais antigo do espelho de pacotes | [Versão](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suíte de conformidade upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fixado em [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); as falhas esperadas estão registradas como linha de base em [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Uma referência pré-lançamento: a `latest` tag (`0.1.16`) do npm é anterior a `2026-07-28` e não tem um conjunto de requisitos para ela. Fixe novamente em uma versão estável quando houver uma que abranja `2026-07-28` | [Repositório de conformidade](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Versão LTS mais recente verificada; use a mesma meta nas instruções dos exemplos e no CI | [Índice de versões](https://nodejs.org/dist/index.json) |
| SDK do .NET / runtime | `10.0.404` / `10.0.15` | Canal LTS ativo atual; use como meta `net10.0` | [Metadados da versão](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | A família LTS mais recente do Java é a 25 | [Famílias LTS](https://api.adoptium.net/v3/info/available_releases), [versão](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versão do CPython com suporte, selecionada para validação reproduzível dos exemplos; não é uma afirmação de que 3.13 seja a versão secundária mais recente | [Versões do Windows](https://www.python.org/downloads/windows/), [versão](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilador estável atual verificado | [Manifesto do canal estável](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Cada lição atual e README de exemplo deve informar:

> Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use o [registro de alterações da revisão](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
como lista de verificação de migração. Atualizar o SDK, por si só, não basta: teste
`server/discover`, metadados da solicitação, `resultType`, erros de versão e cada
recurso exposto pelo exemplo. Atualize ou substitua os exemplos, em vez de apresentar
comportamento de protocolo legado como atual. Mantenha visíveis os impedimentos inevitáveis e
marque as verificações não executadas como **NÃO VERIFICADO** e informe o motivo.

Uma chamada bem-sucedida no MCP Inspector, uma restauração de pacote bem-sucedida e um cenário de conformidade upstream aprovado respondem a três perguntas diferentes: “este
par responde a esta chamada?”, “estes pacotes são resolvidos?” e “esta
implementação atende às verificações deste cenário?”. Não apresente uma como evidência
da outra.
Uma chamada bem-sucedida no MCP Inspector, uma restauração de pacote bem-sucedida e um cenário de conformidade upstream aprovado respondem a três perguntas diferentes: “este par responde a esta chamada?”, “estes pacotes são resolvidos?” e “esta implementação atende às verificações deste cenário?”. Não apresente uma como evidência da outra.

**Histórico de auditorias:** Auditorias anteriores datadas e análises de lacunas permanecem no histórico
para fins de rastreabilidade. Quando uma auditoria mais recente ou esta tabela discordar de uma anterior, a fonte datada mais recente prevalece. Deixe isso explícito ao atualizar uma
página que cite uma auditoria mais antiga, em vez de excluir o registro anterior.
Auditorias anteriores datadas e análises de lacunas permanecem no histórico para fins de rastreabilidade. Quando uma auditoria mais recente ou esta tabela discordar de uma anterior, a fonte datada mais recente prevalece. Deixe isso explícito ao atualizar uma página que cite uma auditoria mais antiga, em vez de excluir o registro anterior.

## Comandos de configuração

Este repositório é focado em documentação. A maior parte da configuração acontece nos projetos de exemplo e laboratórios individuais.

### Configuração do repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Trabalhar com projetos de exemplo

Os projetos de exemplo estão localizados em:
- `03-GettingStarted/samples/` - exemplos específicos de cada linguagem
- `03-GettingStarted/01-first-server/solution/` - primeiras implementações de servidor
- `03-GettingStarted/02-client/solution/` - implementações de cliente
- `11-MCPServerHandsOnLabs/` - laboratórios abrangentes de integração com banco de dados

Cada projeto de exemplo contém suas próprias instruções de configuração:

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

#### Lista de verificação de preparação do repositório

- [x] **Clareza para novos colaboradores**: Este arquivo define o propósito do repositório,
  a estrutura, as regras de contribuição e os caminhos de configuração dos exemplos.
- [x] **Compilação/teste/comandos de lint com flags exatas**:
  - Lint da documentação do repositório:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Auditoria de padrões de links da documentação do repositório:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validação de exemplos TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validação de exemplos Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validação de exemplos Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Um fluxo de trabalho realista que possa se tornar uma ferramenta MCP**:
  `validate_curriculum_change`
- [x] **As entradas/e saídas são explícitas** (consulte a especificação abaixo).
- [x] **As permissões e os modos de falha estão documentados** (consulte a especificação abaixo).
- [x] **A testabilidade no CI é explícita** (comandos determinísticos,
  códigos de saída e resultados legíveis por máquina).

#### Fluxo de trabalho candidato a ferramenta MCP: `validate_curriculum_change`

##### Objetivo

Validar as alterações na documentação curricular e a integridade de códigos de exemplo representativos
antes da integração.

##### Entradas

- `changed_paths: string[]` (obrigatório) - caminhos relativos alterados na PR.
- `run_docs_lint: boolean` (padrão `true`)
- `run_links_audit: boolean` (padrão `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (todos por padrão `false`)

##### Saídas

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permissões

- Ler arquivos do workspace e gravar artefatos gerados pela ferramenta (por exemplo, relatórios de lint
  e logs de teste) somente; nenhuma gravação em `translations/` ou
  `translated_images/`.
- Executar comandos locais do shell.
- Acesso opcional à rede somente para restauração de pacotes (`npm ci`,
  `python -m pip install`, `mvn` resolução de dependências).
- Sem permissão para enviar, fazer merge ou modificar `translations/` ou
  `translated_images/`.

##### Modos de falha

- `E_NO_INPUT_PATHS`: `changed_paths` vazio.
- `E_INVALID_PATH`: o caminho de entrada sai da raiz do repositório.
- `E_LINT_FAILED`: o lint do Markdown retorna um código diferente de zero.
- `E_LINK_AUDIT_FAILED`: o comando de auditoria de links retorna um código diferente de zero.
- `E_SAMPLE_TEST_FAILED`: teste de exemplo/ou compilação retorna um código diferente de zero.
- `E_TIMEOUT`: o comando excedeu o tempo limite configurado.

##### Contrato de CI recomendado

Para automatizar a validação, configure um job de CI que:

- Seja acionado em pull requests que alterem `*.md`, código de exemplo ou este arquivo.
- Execute os comandos exatos listados acima.
- Persista os logs como artefatos.
- Falhe o job quando qualquer código de saída for diferente de zero.

#### Se você distribuir um servidor MCP deste repositório

- [ ] Leia o registro de alterações final do MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifique se a versão do SDK selecionada oferece suporte ao MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Remova suposições sobre sessão e handshake; trate cada solicitação como
  independente:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Envie `Mcp-Method` e `Mcp-Name` cabeçalhos para solicitações HTTP brutas:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Retorne Invalid Params (`-32602`) quando um recurso estiver ausente.
- [ ] Migre Roots, Sampling, Logging e Dynamic Client Registration obsoletos:
  Migre Roots, Sampling, Logging e Dynamic Client Registration obsoletos:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Use a extensão Tasks em vez da antiga API experimental do núcleo:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Revise a autorização para reforçar a segurança do OAuth e do OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Estrutura da documentação

- **Módulos 00-12**: Conteúdo curricular principal em ordem sequencial (o módulo 12 é `12-tooling`)
- **traduções/**: Versões específicas de cada idioma (geradas automaticamente; não edite diretamente)
- **translated_images/**: Versões localizadas das imagens (geradas automaticamente)
- **imagens/**: Imagens e diagramas de origem

### Fazendo alterações na documentação

1. Edite somente os arquivos Markdown em inglês nos diretórios raiz dos módulos (00-12)
2. Atualize as imagens no diretório `images/` se necessário
3. A ação co-op-translator do GitHub gerará as traduções automaticamente
4. As traduções são geradas novamente ao enviar alterações para a ramificação main

### Trabalhando com traduções

- **Tradução automatizada**: O fluxo de trabalho do GitHub Actions gerencia todas as traduções
- **NÃO edite manualmente os** arquivos no diretório `translations/` NÃO edite manualmente os arquivos no diretório
- Os metadados da tradução estão incorporados em cada arquivo traduzido
- Idiomas com suporte: mais de 48 idiomas, incluindo árabe, chinês, francês, alemão, hindi, japonês, coreano, português, russo, espanhol e muitos outros

## Instruções de teste

### Validação da documentação

Como este é principalmente um repositório de documentação, os testes se concentram em:

1. **Auditoria de padrões de links**: Listar links Markdown para revisão

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validação de exemplos de código**: Testar se os exemplos de código compilam/e executar

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint do Markdown**: Verificar a consistência da formatação

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testes dos projetos de exemplo

Cada exemplo específico de uma linguagem inclui sua própria abordagem de teste:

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

- Use uma linguagem clara e acessível para iniciantes
- Inclua exemplos de código em várias linguagens, quando aplicável
- Siga as boas práticas de Markdown:
  - Use cabeçalhos no estilo ATX (`#` sintaxe)
  - Use blocos de código delimitados com identificadores de linguagem
  - Inclua texto alternativo descritivo para as imagens
  - Mantenha um tamanho razoável para as linhas (sem limite rígido, mas use o bom senso)

### Estilo dos exemplos de código

#### TypeScript/JavaScript
- Use módulos ES (`import`/`export`)
- Siga as convenções do modo estrito do TypeScript
- Inclua anotações de tipo
- Use como alvo o ES2022

#### Python
- Siga as diretrizes de estilo PEP 8
- Use dicas de tipo quando apropriado
- Inclua docstrings para funções e classes
- Use recursos modernos do Python (3.10 ou superior, o mínimo compatível com o `mcp` SDK)

#### Java
- Siga as convenções do Spring Boot
- Use os recursos do Java 21
- Siga a estrutura padrão de projetos Maven
- Inclua comentários Javadoc

### Organização de arquivos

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

## Compilação e implantação

### Implantação da documentação

O repositório usa o GitHub Pages ou um serviço semelhante para hospedar a documentação (se aplicável). As alterações na branch principal acionam:

1. Fluxo de trabalho de tradução (`.github/workflows/co-op-translator.yml`)
2. Tradução automatizada de todos os arquivos Markdown em inglês
3. Localização de imagens, conforme necessário

### Não é necessário um processo de compilação

Este repositório contém principalmente documentação em Markdown. Não é necessária nenhuma etapa de compilação ou criação para o conteúdo principal do currículo.

### Implantação dos projetos de exemplo

Projetos de exemplo individuais podem ter instruções de implantação:
- Consulte `03-GettingStarted/09-deployment/` para obter orientações sobre a implantação de servidores MCP
- Exemplos de implantação no Azure Container Apps em `11-MCPServerHandsOnLabs/`

## Diretrizes para contribuições

### Processo de pull request

1. **Faça um fork e clone**: Faça um fork do repositório e clone seu fork localmente
2. **Crie uma branch**: Use nomes descritivos para as branches (por exemplo, `fix/typo-module-3`, `add/python-example`)
3. **Faça alterações**: Edite somente arquivos Markdown em inglês (não traduções)
4. **Teste localmente**: Verifique se o Markdown é renderizado corretamente
5. **Envie um PR**: Use títulos e descrições claros para o PR
6. **CLA**: Assine o Contrato de Licença de Contribuidor da Microsoft quando solicitado

### Formato do título do PR

Use títulos claros e descritivos:
- `[Module XX] Brief description` para alterações específicas de um módulo
- `[Samples] Description` para alterações em exemplos de código
- `[Docs] Description` para atualizações gerais da documentação

### O que contribuir

- Correções de erros na documentação ou nos exemplos de código
- Novos exemplos de código em outras linguagens
- Esclarecimentos e melhorias no conteúdo existente
- Novos estudos de caso ou exemplos práticos
- Relatos de problemas sobre conteúdo pouco claro ou incorreto

### O que NÃO fazer

- Não edite diretamente os arquivos no `translations/` diretório
- Não edite o `translated_images/` diretório
- Não adicione arquivos binários grandes sem antes discutir o assunto
- Não altere arquivos do fluxo de trabalho de tradução sem coordenação

## Observações adicionais

### Manutenção do repositório

- **Registro de alterações**: Todas as alterações significativas estão documentadas em `changelog.md`
- **Guia de estudos**: Use `study_guide.md` para consultar a visão geral de navegação pelo currículo
- **Modelos de problemas**: Use os modelos de problemas do GitHub para relatar bugs e solicitar recursos
- **Código de Conduta**: Todos os colaboradores devem seguir o Código de Conduta de Código Aberto da Microsoft

### Trilha de aprendizagem

Siga os módulos na ordem indicada (00-12) para uma aprendizagem ideal:
1. **00-02**: Fundamentos (Introdução, conceitos fundamentais e segurança)
2. **03**: Primeiros passos com implementação prática
3. **04-05**: Implementação prática e tópicos avançados
4. **06-10**: Comunidade, boas práticas e aplicações no mundo real
5. **11**: Laboratórios abrangentes de integração com bancos de dados (13 laboratórios em sequência)
6. **12**: Ferramentas para desenvolvimento com MCP

### Recursos de suporte

- **Documentação**: https://modelcontextprotocol.io/
- **Especificação**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunidade e discussões**: [Discord do Microsoft Foundry](https://aka.ms/foundry/discord)
- **Cursos relacionados**: Consulte o README.md para conhecer outras trilhas de aprendizagem da Microsoft

### Solução de problemas comuns

**P: Meu PR está falhando na verificação de tradução**
R: Verifique se você editou somente arquivos Markdown em inglês nos diretórios de módulos na raiz, e não as versões traduzidas.

**P: Como adiciono um novo idioma??**
R: O suporte a idiomas é gerenciado pelo fluxo de trabalho do co-op-translator. Abra um problema para discutir a adição de novos idiomas.

**P: Os exemplos de código não estão funcionando**
R: Verifique se você seguiu as instruções de configuração no README do exemplo específico. Confira se as versões corretas das dependências estão instaladas.

**P: As imagens não estão sendo exibidas**
R: Verifique se os caminhos das imagens são relativos e usam barras normais. As imagens devem estar no `images/` diretório ou em `translated_images/` para as versões localizadas.

### Considerações sobre desempenho

- O fluxo de trabalho de tradução pode levar vários minutos para ser concluído
- Imagens grandes devem ser otimizadas antes do commit
- Mantenha os arquivos Markdown individuais focados e com um tamanho razoável
- Use links relativos para facilitar a portabilidade

### Governança do projeto

Este projeto segue as práticas de código aberto da Microsoft:
- Licença MIT para código e documentação
- Código de Conduta de Código Aberto da Microsoft
- CLA obrigatório para contribuições
- Problemas de segurança: siga as diretrizes de SECURITY.md
- Suporte: consulte SUPPORT.md para obter recursos de ajuda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->