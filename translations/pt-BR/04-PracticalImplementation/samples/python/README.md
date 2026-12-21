# Servidor e cliente práticos em Python

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython `3.13.17`, o SDK oficial `mcp` SDK `2.3.0`, e pytest `9.2.0`.
Esta é uma opção na [lição prática de implementação](../../README.md):
reserve de 60 a 120 minutos para a lição, sem contar a configuração e os downloads. Você
deve saber executar Python e entender ferramentas e recursos.
Você executará o cliente, acompanhará uma chamada de ferramenta e distinguirá um prompt de uma
resposta do modelo.
Um SDK é uma biblioteca para criar um aplicativo MCP. Um modelo de recurso
descreve uma família de endereços de recursos, como `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) expõe estes recursos:

| Tipo | Nome ou URI | Finalidade |
| --- | --- | --- |
| Ferramenta | `completion` | Retornar uma resposta simulada de `demo-model` |
| Ferramenta | `add` | Somar dois inteiros |
| Recurso | `models://` | Descrever o modelo de demonstração local |
| Modelo de recurso | `greeting://{name}` | Retornar uma saudação personalizada |
| Prompt | `review_code` | Criar um prompt para revisão de código |

Nenhum provedor de modelo é contatado. Os parâmetros de temperatura e de tokens são
valores ilustrativos, não evidências de geração ou uso real do modelo.
Tokens são partes de texto usadas por um modelo; a temperatura normalmente influencia
o quanto as respostas de um modelo variam. Nenhuma dessas configurações altera esta simulação.

## Instalar e executar

Neste diretório, usando o interpretador Python desejado:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) inicia e encerra seu próprio subprocesso do servidor usando o
mesmo interpretador Python. Não inicie outro servidor em um terminal separado.
Ele imprime um JSON contendo a versão descoberta, os nomes das ferramentas, a soma, a `12`,
conclusão simulada, a descrição do modelo, a saudação e o prompt de revisão.
Por exemplo, localize `"sum": "12"` e `"greeting": "Hello, MCP Explorer!"`.

Se a ativação estiver bloqueada, execute
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
e então `.\.venv\Scripts\python.exe client.py` sem ativar o ambiente. Use esse
mesmo interpretador para os testes abaixo. Se uma importação falhar, verifique se a
instalação foi concluída com sucesso para o interpretador que executa o cliente.

**Limitação do Windows:** A descoberta excedeu o tempo limite durante os testes com Python
`3.13.14` e `mcp` `2.3.0`. A configuração acima remove o buffer do cliente, mas o
SDK não encaminha `PYTHONUNBUFFERED` para o subprocesso do servidor. Para remover o buffer desse
processo, configure explicitamente `env={"PYTHONUNBUFFERED": "1"}` em
`StdioServerParameters` ou adicione `-u` antes do script do servidor nos argumentos do Python
. Nenhuma das alterações é uma solução comprovada para os tempos limite de paginação.

Para permitir que outro cliente stdio inicie o servidor, configure `python server.py`.
Executar esse comando diretamente faz com que ele aguarde mensagens MCP pela interface padrão de
entrada/saída (stdio). Os logs do servidor são enviados para a saída de erro padrão (stderr), nunca para
a saída padrão (stdout), que transporta mensagens do protocolo. Não há um
ouvinte remoto nem OAuth neste exemplo. OAuth é uma estrutura para conceder acesso a
serviços.

## Entender a descoberta do protocolo atual

A descoberta permite que um cliente saiba o que o servidor oferece. O cliente seleciona
`mode="2026-07-28"` para que não possa usar silenciosamente uma versão mais antiga
versão. No SDK `2.3.0`, selecionar uma versão também preenche previamente um resultado de descoberta local
Chamar `session.discover()` sozinho pode retornar esse resultado salvo
sem consultar o servidor. Para verificar o servidor real, o cliente envia
`session.send_discover`, valida a resposta, verifica a versão oferecida,
e então usa essa resposta.

As solicitações subsequentes incluem a versão do protocolo e os metadados do cliente,
informações que identificam o cliente. Não há `initialize` /
`notifications/initialized` troca neste fluxo moderno.

## Executar os testes

```powershell
python -m pytest -q tests
```

As cinco verificações iniciam servidores reais do SDK, exercitam todos os recursos, rejeitam
modelos não compatíveis e argumentos malformados, executam os dois clientes documentados
e verificam os metadados brutos dos resultados stdio e os erros de versão não compatível.
O conjunto de testes também abrange o
[servidor e o cliente de paginação](../../pagination/README.md), incluindo todas as
páginas, cursores expirados e inválidos e recursos ausentes.

## Inspecionar o servidor

Siga a [configuração do Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Mantenha o ambiente virtual ativo para que o Inspector inicie o mesmo interpretador
e o SDK instalado.

## Verificar e continuar

Encontre `add` em [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) e sua chamada em [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Por que `review_code` não é, por si só, uma revisão de código? Ele retorna um prompt; não
chama um modelo.

O cliente descobre o servidor e usa suas ferramentas, recursos e prompt.
A resposta de conclusão é simulada, não gerada por um modelo. Volte para
o [exercício da lição](../../README.md#exercise) ou experimente
[a paginação](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->