# Configuração do ambiente

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
A [configuração da solução](../solution/README.md) é o manual de execução de referência.
Reserve 45–90 minutos para o laboratório, sem contar as transferências nem o aprovisionamento na cloud.
Leia [segurança](../02-Security/README.md) primeiro e tenha Python, Git e um
editor disponível. Uma base de dados e o Azure são opcionais para o exercício offline.

## Objetivos de aprendizagem

- Instalar e configurar ferramentas de desenvolvimento.
- Aprovisionar os recursos do Azure necessários para os exercícios opcionais com fornecedores.
- Configurar o PostgreSQL e contentores opcionais.
- Validar a conectividade antes de utilizar MCP.
- Resolver problemas de configuração e falhas de dependências.
- Compreender a estrutura de ficheiros e o fluxo de trabalho de desenvolvimento.

## Começar offline

Instale a versão suportada do CPython a partir de
[Transferências do Python](https://www.python.org/downloads/release/python-31317/).
Utilize Git e um editor. Na raiz do repositório, no PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirme que o interpretador indica `3.13.17`. O conjunto de testes offline utiliza dependências externas apenas para testes com o SDK MCP real. Não precisa de credenciais de base de dados
externas apenas para testes com o SDK MCP real. Não precisa de credenciais de base de dados/nuvem
credenciais. É esperado que um teste RLS ativo seja explicitamente ignorado sem
`TEST_DATABASE_URL`; isso não significa que o teste RLS tenha passado.

No macOS ou/Linux, utilize os mesmos comandos com `.venv/bin/python` em vez do
caminho do executável do Windows e a sintaxe de variáveis de/ambiente da sua shell.
Não desative a verificação de certificados para corrigir uma transferência de pacote.

## Configurar uma base de dados real

Utilize uma **dedicada e descartável** base de dados PostgreSQL com pgvector instalado.
A disponibilidade das versões do PostgreSQL e do pgvector varia consoante o fornecedor e a
instalação. Utilize o
[laboratório de base de dados](../04-Database/README.md) para criar o esquema, inserir os dados iniciais e
criar uma conta de início de sessão restrita. A segurança da camada de transporte (TLS) protege o tráfego de rede
entre a aplicação e um serviço de base de dados.

Copie `.env.example` para `.env` para sua própria referência de configuração. Python
não carrega automaticamente este ficheiro. Forneça os valores através da shell ou do mecanismo
de segredos do seu anfitrião/. `.env` é ignorado pelo Git e excluído do contexto de compilação do
contentor. Uma variável de ambiente é um valor com nome fornecido
a um processo; um nome de origem de dados (DSN) é uma cadeia de ligação que identifica a
base de dados e a conta de início de sessão.

Defina `DATABASE_URL` para o DSN da conta de início de sessão restrita de runtime e defina
`ALLOWED_STORES=seattle` na configuração de um processo fidedigno. Não coloque palavras-passe
no histórico de comandos nem num ficheiro controlado pelo Git. No VS Code, utilize a configuração baseada em pedidos em
na configuração [laboratório 09](../09-VS-Code/README.md).

## Adicionar Microsoft Foundry apenas quando necessário

O esquema de/vendas/não necessita de uma implementação de embeddings. A pesquisa e a
ingestão necessitam. Utilizando o processo de aprovisionamento aprovado pela sua organização:

1. Selecione a subscrição, a região, o grupo de recursos e o orçamento pretendidos do Azure.
1. Aprovisione um recurso Azure OpenAI no Microsoft Foundry e implemente um
   modelo de embeddings que suporte as 1536 dimensões solicitadas pelo exemplo.
1. Conceda à identidade de/ingestão em runtime os privilégios mínimos necessários, como
   `Cognitive Services OpenAI User`, com âmbito limitado a esse recurso.
1. Defina `AZURE_OPENAI_ENDPOINT` para o ponto final do recurso e
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` para **o nome da sua implementação**.
1. Inicie sessão localmente com a identidade aprovada da CLI do Azure ou utilize a identidade gerida
   num ambiente Azure aprovado.

O ponto final do recurso não é um URL de projeto do Foundry. Não adivinhe o nome da
implementação de um modelo, a disponibilidade, os limites de tokens nem o custo com base num exemplo.
Siga [o guia atual de embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
O aprovisionamento na cloud e as chamadas faturáveis são exercícios opcionais, não fazem parte
do comando de teste predefinido.

## Fluxo de trabalho opcional com contentores

Utilize [o Dockerfile fornecido](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) como exercício local de empacotamento stdio
. Leia [as restrições de implementação](../10-Deployment/README.md)
antes de o executar. Não é necessário instalar o Docker, ativar a virtualização nem implementar
infraestrutura na cloud para o percurso offline.

## Resolver problemas camada a camada

| Sintoma | Verificar |
| --- | --- |
| Erro de importação do SDK | Confirme o interpretador selecionado e `mcp==2.3.0` nesse ambiente. |
| Variável de ambiente em falta | Forneça valores fidedignos para `DATABASE_URL` e `ALLOWED_STORES`; não adicione valores predefinidos permissivos. |
| Falha no acesso à base de dados | Verifique independentemente a palavra-passe, TLS, a rota de rede, a associação a funções, o esquema e a instalação do pgvector. |
| Relatório vazio | Verifique os dados sintéticos iniciais, as datas e a loja autorizada. Não desative o RLS. |
| 401 do fornecedor/403 | Verifique o público-alvo separado do token do fornecedor e a função da identidade com âmbito no recurso. |
| 404 do fornecedor | Verifique o ponto final do recurso e o nome real da implementação. |
| Erro de dimensão do vetor | Faça corresponder o esquema, a ingestão, os vetores de consulta e a configuração da implementação. Volte a ingerir após uma alteração do modelo. |
| O anfitrião utiliza um protocolo antigo | Atualize o anfitrião ou utilize o cliente oficial; não volte a mudar este exemplo para um handshake. |

## Exercício

Execute o percurso offline num ambiente virtual novo. Registe o interpretador,
a versão do SDK, o resultado do comando e as omissões explícitas. Em seguida, decida se pretende
aprovisionar serviços externos; mantenha esses resultados separados das evidências offline.

Verifique o resultado: o pytest deve terminar sem falhas. Sem
`TEST_DATABASE_URL`, o teste de base de dados ativo é ignorado; essa omissão não prova
que o isolamento do PostgreSQL funciona.

## O que aprendeu

Uma configuração útil começa com uma verificação local reproduzível, não com uma implementação na cloud.
[Anterior: segurança](../02-Security/README.md) |
[Seguinte: conceção da base de dados](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->