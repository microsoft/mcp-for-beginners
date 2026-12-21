# Devolver conteúdo multimodal MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e `mcp` **2.3.0**, fixado em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, sem contar a configuração, as transferências,
e o aprovisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md),
e, em seguida, prepare o [ambiente de teste local](../README.md#run-and-validate).
O conteúdo multimodal combina formatos como texto, imagens e áudio.
Um tipo MIME identifica um formato de conteúdo, como `image/png`.
A falsificação de pedidos do lado do servidor (SSRF) faz com que um servidor aceda a um destino de rede não pretendido.
destino de rede.
A modulação por código de impulsos (PCM) representa o som como uma série de amostras digitais.

## Objetivos de aprendizagem

- Distinguir o transporte de imagem/e áudio da análise ou geração por modelos.
- Devolver vários blocos de conteúdo tipados a partir de uma única ferramenta.
- Preservar os tipos MIME e validar o tamanho e a proveniência das cargas úteis.
- Conceber uma alternativa textual acessível para conteúdos não textuais.

## Executar o exemplo

A `media_preview` ferramenta em [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
devolve um verdadeiro `CallToolResult` bloco de conteúdo MCP que contém texto, uma imagem PNG codificada em base64 e
um ficheiro WAV PCM curto. O SDK serializa `mimeType` e o campo
`resultType: "complete"` obrigatório.

O conteúdo multimédia é explicitamente **sintético**: uma imagem de um píxel e 0,1 segundos de
silêncio. Não pretende demonstrar compreensão de imagens, reconhecimento de voz ou geração em direto por um
fornecedor. O texto associado descreve exatamente o que foi devolvido.

A partir de `05-AdvancedTopics`, execute:

```powershell
python -m pytest tests\test_advanced.py -q
```

O cliente oficial do SDK chama a ferramenta; o teste descodifica a imagem devolvida
e o WAV, verifica a assinatura PNG e lê o número de fotogramas de áudio. Para explorar
o servidor de forma interativa, configure o seu anfitrião MCP para iniciar
`samples\advanced_server.py` com o mesmo ambiente Python.
Espere o resumo de êxito/falha do pytest; um teste aprovado confirma as
cargas úteis desta fixture, não que um modelo as compreenda. Se `mcp` não puder ser importado,
ative o ambiente configurado na [configuração do módulo](../README.md#run-and-validate).

## Limites entre análise e geração

Os blocos de conteúdo MCP transportam dados tipados. Um fornecedor tem ainda de realizar a análise de imagens,
a transcrição ou a síntese. Use uma implementação configurada que
suporte a modalidade e a API documentada correspondente. Não parta do princípio de que qualquer modelo de chat ou
Responses suporta geração de áudio ou de imagens.

A [lição sobre fornecedores diretos](../mcp-sampling/README.md) demonstra o isolamento de credenciais
e a injeção de fornecedores com uma ferramenta de geração de texto testada. Aplique
esses limites ao adicionar um fornecedor de multimédia: teste a estrutura exata do pedido,
a implementação do/modelo, a capacidade da implementação, a conversão da resposta e o tratamento de erros. O
exemplo local não testa a análise e geração de imagens ou áudio em direto; estas
requerem um fornecedor configurado.

## Segurança e usabilidade

Inclua os tipos MIME suportados numa lista de permissões e descodifique e/valide as cargas úteis antes do processamento.
Defina limites para o tamanho codificado, as dimensões descodificadas, a duração do áudio e os custos do fornecedor.
Não carregue caminhos arbitrários nem siga URLs de conteúdos multimédia fornecidas por modelos sem
autorização e controlos contra SSRF. Analise ou isole os descodificadores não fidedignos, conforme exigido
pela sua implementação.

Trate o texto incorporado e a fala transcrita como entradas não fidedignas. Podem conter
instruções, mas estas não se sobrepõem às políticas da aplicação.
Mantenha os conteúdos multimédia sensíveis fora dos registos e obtenha consentimento antes de os enviar para um fornecedor externo.
Devolva uma alternativa textual significativa e preserve a atribuição à fonte
e os carimbos temporais, quando aplicável.

## Exercício

Substitua a imagem sintética por um ficheiro de teste local incluído numa lista de permissões. Adicione um limite de tamanho
e testes para uma carga útil e um tipo MIME inválidos. Em seguida, conceba uma
ferramenta de transcrição ligada a um fornecedor, com requisitos explícitos de retenção de dados e aprovação;
não a classifique como verificada até testar a API em direto.

## Verificação e recapitulação

Receber um bloco de conteúdo PNG significa que um modelo interpretou a imagem? Não.
O MCP transporta o conteúdo tipado; um modelo ou fornecedor distinto realiza a
análise. A fixture contém um píxel sintético, silêncio e uma
alternativa textual que os descreve.

## O que se segue

**Anterior:** [integração](../mcp-integration/README.md) ·
**Seguinte:** [contexto explícito](../mcp-root-contexts/README.md).
Para rever a autorização, consulte novamente a [lição sobre OAuth da Etapa 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->