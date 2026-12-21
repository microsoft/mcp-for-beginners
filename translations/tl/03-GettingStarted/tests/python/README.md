# Beripikahin ang mga sample ng Python sa Module 03

Tinatarget ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang CPython **3.13.17** at MCP Python SDK **2.3.0**.

## Mga matututuhan mo

Gamitin ang opsyonal na sangguniang ito para sa intermediate na antas kasabay ng
[Pagsubok at pag-debug](../../08-testing/README.md).
Bahagi ito ng tinatayang 45–90 minuto para sa araling iyon, hindi kasama ang pagse-set up.
Patatakbuhin mo ang mga pagsusuri sa sample ng Python at ihihiwalay ang totoong trapiko ng MCP sa
mga ginayang tugon ng provider.

## Mga kinakailangan

Kumpletuhin ang [unang server sa Python](../../01-first-server/solution/python/README.md)
at basahin ang [Module 02](../../../02-Security/README.md) bago ang mga halimbawa ng
awtorisasyon. Para sa pagbabalik-aral tungkol sa mga client, tool at transport, tingnan ang
[Mga pangunahing konsepto](../../../01-CoreConcepts/README.md). Magsimula sa ugat ng repository habang aktibo ang virtual environment ng aralin tungkol sa first-server. Patakbuhin ang
upang
`python --version` kumpirmahin ang interpreter.

## Paano gumagana ang mga pagsusuri

Ang isang *fixture* ay naghahanda ng pagsubok at naglilinis pagkatapos. Sinisimulan ng mga fixture na ito ang
mga server sa lokal na makina at gumagawa ng mga pansamantalang signing key. Ginagaya ang model
provider; totoo ang mga kahilingan sa mga MCP server. Hindi mo kailangan ng
cloud account o access token.

## Patakbuhin ang suite

### Hakbang 1: I-install ang mga package para sa pagsubok

Sa iyong aktibong environment, patakbuhin ang:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Hakbang 2: Patakbuhin ang dalawang set ng pagsubok

Ipasa ang parehong direktoryo sa pytest para masuri mo ang mga sample at ang calculator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Nagtatapos ang matagumpay na pagpapatakbo sa `passed` bilang ng pytest at walang pagkabigo. Kung
hindi ma-import ng pytest ang isang package, gamitin ang `python -m pip --version` upang suriin ang
environment bago ulitin ang hakbang 1. Kung bumagsak ang isang pagsubok, ulitin ang hakbang 2 gamit ang
`-x` upang huminto sa unang pagkabigo at makita ang pangalan nito.

## Saklaw ng bawat sample root

Kamag-anak sa `03-GettingStarted`. Para sa terminolohiya tungkol sa token,
(JWT at mga pampublikong key na ginagamit sa pag-verify nito), tingnan ang
[Simpleng awtentikasyon](../../11-simple-auth/README.md).
Ang MRTR ay nangangahulugang [kahilingan na may maraming round-trip][mrtr]: maaaring humingi ang
server sa client nito ng karagdagang input.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Sample root | Saklaw |
| --- | --- |
| `01-first-server/solution/python` | Pagtuklas, ang dalawang tool at isang template |
| `02-client/solution/python` | Sinimulan ang client sa labas ng sarili nitong direktoryo; opsyonal na paghahanap ng code sa pamamagitan ng stdio |
| `03-llm-client/solution/python` | Ibinabalik ang resulta ng tool sa isang ginayang model |
| `05-stdio-server/solution/python` | Apat na tool at mga di-wastong argumento |
| `06-http-streaming/solution/python` | Pag-usad, pagruruta at mga HTTP header |
| `10-advanced/code/python` | Mga depinisyon ng tool, validation at client |
| `11-simple-auth/code/basic/python` | Pag-verify ng token at `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Pagpirma ng token; walang MCP server |
| `11-simple-auth/solution/python` | Pag-verify ng token at `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer header, paglilista ng tool at metadata ng pag-apruba laban sa lokal na pamalit; walang Azure |
| `samples/python` | Mga tool ng calculator, paghahati sa sero at client |

