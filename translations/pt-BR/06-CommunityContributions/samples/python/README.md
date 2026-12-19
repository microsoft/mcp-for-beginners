# Exemplo de contribuição com CSV local

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo estimado:** 45–90 minutos, sem incluir a configuração e
o download das dependências.

Este servidor criado para o currículo usa o SDK oficial do Python para demonstrar
uma contribuição útil sem banco de dados, modelo, chave de API ou serviço de rede.
Ele usa `mcp==2.3.0` e CPython `3.13.17`. A versão mínima do Python para o SDK
é 3.10; outros ambientes de execução não foram totalmente validados para este exemplo.

## O que você vai fazer

Execute um cliente que inicia um servidor local, descobre a ferramenta dele e pede que ela
resuma, filtre e converta texto CSV (valores separados por vírgula) . Em seguida, altere
o filtro do cliente e preveja o resultado. Você precisará de conhecimentos básicos de Python, JSON,
terminal e chamadas de ferramentas MCP, conforme a
[lição da comunidade](../../README.md).

Você precisará de uma cópia local deste repositório, CPython `3.13.17`, um terminal
e acesso à rede para instalar os pacotes fixados. Não é necessária uma conta nem uma chave de API.
Use dados sintéticos: não inclua dados CSV pessoais ou confidenciais no
código de exemplo, em problemas públicos ou em registros.

## Configuração e execução

Na raiz do repositório, entre no diretório do exemplo e crie um ambiente
Python isolado. A instalação dos pacotes requer acesso à rede; a execução do
exemplo, não.

