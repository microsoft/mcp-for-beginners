# Aprenda sobre claims JWT assinadas

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Assine e verifique um token de aprendizagem local sem iniciar um servidor MCP.

## O que vai aprender

Identifique claims JWT comuns e explique o que uma assinatura verifica.

## Pré-requisitos

Utilize o CPython **3.13.17** e **PyJWT[crypto]==2.15.1**.
Os exemplos MCP relacionados utilizam **mcp==2.3.0**; este laboratório de pré-requisitos não
disponibiliza um endpoint MCP.

## Configuração e execução

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O programa gera uma chave RSA efémera, assina um JWT RS256 com validade de cinco minutos
e verifica a assinatura, o emissor, a audiência e a expiração antes de apresentar as claims.
A chave e o token não são gravados no disco.

O resultado é um dicionário Python que contém `iss` (emissor), `aud` (destinada
audiência), `sub` (sujeito), `client_id`, `scope`, `iat` (hora de emissão), e
`exp` (expiração). As horas mudam em cada execução.

## O que vai aprender

Os JSON Web Tokens (JWTs) transportam claims: afirmações como quem emitiu um token e
a quem se destina. RS256 é um algoritmo de assinatura que utiliza uma chave privada
para assinar e uma chave pública para verificar. JWKS é um conjunto publicado de chaves públicas que
um verificador pode utilizar para validar assinaturas.

A assinatura de JWT demonstra integridade, não um início de sessão OAuth nem um servidor de autorização
A chave gerada pelo exemplo serve apenas para aprendizagem; não utilize este laboratório
para criar tokens destinados ao servidor protegido.
O [servidor MCP básico](../../basic/python/README.md) confia, em vez disso, num emissor
externo de JWKS e exige um token de acesso vinculado a um recurso.

Execute os [testes Python partilhados](../../../../tests/python/README.md) a partir da
raiz do repositório, para o laboratório e os casos reais de falha do verificador HTTP.
Este laboratório não implementa o início de sessão interativo nem o PKCE.

Referência: [utilização do PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Resolução de problemas

Se o Python não conseguir importar `jwt` ou `cryptography`, ative o ambiente virtual
e execute novamente `python -m pip install -r requirements.txt` a partir deste diretório.

## Verifique a sua compreensão

A assinatura de um JWT implementa o início de sessão OAuth? Não. A assinatura demonstra integridade;
o início de sessão e a autorização exigem mecanismos adicionais.

## Resumo

Uma assinatura JWT protege as claims contra modificações não detetadas; não
implementa o início de sessão.

## O que se segue

Continue com o [servidor MCP básico](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->