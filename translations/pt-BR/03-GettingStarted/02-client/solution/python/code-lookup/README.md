# Exercício opcional: busca local de código via stdio

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** e **mcp==2.3.0**, como na
[configuração do cliente Python](../README.md). Você também precisará do Git.

Crie um repositório Git descartável, selecione-o explicitamente e use um
cliente MCP para descobrir e chamar uma ferramenta local de busca. Não é necessária uma conta na nuvem.
Depois de instalar a dependência fixada, o exercício não precisa de acesso à rede.

## Prepare um repositório descartável

Neste diretório, escolha uma **nova e vazia** pasta. Estes exemplos criam uma
pasta chamada `lookup-fixture` dentro do diretório temporário do sistema e copiam
apenas o exemplo incluído para ela. Se esse caminho já existir, escolha outro.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS ou Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

O cliente inicia `server.py` com o diretório selecionado, envia uma solicitação real de
`server/discover`, lista `find_symbol`e a chama para `parse_config`. O
resultado identifica sua definição na linha 1 e uma chamada na linha 6 dentro de
`load_config`. Experimente editar o `example.py` descartável e executar o cliente novamente.
Ao terminar, remova apenas a pasta descartável que você criou.

## Entenda os limites

- Selecionar uma pasta não é o mesmo que usar uma sandbox. O processo do servidor tem as permissões do sistema operacional
  do usuário que o iniciou. Use uma pasta descartável,
  inspecione qualquer servidor antes de executá-lo e, se necessário, aplique isolamento no nível do sistema operacional.
- Este recurso de teste lê apenas `example.py` e não cria um índice nem um cache.
  Outros servidores locais de busca de código podem gravar índices ou caches. `git init`
  O próprio `.git` grava um diretório.
- Este cliente não se conecta a um modelo. Um cliente conectado a um modelo pode enviar
  as linhas de código-fonte retornadas ao provedor. Revise os dados e as permissões antes de
  ativar essa integração; não envie segredos.
- A ferramenta analisa a sintaxe do Python sem executar o arquivo. Ela relata chamadas diretas por nome,
  não um grafo de chamadas completo ou verificado: aliases, métodos,
  chamadas dinâmicas, importações e comportamento em tempo de execução exigem análises separadas.
  Chamadas em decoradores e valores padrão de funções são atribuídas à função
  que as contém ou ao escopo do módulo, se não houver uma. A ferramenta lê no máximo 64 KiB
  e rejeita um link simbólico `example.py`.

Execute os [testes Python compartilhados do Module 03](../../../../tests/python/README.md)
para testar a descoberta, as chamadas e o tratamento de erros. Como exemplo da comunidade,
[Sem](https://github.com/Ataraxy-Labs/sem) é um servidor de busca de código de código aberto
que aplica ideias relacionadas a repositórios reais. Ele não é necessário nem
endossado por este exercício.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->