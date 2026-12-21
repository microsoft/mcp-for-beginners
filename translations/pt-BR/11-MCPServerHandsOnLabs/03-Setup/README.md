# Configuração do ambiente

Esta lição tem como alvo [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use o CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
A [configuração da solução](../solution/README.md) é o runbook oficial.
Reserve de 45 a 90 minutos para o laboratório, sem contar downloads e provisionamento na nuvem.
Leia [segurança](../02-Security/README.md) primeiro e tenha Python, Git e um
editor disponível. Um banco de dados e o Azure são opcionais para o exercício offline.

## Objetivos de aprendizagem

- Instalar e configurar ferramentas de desenvolvimento.
- Provisionar os recursos do Azure necessários para os exercícios opcionais com provedores.
- Configurar o PostgreSQL e contêineres opcionais.
- Validar a conectividade antes de usar o MCP.
- Solucionar problemas de configuração e falhas de dependência.
- Entender a estrutura de arquivos e o fluxo de trabalho de desenvolvimento.

## Comece offline

Instale a versão compatível do CPython disponível em
[downloads do Python](https://www.python.org/downloads/release/python-31317/).
Use Git e um editor. No PowerShell, a partir da raiz do repositório:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirme que o interpretador informa `3.13.17`. O conjunto de testes offline usa dependências externas
de teste com o SDK real do MCP. Ele não precisa de credenciais de banco de dados/ou da nuvem
. Espera-se que um teste RLS ativo seja explicitamente ignorado sem
`TEST_DATABASE_URL`; isso não significa que o RLS passou.

No macOS/e Linux, use os mesmos comandos com `.venv/bin/python` no lugar do
caminho do executável do Windows e a sintaxe de diretório/do ambiente do seu shell.
Não desative a verificação de certificados para corrigir um download de pacote.

## Configure um banco de dados real

Use um banco de dados PostgreSQL **descartável dedicado** com pgvector instalado.
A disponibilidade das versões do PostgreSQL e do pgvector varia conforme o provedor e a
instalação. Use o
[laboratório de banco de dados](../04-Database/README.md) para criar o esquema, inserir os dados iniciais e
criar um usuário com acesso restrito. A segurança da camada de transporte (TLS) protege o tráfego de rede
entre o aplicativo e um serviço de banco de dados.

Copie `.env.example` para `.env` usar como referência na sua própria configuração. O Python
não carrega esse arquivo automaticamente. Forneça os valores pelo shell ou pelo
mecanismo de segredos/do seu ambiente. `.env` é ignorado pelo Git e excluído do contexto de compilação do contêiner.
Uma variável de ambiente é um valor nomeado fornecido
a um processo; um nome da fonte de dados (DSN) é uma string de conexão que identifica o
banco de dados e o usuário.

Defina `DATABASE_URL` com o DSN do usuário restrito de tempo de execução e defina
`ALLOWED_STORES=seattle` na configuração de um processo confiável. Não coloque senhas
no histórico de comandos nem em um arquivo rastreado. No VS Code, use a configuração
baseada em solicitações em [laboratório 09](../09-VS-Code/README.md).

## Adicione o Microsoft Foundry somente quando necessário

As ferramentas de/esquema/e integridade de vendas não precisam de uma implantação de embeddings. A pesquisa e a
ingestão precisam. Usando o processo de provisionamento aprovado pela sua organização:

1. Selecione a assinatura do Azure, a região, o grupo de recursos e o orçamento pretendidos.
1. Provisione um recurso do Azure OpenAI no Microsoft Foundry e implante um
   modelo de embeddings compatível com as 1536 dimensões solicitadas pelo exemplo.
1. Conceda à/identidade de ingestão em tempo de execução o menor privilégio necessário, como
   `Cognitive Services OpenAI User`, com escopo limitado a esse recurso.
1. Defina `AZURE_OPENAI_ENDPOINT` com o endpoint do recurso e
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` com **o nome da sua implantação**.
1. Entre localmente com a identidade aprovada da CLI do Azure ou use a identidade
   gerenciada em um ambiente do Azure aprovado.

O endpoint do recurso não é uma URL de projeto do Foundry. Não tente adivinhar o nome da implantação do
modelo, sua disponibilidade, os limites de tokens ou o custo com base em um exemplo.
Siga [o guia atual de embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
O provisionamento na nuvem e as chamadas tarifadas são exercícios opcionais, não fazem parte
do comando de teste padrão.

## Fluxo de trabalho opcional com contêineres

Use [o Dockerfile fornecido](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) como exercício local de empacotamento
com stdio. Leia as [restrições de implantação](../10-Deployment/README.md)
antes de executá-lo. Não é necessário instalar o Docker, habilitar a virtualização nem implantar
infraestrutura na nuvem para seguir o caminho offline.

## Solucione problemas uma camada por vez

| Sintoma | Verificação |
| --- | --- |
| Erro ao importar o SDK | Confirme o interpretador selecionado e `mcp==2.3.0` nesse ambiente. |
| Variável de ambiente ausente | Forneça os valores confiáveis de `DATABASE_URL` e `ALLOWED_STORES`; não adicione padrões permissivos. |
| Falha no acesso ao banco de dados | Verifique separadamente a senha, o TLS, a rota de rede, a associação de função, o esquema e a instalação do pgvector. |
| Relatório vazio | Verifique os dados sintéticos iniciais, as datas e a loja autorizada. Não desative o RLS. |
| 401 do provedor/403 | Verifique o público do token separado do provedor e a função da identidade com escopo para o recurso. |
| 404 do provedor | Verifique o endpoint do recurso e o nome real da implantação. |
| Erro de dimensão do vetor | Compatibilize o esquema, os vetores de ingestão e de consulta e a configuração da implantação. Faça a ingestão novamente após uma alteração de modelo. |
| O host usa um protocolo antigo | Atualize o host ou use o cliente oficial; não altere este exemplo para voltar a usar um handshake. |

## Exercício

Execute o caminho offline em um ambiente virtual novo. Registre o interpretador,
a versão do SDK, o resultado do comando e os itens explicitamente ignorados. Depois, decida se vai
provisionar serviços externos; mantenha esses resultados separados das evidências offline.

Verifique o resultado: o pytest deve terminar sem falhas. Sem
`TEST_DATABASE_URL`, o teste ativo do banco de dados é ignorado; isso não prova
que o isolamento do PostgreSQL funciona.

## O que você aprendeu

Uma configuração útil começa com uma verificação local reproduzível, não com uma implantação na nuvem.
[Anterior: segurança](../02-Security/README.md) |
[Próximo: design de banco de dados](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->