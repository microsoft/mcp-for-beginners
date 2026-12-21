# Solução de banco de dados e recuperação para o varejo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use **CPython 3.13.17**, **mcp 2.3.0**, e o opcional **Inspector 2.18.0**.
Este é o aplicativo executável compartilhado por
[todos os 13 laboratórios do módulo 11](../README.md). Comece pela
[introdução](../00-Introduction/README.md), depois use este guia para a configuração.
Cada laboratório leva de 45 a 90 minutos, sem contar a configuração, os downloads e o provisionamento.

## O que você vai criar

O aplicativo expõe ferramentas somente de leitura para status, esquema, resumo de vendas e pesquisa semântica/híbrida,
além de recomendações. O servidor usa o `MCPServer` roteador
oficial. Os clientes fazem a descoberta explicitamente com `mode="2026-07-28"`. Quando não há uma loja selecionada,
usa-se uma solicitação de várias interações (MRTR): o servidor solicita uma entrada e o cliente
tenta novamente com a resposta. Os testes inspecionam os resultados concluídos e os que exigem entrada
na comunicação stdio real.

Em produção, usa-se PostgreSQL/com pgvector e Azure OpenAI no Microsoft Foundry.
Os testes substituem apenas esses limites externos por meio de injeção no construtor.
Não há opção para ativar mocks em produção, alternativa falsa para vetores, ferramenta de SQL arbitrário
nem listener HTTP sem autenticação.

## Executar sem serviços externos

No diretório raiz do repositório, no PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirme que o Python informa `3.13.17`. No macOS e no/Linux, substitua por
`.venv/bin/python` e use a sintaxe correspondente ao shell.

Os requisitos de teste incluem os requisitos de execução. Todas as versões diretas de execução
estão fixadas em [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Os requisitos de teste
também instalam um parser do PostgreSQL para verificações de sintaxe SQL. Não é necessário login na nuvem,
banco de dados, daemon do Docker, serviço pago nem host de desktop.

Se estiver ausente, `TEST_DATABASE_URL` isso gera uma única indicação explícita de que o teste com banco de dados ativo foi ignorado. Uma
execução offline bem-sucedida não tem testes com falha; o teste ignorado não verifica o RLS.
Os mocks offline são código exclusivo dos testes em `tests/fakes.py` e
`tests/stdio_server.py`; não os inicie como servidor de produção.

## Configurar o aplicativo real

Revise o arquivo [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Se for útil, faça uma cópia local, mas observe que
o Python não carrega `.env` automaticamente. Forneça os valores pelo shell
ou pelo host. Nunca faça commit de strings de conexão ou tokens preenchidos.

| Configuração | Significado |
| --- | --- |
| `DATABASE_URL` | DSN do PostgreSQL asyncpg restrito e protegido por senha; não é um login de/superusuário de provisionamento |
| `ALLOWED_STORES` | IDs de lojas separados por vírgulas, selecionados pelo operador local confiável, por exemplo `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opcional até a ingestão da/pesquisa: endpoint de recurso HTTPS sem caminho de projeto |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nome da implantação de embeddings compatível que você realmente usa |
| `EMBEDDING_DIMENSIONS` | `1536`, correspondente ao esquema e ao adaptador |
| `INGEST_DATABASE_URL` | DSN de ingestão exclusivo do operador; nunca fornecido a um host MCP |
| `TEST_DATABASE_URL` | Banco de dados descartável com dados iniciais, ativado opcionalmente e usando o login restrito de execução |

Este é um limite de confiança de **stdio local**. Não aceite `ALLOWED_STORES` de
chamadores de ferramentas, metadados do cliente nem cabeçalhos HTTP não verificados. Para atender/vários usuários
remotamente, conclua [o projeto adicional de autorização](../02-Security/README.md)
antes de expor um listener.

## Provisionar o PostgreSQL

Use um novo banco de dados descartável dedicado, com pgvector disponível e configurações adequadas de
senha,/TLS e/rede. Como operador de provisionamento, aplique
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) uma vez e, em seguida, [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Siga [o laboratório de banco de dados](../04-Database/README.md) para ver as etapas de configuração da senha da/função.

O esquema cria uma função com acesso somente de SELECT `mcp_reader` e impõe RLS em todas as tabelas de locatários. Dê ao aplicativo um login separado, que não seja proprietário e herde essa função. Nunca
conceda a ele privilégios de superusuário,
permissões de gravação, `BYPASSRLS`nem permissões para criar esquemas arbitrários.
Na inicialização, funções com bypass óbvio são recusadas; as permissões concedidas no banco de dados/e a propriedade ainda precisam de
revisão do operador e verificação em ambiente ativo.

Os dados iniciais são sintéticos e têm totais conhecidos: a receita de jaquetas de chuva em Seattle é
`"160.00"` para duas unidades; a receita de luvas de jardinagem em Redmond é `"36.00"` para três.
O script de dados iniciais não inventa embeddings.

## Executar com dependências reais

Com `DATABASE_URL` e `ALLOWED_STORES=seattle` fornecidos, execute:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Digite o DSN completo de execução no prompt oculto, por exemplo
`postgresql://zava_app:<password>@<host>:5432/zava_lab` usando sua própria
senha e host. Codifique em percentual os caracteres reservados da senha, conforme
necessário nos URIs de conexão do PostgreSQL. Não cole credenciais em um arquivo rastreado
nem em um chamado.
A variável de ambiente resultante pode ser lida por este processo e seus
processos filhos; use um terminal confiável e limpe-a ao terminar com
`Remove-Item Env:DATABASE_URL`.

O cliente usa o Python deste ambiente para iniciar `server.py`, faz a descoberta explicitamente
e solicita o relatório de vendas de Seattle. O comando do host para o
próprio servidor é `python server.py` usando este ambiente virtual.
Ele aguarda a entrada stdio do MCP; não é um URL de navegador.

Somente a pesquisa e a ingestão exigem configuração do Foundry. Use
[o laboratório de pesquisa](../07-Semantic-Search/README.md) para conceder acesso à identidade separada do provedor,
gerar vetores reais com `python ingest.py`e comparar
resultados semânticos,/híbridos/e de recomendação. Uma alteração de modelo exige nova ingestão compatível,
em vez de misturar espaços vetoriais.

## Verificar o isolamento do PostgreSQL real

Defina `TEST_DATABASE_URL` como o login de execução restrito para o banco de dados dedicado já preenchido com dados iniciais. Depois, execute a partir de
. `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Primeiro, defina `DATABASE_URL` usando o prompt oculto acima. O teste em ambiente ativo precisa de
permissão para acessar as duas lojas com dados iniciais; portanto, use o login restrito do banco de dados
do laboratório 04, não um login de provisionamento. Limpe as duas variáveis de ambiente quando
terminar os exercícios em ambiente ativo.

O teste não provisiona/nem remove bancos de dados, cria funções ou implanta qualquer coisa.
Ele verifica a negação real de RLS sem contexto, o acesso às duas lojas em uma conexão reutilizada,
operações simultâneas, limpeza após rollback e gravações negadas. Sem o DSN,
o pytest ignora essas verificações; mocks não comprovam o comportamento real do RLS.

## O que você aprendeu

Um único aplicativo coeso pode ensinar roteamento de protocolo, acesso seguro ao banco de dados, recuperação
e limites operacionais sem duplicar trechos incompletos.
Volte ao [mapa da lição](../README.md) ou comece pela
[introdução](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->