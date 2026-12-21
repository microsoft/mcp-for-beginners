# Contexto explícito e identificadores opacos emitidos pelo servidor

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
O exemplo usa Python **3.13.17** e o `mcp` SDK oficial **2.3.0**.

**Etapa 5 · Avançado · Estimativa de 60 a 120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Conclua [o Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de testes local](../README.md#run-and-validate).
Um identificador opaco é usado para fazer referência a um estado mantido pelo servidor. OS significa
sistema operacional.

## Objetivos de aprendizagem

- Passar o contexto explicitamente por meio de argumentos de ferramentas e URIs de recursos.
- Distinguir a seleção de contexto da permissão para acessar dados.
- Criar, usar, expirar e revogar um identificador opaco de contexto.
- Projetar estado entre chamadas sem sessões de protocolo.

## Por que isso substitui Roots

Um aplicativo muitas vezes precisa que várias chamadas façam referência ao mesmo documento. Isso
não exige que um cliente anuncie raízes do sistema de arquivos nem que um servidor se lembre
de uma conexão inicializada. Escolha um dos três padrões atuais:

| Requisito | Padrão |
| --- | --- |
| Contexto pequeno | Passar o nome de um documento permitido como argumento |
| Conteúdo endereçável | Ler `lesson://documents/weather` |
| Estado entre chamadas | Passar um identificador opaco emitido pelo servidor como argumento |

Nem uma URI nem um identificador constituem uma decisão de autorização. Um caminho do sistema de arquivos
fornecido não concede permissão para ler esse caminho.

## Execute o exemplo

A partir de `05-AdvancedTopics`instale as dependências [fixadas](../../../../05-AdvancedTopics/requirements.txt)
em um ambiente virtual e, em seguida, execute:

```powershell
python samples\advanced_client.py
```

O [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) usa uma pequena lista de documentos públicos permitidos
em vez de aceitar caminhos arbitrários do sistema de arquivos. O
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) abre `weather`, passa o identificador retornado
para `read_context`e o fecha em um `finally` bloco. Ele usa
`Client(..., mode="2026-07-28")`; não há handshake de inicialização.

O `ContextStore` associa cada identificador ao principal do sistema operacional local e o expira
após 60 segundos, além de verificar novamente a lista de documentos permitidos a cada leitura. A revogação
remove o identificador. Identificadores desconhecidos, expirados, de outro proprietário ou revogados geram
o mesmo erro, para que os chamadores não consigam distinguir o identificador de outro usuário.

Este é um exemplo de contexto **que usa apenas stdio**. A associação ao usuário do sistema operacional é apropriada
para um subprocesso iniciado localmente, não para um servidor HTTP remoto compartilhado. Uma versão implantada
deve obter o principal do middleware de autenticação validado,
não de um argumento de ferramenta, dos metadados do cliente ou de um cabeçalho de solicitação arbitrário.
Armazene os identificadores em um backend compartilhado autorizado se várias réplicas precisarem deles.
Mantenha a expiração e as verificações de autorização por operação, mesmo quando o identificador for
criptograficamente imprevisível.

## Comprove que o identificador do chamador A é negado ao chamador B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` em
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) executa dois
clientes no mesmo processo contra um `ContextStore`compartilhado, com os principais `alice` e `bob`,
e negocia `2026-07-28`. Alice abre um contexto e recebe um identificador. Bob
reutiliza exatamente esse identificador e recebe o mesmo `Context unavailable` erro que
um identificador forjado, portanto o erro não revela que o identificador existe. A chamada de Bob para
`close_context` também falha, e Alice ainda consegue ler depois. Remova a
`entry.principal != principal` verificação em `ContextStore.read` e este teste
falha. Um identificador dá nome a um estado; nunca autoriza o chamador.

## MRTR não é uma sessão

Quando uma ferramenta precisa de mais informações não sensíveis, retorne um `InputRequiredResult`
e deixe o cliente repetir a operação original com `inputResponses`.
A [lição sobre o protocolo](../mcp-protocol-features/README.md) pratica esse fluxo.
Se você usar `requestState`, associe o estado protegido contra adulteração ao principal,
à operação, aos parâmetros e a uma expiração curta; imponha o uso único no servidor quando
a operação exigir isso. Este exemplo não precisa de `requestState` porque sua
escolha de público afeta apenas um resumo somente para leitura.

## Exercício

Execute os testes de contexto e, em seguida, adicione um terceiro documento à lista de documentos permitidos do servidor.
Verifique se um nome desconhecido, uma string de traversal, um proprietário incorreto, um identificador expirado
e um identificador fechado falham. Explique onde a autenticação forneceria a identidade em
uma implantação remota.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Histórico: como Roots funcionava antes

> [!NOTE]
> Antes do `2026-07-28`, um servidor podia enviar uma solicitação `roots/list` não solicitada
> para descobrir quais diretórios o cliente expunha. Roots está obsoleto na
> `2026-07-28` e passa a estar sujeito à remoção a partir de 2027-07-28; essa
> data não é uma promessa de remoção. Um servidor que ainda precise de Roots por
> compatibilidade solicita essas informações dentro de um resultado `input_required` MRTR, não como uma solicitação
> iniciada pelo servidor. Roots nunca foi uma barreira de controle de acesso: o
> cliente não a impõe, então o servidor ainda precisa autorizar cada caminho.
> Em vez disso, ensine o uso de argumentos explícitos, URIs de recursos e identificadores emitidos pelo servidor,
> como esta lição faz.

## Verificação e revisão

A posse de um identificador prova que o chamador pode ler um documento? Não. O
servidor precisa verificar o chamador e a expiração a cada leitura. Este exemplo local associa
os identificadores ao usuário do sistema operacional; um serviço compartilhado precisa de um principal autenticado
e de armazenamento compartilhado apropriado.

## Referências

- [Recursos obsoletos e substituições](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Ciclo de vida sem estado](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Solicitações com várias interações](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## O que vem a seguir

**Anterior:** [conteúdo multimodal](../mcp-multi-modality/README.md) ·
**Próximo:** [roteamento](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->