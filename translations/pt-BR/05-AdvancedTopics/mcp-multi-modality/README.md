# Retornar conteúdo multimodal do MCP

Esta lição tem como alvo a especificação [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e `mcp` **2.3.0**, fixado em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Tempo estimado: 60–120 minutos**, sem contar configuração, downloads,
e provisionamento na nuvem. Conclua [o Módulo 09](../../09-CaseStudy/README.md),
e depois prepare o [ambiente de teste local](../README.md#run-and-validate).
O conteúdo multimodal combina formatos como texto, imagens e áudio.
Um tipo MIME identifica um formato de conteúdo, como `image/png`.
A falsificação de solicitação do lado do servidor (SSRF) faz com que um servidor busque um destino de rede
não pretendido.
A modulação por código de pulsos (PCM) representa o som como uma série de amostras digitais.

## Objetivos de aprendizagem

- Diferenciar o transporte de imagens/e de áudio da análise ou geração por um modelo.
- Retornar vários blocos de conteúdo tipado de uma única ferramenta.
- Preservar tipos MIME e validar o tamanho e a procedência dos payloads.
- Criar uma alternativa textual acessível para conteúdo não textual.

## Execute o exemplo

A `media_preview` ferramenta em [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
retorna um objeto `CallToolResult` que contém texto, um PNG codificado em base64 e
um arquivo WAV PCM curto. O SDK serializa `mimeType` e o campo obrigatório
`resultType: "complete"` .

A mídia é explicitamente **sintética**: uma imagem de um pixel e 0,1 segundo de
silêncio. Isso não é uma alegação de compreensão de imagens, reconhecimento de fala ou geração por um provedor
ao vivo. O texto que acompanha descreve exatamente o que foi retornado.

Em `05-AdvancedTopics`, execute:

```powershell
python -m pytest tests\test_advanced.py -q
```

O cliente do SDK oficial chama a ferramenta; o teste decodifica a imagem
e o WAV retornados, verifica a assinatura PNG e lê a contagem de quadros de áudio. Para explorar
o servidor interativamente, configure seu host MCP para iniciar
`samples\advanced_server.py` usando o mesmo ambiente Python.
Espere o resumo de aprovações/e falhas do pytest; um teste aprovado confirma os
payloads desta fixture, não que um modelo os entenda. Se `mcp` não puder ser importado,
ative o ambiente na [configuração do módulo](../README.md#run-and-validate).

## Limites entre análise e geração

Os blocos de conteúdo do MCP transportam dados tipados. Um provedor ainda precisa realizar a análise
de imagens, a transcrição ou a síntese. Use uma implantação configurada que
ofereça suporte à modalidade e à API documentada. Não presuma que qualquer modelo de chat ou
Responses ofereça suporte a áudio ou geração de imagens.

A [lição sobre provedores diretos](../mcp-sampling/README.md) demonstra o isolamento de credenciais
e a injeção de provedores com uma ferramenta de geração de texto testada. Aplique
esses limites ao adicionar um provedor de mídia: teste exatamente o formato da solicitação,
a capacidade da implantação do/modelo, a conversão da resposta e o caminho de erro. O
exemplo local não exercita análise e geração de imagens ou áudio ao vivo; essas operações
exigem um provedor configurado.

## Segurança e usabilidade

Permita apenas tipos MIME compatíveis e decodifique e/valide os payloads antes do processamento.
Defina limites para o tamanho codificado, as dimensões decodificadas, a duração do áudio e o custo do provedor.
Não carregue caminhos arbitrários nem siga URLs de mídia fornecidas pelo modelo sem
autorização e controles contra SSRF. Examine ou isole codecs não confiáveis conforme exigido
pela sua implantação.

Trate textos incorporados e falas transcritas como entradas não confiáveis. Eles podem conter
instruções, mas essas instruções não substituem as políticas do aplicativo.
Mantenha mídias confidenciais fora dos logs e obtenha consentimento antes de enviá-las a um
provedor externo. Retorne uma alternativa textual significativa e preserve a atribuição da fonte
e os registros de data e hora, quando aplicável.

## Exercício

Substitua a imagem sintética por um arquivo de teste local permitido. Adicione um limite de tamanho
e testes para um payload e um tipo MIME inválidos. Em seguida, projete uma ferramenta de transcrição
com provedor, requisitos explícitos de retenção de dados e aprovação;
não a rotule como verificada até testar a API ao vivo.

## Verificação e revisão

Receber um bloco de conteúdo PNG significa que um modelo interpretou a imagem? Não.
O MCP transporta o conteúdo tipado; um modelo ou provedor separado realiza a
análise. A fixture contém um pixel sintético, silêncio e uma alternativa textual
que os descreve.

## O que vem a seguir

**Anterior:** [integração](../mcp-integration/README.md) ·
**Próxima:** [contexto explícito](../mcp-root-contexts/README.md).
Para relembrar a autorização, reveja a lição de [OAuth da Etapa 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->