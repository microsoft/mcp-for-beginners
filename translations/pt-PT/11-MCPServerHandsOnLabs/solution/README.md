# Solução de base de dados de retalho e recuperação

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use **CPython 3.13.17**, **mcp 2.3.0**, e o opcional **Inspector 2.18.0**.
Esta é a aplicação executável partilhada para
[todos os 13 laboratórios do módulo 11](../README.md). Comece pela
[introdução](../00-Introduction/README.md), depois use este guia para a configuração.
Cada laboratório demora 45–90 minutos, sem contar a configuração, as transferências e o aprovisionamento.

## O que vai criar

A aplicação expõe ferramentas de estado de funcionamento, esquema, resumo de vendas, pesquisa semântica/híbrida,
e recomendação. O servidor utiliza o `MCPServer` router oficial.
Os clientes fazem a descoberta explicitamente com `mode="2026-07-28"`. Se não for selecionada uma loja,
é utilizado um pedido com várias rondas (MRTR): o servidor pede dados e o cliente
repete o pedido com a resposta. Os testes inspecionam resultados concluídos e resultados que requerem dados
na ligação stdio efetiva.

Em produção, utiliza-se PostgreSQL/com pgvector e Azure OpenAI no Microsoft Foundry.
Os testes substituem apenas esses limites externos através de injeção no construtor.
Não existe uma opção de simulação para produção, uma alternativa de vetores fictícios, uma ferramenta SQL arbitrária
nem um recetor HTTP sem autenticação.

## Executar sem serviços externos

A partir da raiz do repositório, no PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirme que o Python indica `3.13.17`. No macOS e/Linux, substitua por
`.venv/bin/python` e pela sintaxe correspondente da shell.

