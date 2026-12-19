# Contexto explícito e identificadores opacos emitidos pelo servidor

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
O exemplo usa Python **3.13.17** e o oficial `mcp` SDK **2.3.0**.

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, sem contar a configuração, as transferências,
e o aprovisionamento na cloud. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de testes local](../README.md#run-and-validate).
Um identificador opaco é um identificador usado para referenciar estado armazenado no servidor. SO significa
sistema operativo.

## Objetivos de aprendizagem

- Passe o contexto explicitamente através de argumentos de ferramentas e URIs de recursos.
- Distinga a seleção do contexto da permissão para aceder aos dados.
- Crie, utilize, expire e revogue um identificador opaco de contexto.
- Conceba estado entre chamadas sem sessões de protocolo.

## Porque substitui Roots

Uma aplicação precisa frequentemente de fazer várias chamadas que se refiram ao mesmo documento. Isso
não exige que um cliente anuncie raízes do sistema de ficheiros, nem que um servidor se lembre
de uma ligação inicializada. Escolha um dos três padrões atuais:

| Requisito | Padrão |
| --- | --- |
| Contexto pequeno | Passe o nome de um documento permitido como argumento |
| Conteúdo endereçável | Ler `lesson://documents/weather` |
| Estado entre chamadas | Passe um identificador opaco emitido pelo servidor como argumento |

Nem um URI nem um identificador constituem uma decisão de autorização. Um caminho do sistema de ficheiros fornecido
não concede permissão para ler esse caminho.

## Executar o exemplo

A partir de `05-AdvancedTopics`, instale os [requisitos fixados](../../../../05-AdvancedTopics/requirements.txt)
num ambiente virtual e, em seguida, execute:

```powershell
python samples\advanced_client.py
```

O [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) utiliza uma pequena lista de documentos públicos permitidos
em vez de aceitar caminhos arbitrários do sistema de ficheiros. O
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) abre `weather`, passa o identificador devolvido
ao `read_context`e fecha-o num bloco `finally` . Utiliza
`Client(..., mode="2026-07-28")`; não existe handshake de inicialização.

O `ContextStore` associa cada identificador ao principal do SO local, faz com que expire
após 60 segundos e volta a verificar a lista de documentos permitidos em cada leitura. A revogação
remove o identificador. Identificadores desconhecidos, expirados, pertencentes a outro utilizador e revogados geram
o mesmo erro, para que os chamadores não consigam distinguir o identificador de outro utilizador.

Este é um **exemplo de contexto apenas com stdio**. . A associação ao utilizador do SO é adequada
a um subprocesso iniciado localmente, não a um servidor HTTP remoto partilhado. Uma versão implementada
deve obter o principal a partir de middleware de autenticação validado,
não de um argumento de ferramenta, metadados do cliente ou cabeçalho de pedido arbitrário.
Armazene os identificadores num backend partilhado autorizado se várias réplicas precisarem deles.
Mantenha a expiração e as verificações de autorização por operação, mesmo quando o identificador é
criptograficamente imprevisível.

## Prove que o identificador do chamador A é recusado ao chamador B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` em
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) executa dois
clientes no mesmo processo contra um único servidor partilhado `ContextStore`, com principais `alice` e `bob`,
e negoceia `2026-07-28`Alice abre um contexto e obtém um identificador. Bob
reproduz exatamente esse identificador e recebe o mesmo `Context unavailable` erro que
um identificador falsificado, pelo que o erro não revela que o identificador existe. O
`close_context` também falha, e Alice continua a conseguir ler depois. Remova a verificação
`entry.principal != principal` em `ContextStore.read` e este teste
falha. Um identificador identifica estado; nunca autoriza o chamador.

## MRTR não é uma sessão

Quando uma ferramenta precisa de mais dados não sensíveis, devolva um `InputRequiredResult`
e permita que o cliente repita a operação original com `inputResponses`.
O [exercício da lição de protocolo](../mcp-protocol-features/README.md) demonstra esse fluxo.
Se utilizar `requestState`, associe o estado com integridade protegida ao principal,
à operação, aos parâmetros e a uma expiração curta; imponha a utilização única no servidor quando
a operação o exigir. Este exemplo não precisa de `requestState` porque a
escolha do público-alvo apenas afeta um resumo só de leitura.

## Exercício

Execute os testes de contexto e, em seguida, adicione um terceiro documento à lista de documentos permitidos do servidor.
Verifique se um nome desconhecido, uma cadeia de traversal, um proprietário incorreto, um identificador expirado,
e um identificador fechado falham. Explique onde a autenticação forneceria a identidade numa
implementação remota.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Histórico: como funcionavam as Roots

> [!NOTE]
> Antes de `2026-07-28`, um servidor podia enviar um `roots/list` pedido
> não solicitado para saber que diretórios o cliente expunha. Roots está obsoleto em
> `2026-07-28` e torna-se elegível para remoção em ou após 2027-07-28; essa
> data não constitui uma promessa de remoção. Um servidor que ainda precise de Roots para
> compatibilidade pede-as dentro de um resultado MRTR, `input_required` e não como um pedido iniciado pelo
> servidor. Roots nunca foram um limite de controlo de acesso: o
> cliente não as impõe, pelo que o servidor continua a autorizar cada caminho.
> Ensine antes argumentos explícitos, URIs de recursos e identificadores emitidos pelo servidor,
> como faz esta lição.

## Verificação e recapitulação

A posse de um identificador prova que o chamador pode ler um documento? Não. O
servidor tem de verificar o chamador e a expiração em cada leitura. Este exemplo local associa
os identificadores ao utilizador do sistema operativo; um serviço partilhado precisa de um principal autenticado
e de armazenamento partilhado adequado.

## Referências

- [Funcionalidades preteridas e substituições](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Ciclo de vida sem estado](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Pedidos com várias rondas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## O que se segue

**Anterior:** [conteúdo multimodal](../mcp-multi-modality/README.md) ·
**Seguinte:** [encaminhamento](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->