No Windows PowerShell, com a versão selecionada do CPython em `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

No macOS ou Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Confira a saída da versão antes de continuar. Os testes e o cliente foram executados no
Linux com CPython `3.13.17`. As etapas exatas para criar um ambiente virtual limpo e usar
o CPython `3.13.17` no macOS e no Windows são **NÃO VERIFICADAS** porque não foram
executadas. No Windows com CPython `3.13.14`, ocorreram tempos limite intermitentes na descoberta e no
encerramento; isso não indica necessariamente um erro de configuração.
Para usar apenas o ambiente de execução, instale `requirements.txt` em vez disso; o comando de teste
precisa de `requirements-test.txt`.

O cliente inicia `csv_server.py` com o mesmo interpretador, envia uma solicitação real
`server/discover`, verifica e adota o resultado, lista a ferramenta e chama as
três operações. Ele fixa a revisão moderna; não recorre a um handshake
de inicialização legado. As falhas são propagadas em vez de serem exibidas
como resultados bem-sucedidos. O servidor grava mensagens do protocolo apenas em stdout;
os diagnósticos do SDK vão para stderr.

A saída JSON inclui `protocol: "2026-07-28"`, uma ferramenta chamada
`csv_processor`, um resumo com `rowCount: 2`, um filtro que retorna Grace em
Nova York e dois registros convertidos. `supported_versions` é a lista real anunciada pelo
servidor, não uma expectativa codificada de que ele ofereça suporte a
apenas uma revisão.

## Experimente um filtro diferente

1. Abra `client.py` em um editor de texto. Encontre `filter_value="York"` e altere
   `York` para `London`. Salve o arquivo.
2. No diretório do exemplo, execute novamente o cliente usando o mesmo interpretador:
   `.\.venv\Scripts\python.exe client.py` no PowerShell ou
   `.venv/bin/python client.py` no macOS/Linux.
3. Em `results.filter`, espere que `filteredRowCount` seja `1` e que `data` seja
   Ada em Londres, em vez de Grace em Nova York. O resumo e a
   conversão ainda incluirão os dois registros.
4. Altere `London` de volta para `York` e salve. Execute novamente o cliente e os testes para
   restaurar e verificar o exemplo original.

Por que o filtro encontrou Londres? Ele verifica se o valor do filtro ocorre
como uma substring literal que diferencia maiúsculas de minúsculas no campo `city` .

## Solução de problemas

- **A versão do Python é diferente ou o comando não foi encontrado:** Instale o CPython
  `3.13.17` e confira se o interpretador com versão especificada está no caminho do terminal.
  Recrie o ambiente virtual com esse interpretador.
- **Falha na instalação dos pacotes:** verifique o acesso à rede e execute novamente o comando de instalação
  neste diretório. Os requisitos dos testes também instalam o SDK.
- **`No module named mcp` ou `pytest`:** use o Python do ambiente virtual
  mostrado acima e instale `requirements-test.txt` nesse ambiente.
- **`server/discover` atinge o tempo limite:** confirme se o ambiente virtual usa a versão do Python e as dependências
  documentadas e tente novamente. O cliente aguarda
  dez segundos por uma resposta; a inicialização lenta do servidor pode exceder esse limite.
- **Erro relacionado aos cabeçalhos CSV ou à largura das linhas:** forneça cabeçalhos exclusivos e não vazios
  e a mesma quantidade de campos em cada linha. Consulte os limites abaixo.
- **O cliente ou os testes falham após o experimento com o filtro:** restaure `York` em
  `client.py`; o teste do cliente documentado espera o exemplo original.

## Contrato da ferramenta

Todas as chamadas exigem `csv_data` (texto CSV) e `operation`.

| Operação | Argumentos adicionais | Resultado estruturado |
| --- | --- | --- |
| `summary` | Nenhum | Colunas, contagens e as cinco primeiras linhas de amostra |
| `filter` | `filter_column`, `filter_value` | Contagens e registros correspondentes |
| `convert` | Nenhum | `columns`, `rowCount`, todas as linhas em `data` |

Os campos do resumo são `columns`, `columnCount`, `rowCount`, e `sampleRows`.
Os campos do filtro são `originalRowCount`, `filteredRowCount`, e `data`.

A filtragem é uma correspondência por **substring literal** , não uma expressão regular. Um valor de filtro vazio corresponde a todas as linhas. Argumentos de filtro em
outra operação são erros. A conversão preserva os valores como strings,
incluindo identificadores como
. Um CSV que contém apenas o cabeçalho é válido e retorna `"001"`nenhuma linha de dados.
O servidor aceita no máximo 16.384 bytes UTF-8, 100 linhas de dados e 32 colunas.

Os cabeçalhos não podem estar vazios e devem ser exclusivos, e cada registro deve ter a mesma largura que os cabeçalhos.
Vírgulas e quebras de linha entre aspas são compatíveis. Registros em branco sem campos
são rejeitados por incompatibilidade de largura. Entradas ausentes, operações não compatíveis,
CSV malformado e limites excedidos geram resultados de erro visíveis na ferramenta.
O servidor não aceita URLs, abre arquivos, avalia fórmulas nem infere

tipos de dados numéricos. A conversão retorna registros compatíveis com JSON; não
exporta uma planilha. Estes são limites no nível da aplicação, não limites de tamanho de mensagem ou de taxa
no nível do transporte. Um host ainda deve limitar as mensagens recebidas,
a simultaneidade e os recursos totais do processo. Este exercício local não
demonstra implantação HTTP remota, autenticação, publicação em registro
ou integração com a interface do host.
Testes

## exercita o SDK oficial instalado com subprocessos reais

`python -m pytest -q` usando stdio, sem um transporte simulado. Abrange a descoberta, o esquema de entrada
gerado, as três operações, a filtragem literal, campos entre aspas, valores
de string preservados, resultados vazios, entradas malformadas, limites exatos e violações
de limites, além do cliente documentado. Um teste de protocolo bruto verifica os metadados modernos,
envelopes de resultado completos e a rejeição de versões não compatíveis
sem enviar
. `initialize`.

Não há etapa de compilação/para estes arquivos de código-fonte Python. Instalação,
importações, testes e execução completa do cliente são as verificações executáveis relevantes; isto não é uma compilação de distribuição empacotada.
Referências

## O comportamento de CSV é código do currículo, não uma biblioteca padrão integrada do MCP.

Para explorar as APIs do SDK usadas aqui, consulte:
esquemas derivados de tipos e o nome oficial do pacote.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`registro de ferramentas e atendimento por stdio.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  para falhas visíveis na aplicação.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` modo de cliente fixado e descoberta tipada
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  de listagem/e de resultados de chamadas./Referência do protocolo:
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` versionamento e compatibilidade do MCP `adopt`.

Principais conclusões
[O cliente descobre uma ferramenta local e a chama com texto CSV. O servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## retorna resultados estruturados, preserva strings e rejeita entradas inválidas.

Próximos passos
Volte à

## lição da comunidade

, ou continue para [Lições das primeiras adoções](../../README.md)Liçōes das primeiras adoções
[Lições das primeiras adoções](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->