Os requisitos de teste incluem os requisitos de execução. Todas as versões diretas de execução
estão fixadas em [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Os requisitos de teste
também instalam um analisador PostgreSQL para verificar a sintaxe SQL. Não é necessário iniciar sessão na cloud, nem dispor de uma
base de dados, daemon do Docker, serviço pago ou anfitrião de ambiente de trabalho.

Se não estiver disponível `TEST_DATABASE_URL` é indicada uma única omissão explícita relativa à base de dados ativa. Uma
execução offline bem-sucedida não tem testes falhados; a omissão não verifica RLS.
As simulações offline são código exclusivo dos testes em `tests/fakes.py` e
`tests/stdio_server.py`; não os execute como servidor de produção.

## Configurar a aplicação real

Consulte [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Se for útil, copie-o localmente, mas tenha em conta que
o Python não carrega `.env` automaticamente. Forneça os valores através da shell
ou do anfitrião. Nunca submeta cadeias de ligação ou tokens preenchidos.

| Definição | Significado |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg restrito e protegido por palavra-passe; não é uma credencial de superutilizador para aprovisionamento/superutilizador |
| `ALLOWED_STORES` | IDs de loja separados por vírgulas, selecionados pelo operador local de confiança; por exemplo `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opcional até à ingestão da pesquisa/: ponto final de recurso HTTPS sem caminho de projeto |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nome da implementação de embeddings compatível que utiliza efetivamente |
| `EMBEDDING_DIMENSIONS` | `1536`, correspondente ao esquema e ao adaptador |
| `INGEST_DATABASE_URL` | DSN de ingestão exclusivo do operador; nunca fornecido a um anfitrião MCP |
| `TEST_DATABASE_URL` | Base de dados descartável com dados de exemplo, ativada voluntariamente e utilizando a credencial de execução restrita |

Este é um limite de confiança **stdio local**. Não aceite `ALLOWED_STORES` de
chamadores de ferramentas, metadados do cliente ou cabeçalhos HTTP não verificados. Para disponibilizar o serviço remotamente a/vários utilizadores,
conclua [a conceção adicional de autorização](../02-Security/README.md)
antes de expor um recetor.

## Aprovisionar PostgreSQL

Utilize uma nova base de dados descartável dedicada, com pgvector disponível e uma configuração adequada de
palavra-passe,/TLS e/rede. Enquanto operador de aprovisionamento, aplique
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) uma vez e, em seguida, [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Siga [o laboratório de bases de dados](../04-Database/README.md) para os passos relativos à palavra-passe da/função.

O esquema cria uma função `mcp_reader` com permissões apenas de SELECT e força RLS em todas as
tabelas de inquilinos. Dê à aplicação uma credencial separada, que não seja proprietária, herdando esta função. Nunca
lhe conceda privilégios de superutilizador, `BYPASSRLS`permissões de escrita ou criação arbitrária de esquemas.
Na inicialização, são recusadas funções com contornos de segurança óbvios; as permissões da base de dados e a/propriedade ainda precisam de
ser revistas pelo operador e verificadas num ambiente ativo.

Os dados de exemplo são sintéticos e têm totais conhecidos: a receita de casacos de chuva em Seattle é
`"160.00"` para duas unidades; a receita de luvas de jardinagem em Redmond é `"36.00"` para três.
O script de dados de exemplo não inventa embeddings.

## Executar com dependências reais

Com `DATABASE_URL` e `ALLOWED_STORES=seattle` fornecidos, execute:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Introduza o DSN de execução completo na mensagem mascarada, por exemplo
`postgresql://zava_app:<password>@<host>:5432/zava_lab` utilizando a sua
palavra-passe e anfitrião reais. Codifique os caracteres reservados da palavra-passe em percentagem
conforme necessário para os URIs de ligação PostgreSQL. Não cole credenciais num ficheiro sujeito a controlo de versões
nem num pedido de suporte.
A variável de ambiente resultante pode ser lida por este processo e pelos seus
processos subordinados; utilize um terminal de confiança e, quando terminar, limpe-a com
`Remove-Item Env:DATABASE_URL`.

O cliente utiliza o Python deste ambiente para iniciar `server.py`, faz a descoberta explicitamente
e pede o relatório de vendas de Seattle. O comando do anfitrião para o
próprio servidor é `python server.py` utilizando este ambiente virtual.
Aguarda a entrada MCP stdio; não é um URL de navegador.

Só a pesquisa e a ingestão requerem configuração do Foundry. Utilize
[o laboratório de pesquisa](../07-Semantic-Search/README.md) para conceder acesso à identidade do fornecedor separada, gerar vetores reais com
e comparar os resultados `python ingest.py`de
pesquisa semântica,/híbrida e/de recomendação. Uma alteração do modelo requer
nova ingestão, em vez de misturar espaços vetoriais.

## Verificar o isolamento real do PostgreSQL

Defina `TEST_DATABASE_URL` para a credencial de execução restrita da base de dados
dedicada, já preenchida com dados de exemplo. Em seguida, execute a partir de `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Primeiro, defina `DATABASE_URL` utilizando a mensagem mascarada acima. O teste em ambiente ativo necessita de
permissão para aceder a ambas as lojas com dados de exemplo; por isso, utilize a credencial da base de dados restrita
do laboratório 04, e não uma credencial de aprovisionamento. Limpe ambas as variáveis de ambiente quando
terminar os exercícios em ambiente ativo.

O teste não aprovisiona nem/elimina bases de dados, cria funções ou implementa qualquer elemento.
Verifica a recusa real de RLS sem contexto, o acesso a ambas as lojas numa ligação reutilizada,
operações simultâneas, limpeza após reversão e recusa de escritas. Sem o DSN,
pytest ignora estas verificações; as simulações não comprovam o comportamento real de RLS.

## O que aprendeu

Uma aplicação coerente pode ensinar encaminhamento de protocolo, acesso seguro à base de dados, recuperação
e limites operacionais, sem duplicar excertos incompletos.
Regresse ao [mapa da lição](../README.md) ou comece pela
[introdução](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->