May mga halimbawang gumagamit ng magkakaparehong helper: iisa ang
mga pagsusuri ng token sa dalawang sample ng awtentikasyon.
Patakbuhin ang parehong path sa hakbang 2 upang masubukan mo ang pinagsasaluhang code gayundin ang
calculator. Kino-compile rin ng suite ang mga Python snippet mula sa piling aralin
at pinapatakbo nito nang offline ang halimbawa ng pagsubok at ang Toolkit calculator.

## Mga pagsusuri sa protocol at seguridad

Tinatanong ng discovery ang server kung ano ang sinusuportahan nito. Itinatakda ng mga client ang `mode="2026-07-28"`,
at nagpapadala ng aktuwal na `server/discover` kasama ng
`client.session.send_discover("2026-07-28")`, nagva-validate ng `DiscoverResult`, at
ginagamit ito. Sa SDK na ito, `session.discover()` lang ang nagbabalik ng sintetikong
naka-cache na resulta na ini-install ng pinned mode. Hindi patunay ng modernong suporta ang awtomatikong fallback sa legacy at ang
sintetikong resulta.
Direkta ring sinusuri ng ibang pagsubok ang mga mensahe. Sinusuri ng mga ito ang uri ng resulta,
kung magagamit muli ang mga resulta, kung nananatili sa parehong pagkakasunod-sunod ang mga paulit-ulit na listahan ng tool, at kung
ibinabalik ang isang hindi sinusuportahang bersyon `-32022`.
Sinusubok ng mga ito ang mga tool, resource at template ng resource. Hindi nag-aalok ng mga prompt ang mga
server na ito.

Nangangailangan ang mga pagsusuri sa HTTP ng mga POST na may magkatugmang metadata ng bersyon,/pamamaraan/at pangalan, at walang
legacy initialization, mga header ng session o hiwalay na GET stream.
Inihihiwalay ng mga pagsusuri sa awtorisasyon ang nawawala o di-wastong mga kredensyal (401)
sa mga kredensyal na walang pahintulot para sa operasyon (403). Sinusuri rin ng mga ito ang
mga lagda, pag-expire, at issuer at nilalayong recipient ng token.
Gumagamit ang mga pagsusuri sa MRTR ng [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), isang server para sa
elicitation na para lamang sa pagsubok, sa halip na sa mga inalis na halimbawa ng Sampling. Sinusubok ng mga ito ang
totoong mga tawag sa stdio at HTTP, pag-apruba,/pagtanggi,/pagkansela, pakikialam, pag-expire,
pagbabago ng mga argumento, pagtanggi sa pagpapatuloy sa pagitan ng mga tool at tumatawag, at
magkaparehong replay. Ginagamit pa rin ng pagsusuri sa awtentikadong subject ang totoong JWT
verifier mula sa solusyon sa awtentikasyon.

## Mga limitasyon

Hindi sinusuri ng suite ang totoong model provider, pag-sign in o deployment.
Inilalagay ng test fixture sa memory ang mga talaan; mawawala ang data kapag nag-restart.
Hindi pinipigilan ng sealed state ang magkaparehong replay na lumikha ng panibagong
talaan. Kailangan ng mga pagbabago sa production ng matibay na idempotency na nakatali sa tumatawag at
awtorisasyon sa bawat operasyon. Hindi halimbawa ng deployment ang fixture.

Karagdagang babasahin: [opisyal na pagsubok ng SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
at [awtorisasyon](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Suriin ang iyong pagkaunawa

Kung pumasa ang isang pagsubok sa model-client, aling path ang sinuri nito? Maaaring humiling ng tool ang ginayang model
at matanggap ang resulta nito sa pamamagitan ng totoong MCP client at
server. Hindi nito sinubukan ang live na account mo sa provider.

## Buod at susunod na hakbang

Magagamit mo ang mga lokal na pagsusuri upang subukan ang mga tool, transport at awtorisasyon
nang hindi nagpapadala ng data sa provider. Bumalik sa
[Pagsubok at pag-debug](../../08-testing/README.md) upang magdisenyo ng sarili mong pagsusuri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->