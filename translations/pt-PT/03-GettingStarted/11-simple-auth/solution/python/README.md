# Verificar tokens de acesso OAuth com âmbito restrito

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor MCP local que aceite tokens com âmbito de um emissor fidedigno.

## O que vai aprender

Verificar a assinatura e as declarações de um token e exigir um âmbito específico.

## Pré-requisitos

Utilize CPython **3.13.17**, **mcp==2.3.0**, e **PyJWT==2.15.1**.
Precisa de um emissor fidedigno que possa emitir um token de acesso para este recurso local.
Para a terminologia JWT, RS256 e JWKS, consulte o
[laboratório JWT](../../code/jwt-lab/python/README.md).

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

No macOS ou Linux, utilize `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. A etapa de cópia preserva um ficheiro existente
`.env` ficheiro.
Defina `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, e `MCP_RESOURCE` para o seu
servidor de autorização e ponto final local. O recurso tem de ser
`http://127.0.0.1:8000/mcp` para este comando de arranque.
Obtenha um token de acesso com esse recurso/audiência e o âmbito exatos
`Admin.Write`; defina `MCP_ACCESS_TOKEN`. O verificador exige `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, e uma cadeia de caracteres `scope` delimitada por espaços.
Mantenha a configuração do emissor coerente com o URL exato do emissor no token.
Utilize HTTPS para o emissor e o JWKS fora do desenvolvimento local.

```powershell
python server.py
```

Noutro terminal com o mesmo ambiente, execute `python client.py`.
O resultado contém a hora atual com um `+00:00` desvio UTC.
Nunca submeta `.env`. `util.py` verifica tokens; já não gera
tokens nem grava credenciais em `.env`.

## O que aprende e verifica

O servidor valida as assinaturas RS256 através do URL JWKS configurado,
emissor, audiência, expiração, declarações de identidade e correspondência exata do âmbito.
O SDK `AuthSettings(validate_token_resource=True)` adiciona a associação ao recurso.
O SDK fornece metadados de recursos protegidos RFC 9728 e desafios 401;
RFC 8707 associa os tokens emitidos a este recurso.
O servidor não reencaminha tokens de acesso para outro serviço.

A [etapa básica](../../code/basic/python/README.md) partilha este verificador, mas
exige `mcp:read`; esta etapa demonstra uma política de autorização diferente.
O [laboratório JWT](../../code/jwt-lab/python/README.md) explica assinaturas, não a
emissão OAuth. Nenhuma das etapas substitui um servidor de autorização real.

Execute os [testes Python partilhados](../../../tests/python/README.md) a partir da
raiz do repositório. Estes testam um listener HTTP real e um emissor JWKS apenas para testes,
cabeçalhos Bearer malformados, assinaturas inválidas, emissor/audiência/expiração
falhas, verificações de âmbito exato, metadados, carimbos temporais UTC e verificações de Host/e Origin.
Estes testes offline não comprovam a integração com um emissor externo nem o suporte para
início de sessão interativo/PKCE; estes requerem um servidor de autorização configurado à parte.

Padrão de origem: [autorização oficial do SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifique a sua compreensão

Este servidor emite tokens? Não. Valida tokens de acesso de um servidor de autorização
configurado.

## Resolução de problemas

Se o cliente não conseguir ligar-se, verifique se o servidor está a ser executado na porta 8000.
Para um erro 401 ou 403, confirme se o emissor, a audiência, a expiração e o
`Admin.Write` âmbito do token correspondem às definições. Não partilhe o token nem registos que o contenham
-o.

## Resumo

O servidor valida tokens fornecidos pelo emissor e impõe o âmbito obrigatório.

## O que se segue

Continue para [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->