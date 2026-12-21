# Calculadora de segurança de conteúdo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 e
LangChain4j 1.24.1. O cliente MCP seleciona explicitamente `2026-07-28`, sem
fallback legado.

Este é um ramo avançado e opcional da
[lição prática de implementação](../../../README.md), com duração estimada de 60 a 120
minutos, sem contar configuração, downloads e provisionamento na nuvem. Você deve estar
à vontade com Java, com a execução de um servidor MCP HTTP e com variáveis de ambiente.
Os testes offline não precisam de recursos do Azure; o exercício web requer uma implantação de modelo do Microsoft
Foundry, um recurso do Azure Content Safety e um servidor de calculadora em execução.
Os serviços de nuvem podem gerar cobranças.

Você acompanhará um prompt passando por uma verificação, um modelo e uma ferramenta de calculadora, e
identificará quais verificações não substituem autenticação ou autorização.
LangChain4j é uma biblioteca Java que conecta o modelo ao cliente MCP. Um
endpoint é o endereço que o aplicativo usa para acessar um serviço. Uma implantação de
modelo é um modelo disponibilizado em um endpoint de serviço.

## Arquitetura do sistema

Este projeto demonstra um aplicativo web que usa a verificação de segurança de conteúdo antes de enviar prompts do usuário a um serviço de calculadora via Model Context Protocol (MCP).

![Diagrama de sequência que mostra a verificação de prompts, chamadas à calculadora e verificação de respostas.](../../../../../../translated_images/pt-BR/plant.b079fed84e945b7c.webp)

A etapa "Exibir aviso" do diagrama está incompleta para uma resposta insegura:
a análise de segurança exibida também inclui o texto da resposta sinalizada.

### Como funciona

1. **Entrada do usuário**: O usuário insere um prompt de cálculo na interface web
2. **Verificação de segurança de conteúdo (da entrada)**: O prompt é analisado pela API do Azure Content Safety
3. **Decisão de segurança (da entrada)**:
   - Se o conteúdo for seguro (gravidade < 2 em todas as categorias), ele segue para a calculadora
   - Se o conteúdo for sinalizado como potencialmente nocivo, o processo é interrompido e um aviso é retornado
4. **Integração com a calculadora**: O conteúdo seguro é processado pelo LangChain4j, que se comunica com o servidor MCP da calculadora
5. **Verificação de segurança de conteúdo (da saída)**: A resposta do bot é analisada pela API do Azure Content Safety
6. **Decisão de segurança (da saída)**:
   - Se a resposta do bot for segura, ela será exibida ao usuário
   - Se a resposta do bot for sinalizada como potencialmente nociva, o campo da resposta
     exibe um aviso, mas a análise de segurança exibida ainda inclui o texto da
     resposta sinalizada
7. **Resposta**: Os resultados (se forem seguros) são exibidos ao usuário junto com as duas análises de segurança

## Usar o Model Context Protocol com serviços de calculadora

Este projeto demonstra como usar o Model Context Protocol (MCP) para chamar serviços MCP de calculadora pelo LangChain4j. A implementação usa um servidor MCP local em execução na porta 8080 para fornecer operações de calculadora.

### Configurar o Azure Content Safety

Antes de usar os recursos de segurança de conteúdo, você precisa criar um recurso de serviço do Azure Content Safety:

1. Entre no [Portal do Azure](https://portal.azure.com)
2. Clique em "Criar um recurso" e pesquise "Content Safety"
3. Selecione "Content Safety" e clique em "Criar"
4. Insira um nome exclusivo para o recurso
5. Selecione sua assinatura e grupo de recursos (ou crie um novo)
6. Escolha uma região com suporte (consulte [Disponibilidade por região](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) para obter detalhes)
7. Selecione um nível de preço adequado
8. Clique em "Criar" para implantar o recurso
9. Quando a implantação for concluída, clique em "Ir para o recurso"
10. No painel à esquerda, em "Gerenciamento de recursos", selecione "Chaves e ponto de extremidade"
11. Copie uma das chaves e a URL do endpoint para usar na próxima etapa

### Configurar variáveis de ambiente

Defina o endpoint do modelo do Microsoft Foundry, a chave de API e o nome da implantação existente
no terminal que iniciará o aplicativo. O exemplo a seguir
é para PowerShell; substitua os marcadores localmente e nunca faça commit de chaves:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Em um shell POSIX, use `export` no lugar:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Para os recursos de segurança de conteúdo, defina:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

O aplicativo precisa de credenciais válidas. Se as configurações do Content Safety estiverem ausentes,
serão usados valores de espaço reservado, que não autenticam; a ausência de um
endpoint do modelo também impede a inicialização. Não cole segredos em prompts nem
compartilhe saídas do terminal que os contenham.

### Iniciar o servidor MCP da calculadora

Em um terminal separado, siga as
[instruções do servidor Java da calculadora](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
para compilar e executar o servidor em localhost:8080. Mantenha-o em execução enquanto usa
o aplicativo. O cliente se conecta a `http://127.0.0.1:8080/mcp` por HTTP
Streamable.

## Descrição do projeto

Este projeto demonstra a integração do Model Context Protocol (MCP) com o LangChain4j para chamar serviços de calculadora. Os principais recursos incluem:

- Uso do MCP para conectar-se a um serviço de calculadora para operações matemáticas básicas
- Verificação de segurança de conteúdo em duas camadas, tanto nos prompts do usuário quanto nas respostas do bot
- Integração com um modelo implantado do Microsoft Foundry por meio do LangChain4j
- Uso do transporte HTTP Streamable para MCP (LangChain4j `StreamableHttpMcpTransport`)
- Desenvolvido com Java 25 LTS, Spring Boot 4.1.2 e LangChain4j 1.24.1

## Compilar e testar

```powershell
mvn clean verify
```

Execute isto a partir de `04-PracticalImplementation/samples/java/containerapp` e
espere que o Maven exiba `BUILD SUCCESS`. Se o Maven ou o Java não for encontrado, verifique as
versões instaladas e o terminal `PATH`; se os downloads de dependências falharem, verifique
a conexão com o registro e tente novamente após diagnosticar o erro.

Os testes offline iniciam um servidor de teste local e verificam se o cliente MCP consegue
descobrir, listar e chamar ferramentas usando a versão e os cabeçalhos HTTP exigidos.
Outros testes substituem o modelo e os serviços do Content Safety por implementações simuladas,
para que possam verificar a análise de entrada e saída sem o Azure. A lista de ferramentas
da calculadora é fixa; o cliente não se inscreve para receber alterações na lista de ferramentas.

O Microsoft Entra ID é o serviço de gerenciamento de identidade e acesso da Microsoft.
O Content Safety em tempo real, as chamadas ao modelo do Microsoft Foundry, o Entra ID e a
implantação no Azure exigem credenciais separadas e devem ser verificados de forma independente.
O aplicativo web é vinculado a `127.0.0.1` por padrão; revise a autenticação e as proteções
HTTP antes de expô-lo além da sua máquina.

## Integração com o Content Safety

O projeto verifica as entradas do usuário e as respostas do sistema:

1. **Verificação de entrada**: Todos os prompts do usuário são analisados em busca de categorias de conteúdo nocivo, como discurso de ódio, violência, automutilação e conteúdo sexual, antes do processamento.

2. **Verificação de saída**: O sistema verifica as respostas geradas usando os
   mesmos filtros de segurança de conteúdo. A análise exibe o texto verificado,
   incluindo respostas sinalizadas.

A verificação reduz os riscos, mas não garante que todo conteúdo nocivo seja
detectado. Analise as categorias e os limites do serviço para seu caso de uso.

## Cliente web

O aplicativo inclui uma interface web intuitiva que permite aos usuários interagir com o sistema Calculadora de Segurança de Conteúdo:

### Recursos da interface web

- Formulário simples e intuitivo para inserir prompts de cálculo
- Validação de segurança de conteúdo em duas camadas (entrada e saída)
- Feedback em tempo real sobre a segurança do prompt e da resposta
- Indicadores de segurança codificados por cores para facilitar a interpretação
- Design limpo e responsivo que funciona em vários dispositivos
- Exemplos de prompts seguros para orientar os usuários

### Usar o cliente web

1. Inicie o aplicativo:
   ```sh
   mvn spring-boot:run
   ```

2. Abra o navegador e acesse `http://localhost:8087`

3. Insira um prompt de cálculo na área de texto fornecida (por exemplo, "Calcule a soma de 24,5 e 17,3")

4. Clique em "Enviar" para processar sua solicitação

5. Veja os resultados, que incluirão:
   - Análise de segurança de conteúdo do seu prompt
   - O resultado calculado (se o prompt for seguro)
   - Análise de segurança de conteúdo da resposta do bot
   - Quaisquer avisos de segurança caso a entrada ou a saída tenha sido sinalizada

Para o exemplo acima, uma resposta bem-sucedida deve mostrar um resultado de `41.8`
e as duas análises de segurança. A redação do modelo pode variar. Se a inicialização falhar,
verifique as variáveis de ambiente e confirme se a calculadora está escutando na
porta 8080. Se as verificações ou chamadas ao modelo falharem, confira o endpoint, a
implantação, as credenciais e o acesso ao serviço correspondentes; não publique credenciais ao
compartilhar erros. Pressione Ctrl+C em cada terminal para interromper os dois processos locais.
Exclua todos os recursos de nuvem criados apenas para este exercício quando terminar.

## Verificar e continuar

**Verificação:** Passar pela verificação de entrada significa que a resposta gerada é segura
ou que o usuário tem autorização para chamar uma ferramenta? Não. O aplicativo verifica a
resposta separadamente, e a verificação não concede permissão nem garante
segurança.

O aplicativo verifica o prompt, chama o modelo e a calculadora para entradas aceitas
e verifica a resposta. O exemplo é uma demonstração local, não uma
barreira de segurança para produção.
Volte ao [exercício da lição](../../../README.md#exercise) ou continue para as
[práticas recomendadas](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->