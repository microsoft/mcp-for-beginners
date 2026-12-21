# Calculadora de segurança de conteúdos

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 e
LangChain4j 1.24.1. O cliente MCP seleciona explicitamente `2026-07-28`, sem
fallback para versões antigas.

Este é um ramo avançado e opcional da
[lição de implementação prática](../../../README.md), com uma duração estimada de 60–120
minutos, sem contar a configuração, as transferências e o aprovisionamento da cloud. Deve estar
à vontade com Java, com a execução de um servidor MCP HTTP e com variáveis de ambiente.
Os testes offline não precisam de recursos do Azure; o exercício Web precisa de uma implementação de modelo do Microsoft
Foundry, de um recurso Azure Content Safety e de um
servidor de calculadora em execução. Os serviços cloud podem ter custos associados.

Irá acompanhar um pedido desde a filtragem, passando por um modelo, até uma ferramenta de calculadora, e
identificar as verificações que não substituem a autenticação nem a autorização.
LangChain4j é uma biblioteca Java que liga o modelo ao cliente MCP. Um
endpoint é o endereço que a aplicação utiliza para aceder a um serviço. Uma
implementação de modelo é um modelo disponibilizado num endpoint de serviço.

## Arquitetura do sistema

Este projeto demonstra uma aplicação Web que utiliza verificações de segurança de conteúdos antes de enviar pedidos dos utilizadores para um serviço de calculadora através do Model Context Protocol (MCP).

![Diagrama de sequência que mostra a filtragem dos pedidos, as chamadas à calculadora e a filtragem das respostas.](../../../../../../translated_images/pt-PT/plant.b079fed84e945b7c.webp)

O passo «Mostrar aviso» do diagrama está incompleto para uma resposta não segura:
a análise de segurança apresentada também inclui o texto da resposta assinalada.

### Como funciona

1. **Entrada do utilizador**: O utilizador introduz um pedido de cálculo na interface Web
2. **Filtragem de segurança de conteúdos (da entrada)**: O pedido é analisado pela API Azure Content Safety
3. **Decisão de segurança (da entrada)**:
   - Se o conteúdo for seguro (a gravidade for < inferior a 2 em todas as categorias), prossegue para a calculadora
   - Se o conteúdo for assinalado como potencialmente nocivo, o processo é interrompido e é apresentado um aviso
4. **Integração com a calculadora**: O conteúdo seguro é processado pelo LangChain4j, que comunica com o servidor de calculadora MCP
5. **Filtragem de segurança de conteúdos (da saída)**: A resposta do bot é analisada pela API Azure Content Safety
6. **Decisão de segurança (da saída)**:
   - Se a resposta do bot for segura, é apresentada ao utilizador
   - Se a resposta do bot for assinalada como potencialmente nociva, o campo da resposta
     apresenta um aviso, mas a análise de segurança apresentada continua a incluir o
     texto da resposta assinalada
7. **Resposta**: Os resultados (se forem seguros) são apresentados ao utilizador juntamente com ambas as análises de segurança

## Utilizar o Model Context Protocol com serviços de calculadora

Este projeto demonstra como utilizar o Model Context Protocol (MCP) para chamar serviços de calculadora MCP a partir do LangChain4j. A implementação utiliza um servidor MCP local em execução na porta 8080 para fornecer operações de calculadora.

### Configurar o Azure Content Safety

Antes de utilizar as funcionalidades de segurança de conteúdos, tem de criar um recurso de serviço Azure Content Safety:

