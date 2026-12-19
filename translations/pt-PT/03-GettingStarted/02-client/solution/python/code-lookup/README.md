# Exercício opcional: pesquisa local de código através de stdio

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** e **mcp==2.3.0**, tal como na
[configuração do cliente Python](../README.md). Também precisará do Git.

Crie um repositório Git descartável, selecione-o explicitamente e use um cliente MCP
para descobrir e chamar uma ferramenta de pesquisa local. Não é necessária uma conta na cloud.
Depois de instalar a dependência fixada, o exercício não necessita de acesso à rede.

## Prepare um repositório descartável

A partir deste diretório, escolha uma **nova e vazia** pasta. Estes exemplos criam uma
pasta chamada `lookup-fixture` dentro do diretório temporário do sistema e copiam
apenas o exemplo incluído para lá. Se esse caminho já existir, escolha outro.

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

O cliente inicia `server.py` com o diretório selecionado, envia uma chamada real a
`server/discover`, lista `find_symbol`e chama-a para `parse_config`. O
resultado identifica a respetiva definição na linha 1 e uma chamada na linha 6 dentro de
`load_config`Experimente editar o ficheiro descartável `example.py` e voltar a executar o cliente.
Quando terminar, remova apenas a pasta descartável que criou.

## Compreenda os limites

- Selecionar uma pasta não é o mesmo que criar uma sandbox. O processo do servidor tem as permissões do sistema operativo do utilizador que o iniciou.
  Use uma pasta descartável,
  inspecione qualquer servidor antes de o executar e aplique isolamento ao nível do sistema operativo, se necessário.
- Este exemplo lê apenas `example.py` e não cria um índice nem cache.
  Outros servidores locais de pesquisa de código podem escrever índices ou caches. `git init`
  Ele próprio escreve um `.git` diretório.
- Este cliente não se liga a um modelo. Um cliente ligado a um modelo pode enviar
  as linhas de código-fonte devolvidas ao seu fornecedor. Reveja os dados e as permissões antes de
  ativar essa integração; não envie segredos.
- A ferramenta analisa sintaxe Python sem executar o ficheiro. Comunica chamadas diretas a nomes, não um grafo completo ou verificado de chamadas: aliases, métodos,
  chamadas dinâmicas, importações e comportamento em tempo de execução exigem uma análise separada.
  As chamadas em decoradores e valores predefinidos de funções são atribuídas à função envolvente,
  ou ao âmbito do módulo se não houver nenhuma. Lê, no máximo, 64 KiB
  e rejeita um
  symlink `example.py`.

Execute os [testes Python partilhados do Módulo 03](../../../../tests/python/README.md)
para testar a descoberta, as chamadas e o tratamento de erros. Como exemplo da comunidade,
[Sem](https://github.com/Ataraxy-Labs/sem) é um servidor de pesquisa de código de código aberto
que aplica ideias relacionadas a repositórios reais. Não é necessário nem
recomendado por este exercício.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->