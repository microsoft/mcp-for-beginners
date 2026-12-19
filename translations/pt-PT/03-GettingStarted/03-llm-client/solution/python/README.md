# Ligar um modelo a ferramentas MCP

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ligue um modelo a uma calculadora MCP local através de um cliente Python.

## O que vai aprender

Permitir que o modelo selecione uma ferramenta e devolva o respetivo resultado para a resposta final.

## Pré-requisitos

Utilize CPython **3.13.17**, **mcp==2.3.0**, e **openai==3.44.0**.
Precisa de um fornecedor compatível com OpenAI e de um modelo configurado.
Consulte o [exemplo de cliente Python](../../../02-client/solution/python/README.md)
para descoberta e stdio (entrada e saída padrão).

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

No macOS ou Linux, utilize `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`O passo de cópia preserva o ficheiro
`.env` existente.
Preencha `OPENAI_BASE_URL`, `OPENAI_API_KEY`, e `OPENAI_MODEL` em `.env`.
Utilize um ponto final compatível com OpenAI, como o do seu recurso do Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, e o nome do modelo implementado.
Nunca submeta `.env` nem envie as credenciais do fornecedor para o servidor MCP.
Mantenha o ficheiro privado; os pedidos ao fornecedor podem acarretar custos.
O fornecedor recebe o pedido, as descrições das ferramentas e os resultados das ferramentas. Utilize
exemplos não sensíveis e consulte as políticas de tratamento de dados do seu fornecedor.

```powershell
python client.py
```

para aprovar a `y` chamada
chamada. Uma recusa ou uma entrada não interativa resulta numa falha segura, sem chamar a
. O cliente apresenta a resposta final do modelo em `Add 2 to 20`. O resultado
aritmético correto é `22`, mas a formulação e o comportamento do modelo podem variar.

O cliente inicia `server.py` através de stdio, descobre explicitamente o servidor moderno
, anuncia os esquemas das ferramentas ao modelo, pede autorização antes de executar a ferramenta MCP selecionada
e devolve o resultado da ferramenta ao fornecedor para obter uma resposta final.
Os nomes de ferramentas desconhecidos e os argumentos JSON malformados geram erros explícitos.

## Resolução de problemas

Se faltar a variável `OPENAI_` , verifique se `.env` está neste diretório e contém o ponto final, a chave da API e o nome do modelo implementado. Se
o fornecedor rejeitar um pedido, verifique esses valores e a
disponibilidade da implementação sem partilhar a sua chave.
O que vai aprender e verificar

## O modelo seleciona a ferramenta; o cliente MCP executa-a. Um esquema de ferramenta descreve

os respetivos parâmetros de entrada. Manter a chamada original da ferramenta do assistente e o respetivo
identificador que associa um resultado a uma chamada
`tool_call_id` (na) conversa com o fornecedor permite ao modelo utilizar o resultado em vez de o adivinhar.
Execute os

testes Python partilhados [a partir da raiz do](../../../tests/python/README.md) repositório. O mock offline do fornecedor faz pedidos
através de um `add(2, 20)` cliente SDK real e verifica que
é devolvido ao fornecedor. `22` A execução na nuvem requer credenciais do fornecedor e um modelo implementado.
Padrão de origem:

cliente SDK oficial [Verifique se compreendeu](https://py.sdk.modelcontextprotocol.io/client/).

## Quem executa a ferramenta selecionada pelo modelo? O cliente MCP chama o servidor MCP,

que depois devolve o resultado ao modelo.
Resumo

## O cliente executa a ferramenta selecionada pelo modelo e devolve o respetivo resultado ao modelo.

O que se segue

## Prossiga com

a utilização de um servidor no VS Code [a utilização de um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->