1. Inicie sessão no [Azure Portal](https://portal.azure.com)
2. Clique em «Criar um recurso» e procure «Content Safety»
3. Selecione «Content Safety» e clique em «Criar»
4. Introduza um nome exclusivo para o recurso
5. Selecione a subscrição e o grupo de recursos (ou crie um novo)
6. Escolha uma região suportada (consulte [Disponibilidade por região](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) para obter detalhes)
7. Selecione um escalão de preços adequado
8. Clique em «Criar» para implementar o recurso
9. Quando a implementação estiver concluída, clique em «Aceder ao recurso»
10. No painel esquerdo, em «Gestão de recursos», selecione «Chaves e Endpoint»
11. Copie uma das chaves e o URL do endpoint para utilizar no passo seguinte

### Configurar variáveis de ambiente

Defina o endpoint do modelo Microsoft Foundry, a chave da API e o nome da implementação existente
no terminal que irá iniciar a aplicação. O exemplo seguinte
é para PowerShell; substitua os marcadores de posição localmente e nunca submeta chaves para o repositório:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Numa shell POSIX, utilize `export` em vez disso:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Para as funcionalidades de segurança de conteúdos, defina:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

A aplicação precisa de credenciais válidas. Se as definições do Content Safety estiverem em falta,
serão utilizados valores de marcador de posição, que não permitem a autenticação; a falta de um
endpoint do modelo também impede o arranque. Não cole segredos nos pedidos nem
partilhe resultados do terminal que os contenham.

### Iniciar o servidor de calculadora MCP

Num terminal separado, siga as
[instruções do servidor de calculadora Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
para compilar e executar o servidor em localhost:8080. Mantenha-o em execução enquanto utiliza
a aplicação. O cliente liga-se a `http://127.0.0.1:8080/mcp` através de HTTP
Streamable.

## Descrição do projeto

Este projeto demonstra a integração do Model Context Protocol (MCP) com o LangChain4j para chamar serviços de calculadora. As principais funcionalidades incluem:

- Utilização do MCP para ligar a um serviço de calculadora para operações matemáticas básicas
- Verificação de segurança de conteúdos em duas camadas, tanto nos pedidos dos utilizadores como nas respostas do bot
- Integração com um modelo Microsoft Foundry implementado através do LangChain4j
- Utilização do transporte HTTP Streamable para o MCP (LangChain4j `StreamableHttpMcpTransport`)
- Criado com Java 25 LTS, Spring Boot 4.1.2 e LangChain4j 1.24.1

## Compilar e testar

```powershell
mvn clean verify
```

Execute este comando a partir de `04-PracticalImplementation/samples/java/containerapp` e
espere que o Maven apresente `BUILD SUCCESS`. Se o Maven ou o Java não forem encontrados, verifique as
versões instaladas e o `PATH`terminal; se as transferências de dependências falharem, verifique
a ligação ao registo e tente novamente depois de diagnosticar o erro.

Os testes offline iniciam um servidor de teste local e verificam se o cliente MCP consegue
detetar, listar e chamar ferramentas utilizando a versão e os cabeçalhos HTTP necessários.
Outros testes substituem os serviços do modelo e do Content Safety por substitutos de teste,
para poderem verificar a filtragem da entrada e da saída sem o Azure. A lista de
ferramentas da calculadora é fixa; o cliente não subscreve alterações à lista de ferramentas.

Microsoft Entra ID é o serviço de gestão de identidades e acessos da Microsoft.
O Content Safety em tempo real, as chamadas ao modelo Microsoft Foundry, o Entra ID e a
implementação no Azure exigem credenciais separadas e têm de ser verificados separadamente.
A aplicação Web está associada a `127.0.0.1` por predefinição; reveja a autenticação e as proteções
HTTP antes de a expor para além do seu computador.

## Integração com o Content Safety

O projeto filtra tanto as entradas dos utilizadores como as respostas do sistema:

1. **Filtragem da entrada**: Todos os pedidos dos utilizadores são analisados para detetar categorias de conteúdo nocivo, como discurso de ódio, violência, automutilação e conteúdo sexual, antes do processamento.

2. **Filtragem da saída**: O sistema verifica as respostas geradas através dos
   mesmos filtros de segurança de conteúdos. A análise apresenta o texto verificado,
   incluindo as respostas assinaladas.

A filtragem reduz o risco, mas não garante que todo o conteúdo nocivo seja
detetado. Reveja as categorias e os limiares do serviço para o seu caso de utilização.

## Cliente Web

A aplicação inclui uma interface Web intuitiva que permite aos utilizadores interagir com o sistema Calculadora de Segurança de Conteúdos:

### Funcionalidades da interface Web

- Formulário simples e intuitivo para introduzir pedidos de cálculo
- Validação da segurança de conteúdos em duas camadas (da entrada e da saída)
- Informações em tempo real sobre a segurança dos pedidos e das respostas
- Indicadores de segurança codificados por cores para uma interpretação fácil
- Design simples e adaptável, compatível com vários dispositivos
- Exemplos de pedidos seguros para orientar os utilizadores

### Utilizar o cliente Web

1. Inicie a aplicação:
   ```sh
   mvn spring-boot:run
   ```

2. Abra o browser e navegue para `http://localhost:8087`

3. Introduza um pedido de cálculo na área de texto fornecida (por exemplo, «Calcule a soma de 24,5 e 17,3»)

4. Clique em «Submeter» para processar o pedido

5. Consulte os resultados, que incluirão:
   - A análise de segurança de conteúdos do pedido
   - O resultado calculado (se o pedido for seguro)
   - A análise de segurança de conteúdos da resposta do bot
   - Quaisquer avisos de segurança, caso a entrada ou a saída tenha sido assinalada

Para o exemplo acima, uma resposta bem-sucedida deverá apresentar um resultado de `41.8`
e ambas as análises de segurança. A formulação do modelo pode variar. Se o arranque falhar,
verifique as variáveis de ambiente e confirme que a calculadora está à escuta na
porta 8080. Se a filtragem ou as chamadas ao modelo falharem, verifique o endpoint, a
implementação, as credenciais e o acesso ao serviço relevantes; não divulgue credenciais ao
partilhar erros. Prima Ctrl+C em cada terminal para parar ambos os processos locais.
Elimine quaisquer recursos cloud criados apenas para este exercício quando terminar.

## Verificar e continuar

**Verifique:** A aprovação na filtragem da entrada significa que a resposta gerada é segura
ou que o utilizador está autorizado a chamar uma ferramenta? Não. A aplicação filtra a
resposta separadamente, e a filtragem não concede permissões nem garante a
segurança.

A aplicação filtra o pedido, chama o modelo e a calculadora para entradas aceites,
e filtra a resposta. O exemplo é uma demonstração local, não uma
fronteira de segurança para produção.
Regresse ao [exercício da lição](../../../README.md#exercise) ou prossiga para as
[melhores práticas](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->