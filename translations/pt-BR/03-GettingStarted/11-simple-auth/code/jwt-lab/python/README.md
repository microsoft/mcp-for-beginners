# Aprenda sobre declarações JWT assinadas

Esta lição tem como referência [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Assine e verifique um token didático local sem iniciar um servidor MCP.

## O que você vai aprender

Identifique declarações JWT comuns e explique o que uma assinatura verifica.

## Pré-requisitos

Use o CPython **3.13.17** e **PyJWT[crypto]==2.15.1**.
Os exemplos de MCP relacionados usam **mcp==2.3.0**; este laboratório de pré-requisitos não
oferece um endpoint MCP.

## Configuração e execução

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O programa gera uma chave RSA efêmera, assina um JWT RS256 com validade de cinco minutos
e verifica a assinatura, o emissor, o público-alvo e a expiração antes de imprimir as declarações.
A chave e o token não são gravados em disco.

A saída é um dicionário Python que contém `iss` (emissor), `aud` (destinado
ao público), `sub` (sujeito), `client_id`, `scope`, `iat` (horário de emissão), e
`exp` (expiração). Os horários mudam a cada execução.

## O que você aprende

JSON Web Tokens (JWTs) contêm declarações: afirmações como quem emitiu um token e
para quem ele se destina. RS256 é um algoritmo de assinatura que usa uma chave privada
para assinar e uma chave pública para verificar. JWKS é um conjunto publicado de chaves públicas que
um verificador pode usar para validar assinaturas.

A assinatura de JWT demonstra integridade, não um login OAuth nem um servidor de autorização
O servidor. A chave gerada pelo exemplo serve apenas para aprendizado; não use este laboratório
para emitir tokens para o servidor protegido.
O [servidor MCP básico](../../basic/python/README.md) em vez disso, confia em um
JWKS de um emissor externo e exige um token de acesso vinculado a um recurso.

Execute os [testes compartilhados do Python](../../../../tests/python/README.md) a partir da
raiz do repositório para o laboratório e os casos reais de falha do verificador HTTP.
Este laboratório não implementa login interativo nem PKCE.

Referência: [uso do PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Solução de problemas

Se o Python não conseguir importar `jwt` ou `cryptography`, ative o ambiente virtual
e execute novamente `python -m pip install -r requirements.txt` neste diretório.

## Verifique sua compreensão

Assinar um JWT implementa login OAuth? Não. A assinatura demonstra integridade;
o login e a autorização exigem mecanismos adicionais.

## Resumo

Uma assinatura JWT protege as declarações contra modificações não detectadas; ela não
implementa login.

## Próximos passos

Continue com o [servidor MCP básico](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->