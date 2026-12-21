# Exemplo de contribuição CSV local

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Tempo estimado:** 45–90 minutos, excluindo a configuração e as
transferências de dependências.

Este servidor desenvolvido para o currículo utiliza o SDK oficial de Python para demonstrar
uma contribuição útil sem base de dados, modelo, chave de API ou serviço de rede.
Utiliza `mcp==2.3.0` e CPython `3.13.17`. A versão mínima de Python do SDK
é 3.10; os outros runtimes não foram totalmente validados para este exemplo.

## O que vai fazer

Executar um cliente que inicia um servidor local, descobre a ferramenta e lhe pede para
resumir, filtrar e converter CSV (valores separados por vírgulas) texto. Em seguida, alterar o filtro do
cliente e prever o resultado. Vai precisar de conhecimentos básicos de Python, JSON,
terminal e chamadas de ferramentas MCP, adquiridos na
[lição da comunidade](../../README.md).

Vai precisar de uma cópia local deste repositório, de CPython `3.13.17`, de um terminal
e de acesso à rede para instalar os pacotes fixados. Não é necessária uma conta nem uma chave de API.
Utilize dados sintéticos: não inclua dados CSV pessoais ou confidenciais no
código de exemplo, em problemas públicos ou em registos.

## Configurar e executar

A partir da raiz do repositório, aceda ao diretório do exemplo e crie um ambiente
Python isolado. A instalação dos pacotes requer acesso à rede; a execução do
exemplo, não.

No Windows PowerShell, com o CPython selecionado em `PATH`:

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

Verifique o resultado da versão antes de continuar. Os testes e o cliente foram executados em
Linux com CPython `3.13.17`. Os passos exatos para criar um ambiente virtual limpo e o
CPython `3.13.17` no macOS e no Windows são **NÃO VERIFICADOS** porque não foram
executados. No Windows com CPython `3.13.14`, ocorreram timeouts intermitentes na descoberta e no
encerramento; estes não indicam necessariamente um erro na configuração.
Para utilizar apenas o runtime, instale `requirements.txt` em vez disso; o comando de teste
precisa de `requirements-test.txt`.

O cliente inicia `csv_server.py` com o mesmo interpretador, envia um
`server/discover`real, verifica e adota o respetivo resultado, lista a ferramenta e executa as
três operações. Fixa a revisão moderna; não recorre a um handshake de inicialização
legado. Os erros são propagados em vez de serem apresentados
como resultados bem-sucedidos. O servidor escreve as mensagens do protocolo apenas em stdout;
os diagnósticos do SDK vão para stderr.

O resultado JSON inclui `protocol: "2026-07-28"`, uma ferramenta com o nome
`csv_processor`, um resumo com `rowCount: 2`, um filtro que devolve Grace em
Nova Iorque e dois registos convertidos. `supported_versions` é a lista efetivamente
anunciada pelo servidor, não uma expectativa predefinida de que suporta
apenas uma revisão.

## Experimente um filtro diferente

1. Abra `client.py` num editor de texto. Procure `filter_value="York"` e altere
   `York` para `London`. Guarde o ficheiro.
2. A partir do diretório do exemplo, volte a executar o cliente com o mesmo interpretador:
   `.\.venv\Scripts\python.exe client.py` no PowerShell ou
   `.venv/bin/python client.py` no macOS/Linux.
3. Em `results.filter`, espere que `filteredRowCount` seja `1` e que `data` seja
   inclua Ada em Londres, em vez de Grace em Nova Iorque. O resumo e a
   conversão continuam a incluir ambos os registos.
4. Altere `London` novamente para `York` e guarde. Volte a executar o cliente e os testes para
   restaurar e verificar o exemplo original.

Porque é que o filtro encontrou Londres? Verifica se o valor do filtro ocorre
como uma subcadeia literal sensível a maiúsculas e minúsculas no campo `city` .

## Resolução de problemas

- **A versão do Python é diferente ou o comando não é encontrado:** Instale o CPython
  `3.13.17` e certifique-se de que o interpretador com versão indicada está no PATH do terminal.
  Recrie o ambiente virtual com esse interpretador.
- **A instalação dos pacotes falha:** verifique o acesso à rede e volte a executar o comando de instalação
  a partir deste diretório. Os requisitos de teste também instalam o SDK.
- **`No module named mcp` ou `pytest`:** utilize o Python do ambiente virtual
  indicado acima e instale `requirements-test.txt` nesse ambiente.
- **`server/discover` expira:** confirme que o ambiente virtual utiliza a versão de Python e as dependências
  documentadas e, em seguida, tente novamente. O cliente aguarda
  dez segundos por uma resposta; o arranque lento do servidor pode exceder esse limite.
- **Erro relativo aos cabeçalhos CSV ou à largura das linhas:** forneça cabeçalhos únicos e não vazios
  e o mesmo número de campos em cada linha. Consulte os limites abaixo.
- **O cliente ou os testes falham depois da experiência com o filtro:** Restaure `York` em
  `client.py`; o teste do cliente documentado espera o exemplo original.

## Contrato da ferramenta

Todas as chamadas requerem `csv_data` (texto CSV) e `operation`.

| Operação | Argumentos adicionais | Resultado estruturado |
| --- | --- | --- |
| `summary` | Nenhum | Colunas, contagens, primeiras cinco linhas de exemplo |
| `filter` | `filter_column`, `filter_value` | Contagens e registos correspondentes |
| `convert` | Nenhum | `columns`, `rowCount`, todas as linhas em `data` |

Os campos de resumo são `columns`, `columnCount`, `rowCount`, e `sampleRows`.
Os campos do filtro são `originalRowCount`, `filteredRowCount`, e `data`.

A filtragem procura uma **subcadeia literal** sensível a maiúsculas e minúsculas, não uma expressão
regular. Um valor de filtro vazio corresponde a todas as linhas. Os argumentos de filtro noutra
operação são erros. A conversão preserva os valores como cadeias de caracteres,
incluindo identificadores como `"001"`. Um CSV que contenha apenas cabeçalhos é válido e devolve
zero linhas de dados.

O servidor aceita, no máximo, 16 384 bytes UTF-8, 100 linhas de dados e 32 colunas.
Os cabeçalhos têm de ser não vazios e únicos, e cada registo tem de corresponder à largura dos
cabeçalhos. São suportadas vírgulas e novas linhas entre aspas. Os registos vazios sem campos
são rejeitados por incompatibilidade de largura. A falta de entradas, as operações não suportadas,
o CSV malformado e os limites excedidos geram resultados de erro visíveis da ferramenta.

O servidor não aceita URLs, não abre ficheiros, não avalia fórmulas nem infere
tipos de dados numéricos. A conversão devolve registos compatíveis com JSON; não
exporta uma folha de cálculo. Estes são limites ao nível da aplicação, não limites ao nível do
transporte relativos ao tamanho das mensagens ou à frequência de pedidos. Um anfitrião deve ainda limitar as mensagens recebidas,
a simultaneidade e os recursos totais do processo. Este exercício local não
demonstra a implementação HTTP remota, a autenticação, a publicação num registo
nem a integração com a interface do anfitrião.

## Testes

`python -m pytest -q` exercita o SDK oficial instalado com subprocessos reais e
stdio, não um transporte simulado. Abrange a descoberta, o esquema de entrada
gerado, as três operações, a filtragem literal, os campos entre aspas, a preservação
dos valores de cadeia de caracteres, os resultados vazios, as entradas malformadas, os limites exatos e as respetivas
violações, bem como o cliente documentado. Um teste da comunicação direta verifica os metadados modernos,
os envelopes completos dos resultados e a rejeição de versões não suportadas
sem enviar `initialize`.

Não existe uma etapa de compilação/ou de construção para estes ficheiros de código-fonte Python. A instalação,
as importações, os testes e a execução do cliente de ponta a ponta são as verificações executáveis relevantes; isto não é uma compilação
de uma distribuição empacotada.

## Referências

O comportamento CSV é código do currículo, não uma biblioteca padrão integrada no MCP.
Para explorar as APIs do SDK utilizadas aqui, consulte:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, os esquemas derivados dos tipos e o nome oficial do pacote.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registo de ferramentas e disponibilização por stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` para falhas visíveis da aplicação.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  modo de cliente fixado e descoberta tipada/de lista/de chamada.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` e `adopt`.

Referência do protocolo:
[versionamento e compatibilidade do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Principais conclusões

O cliente descobre uma ferramenta local e chama-a com texto CSV. O servidor
devolve resultados estruturados, preserva as cadeias de caracteres e rejeita entradas inválidas.

## O que se segue

Regresse à [lição da comunidade](../../README.md), ou continue para
[Lições da adoção inicial](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->