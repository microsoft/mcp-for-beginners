# I-secure ang isang advanced na MCP application

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ang mga halimbawa sa Python ng **3.13.17** at `mcp` **2.3.0**. Ang protektadong halimbawa sa Java
ay gumagamit ng Java **25.0.5.1+2**, Spring AI **2.1.0**, at MCP Java SDK **2.2.0**.
Tingnan ang [mga naka-pin na bersyon ng Python](../../../../05-AdvancedTopics/requirements.txt) at
[halimbawa ng OAuth](../mcp-oauth2-demo/README.md) para sa kumpletong setup.

**Yugto 5 · Mas mataas na antas · Tinatayang 60–120 minuto**, hindi kasama ang pagse-setup, mga download,
at paglalaan ng mga resource sa cloud. Kumpletuhin muna [Module 02 tungkol sa seguridad](../../02-Security/README.md),
[simpleng pagpapatotoo](../../03-GettingStarted/11-simple-auth/README.md),
at ang [OAuth](../mcp-oauth2-demo/README.md) at
[Entra ID](../mcp-security-entra/README.md) mga aralin sa Yugto 3.

Sinusuri ng desisyon sa awtorisasyon kung pinahihintulutan ang isang napatunayang tumatawag na magsagawa
ng isang operasyon. Itinatala ng pahintulot ang pahintulot ng isang tao; hindi nito pinapalitan
ang pagsusuri ng server sa awtorisasyon. Nagaganap ang pamemeke ng kahilingan sa panig ng server (SSRF) kapag
napapakuha ng isang umaatake sa server ng data mula sa isang hindi nilalayong destinasyon sa network.
Nililinlang ng pamemeke ng kahilingan sa pagitan ng mga site (CSRF) ang browser upang magpadala ng hindi gustong
kahilingan gamit ang mga kasalukuyang kredensyal ng user.
Ang kahilingang nangangailangan ng maraming round trip (MRTR) ay nagbibigay-daan sa server na humingi ng input bago muling subukan ng client
ang operasyon gamit ang isang tugon.

## Mga layunin sa pagkatuto

- Paghiwalayin ang authentication, authorization, pahintulot, at kaligtasan ng modelo.
- Ilapat ang kasalukuyang mga kinakailangan sa pagtuklas ng OAuth at mga token na nakatali sa resource.
- Pigilan ang pag-uugaling nalilito sa deputy, token passthrough, SSRF, at maling paggamit ng mga handle.
- Lagyan ng limitasyon ang pagpapatakbo ng tool at ituring na hindi pinagkakatiwalaang data ang mga nakuhang tagubilin.
- Magplano para sa pagsubaybay sa operasyon at mga kontrol sa supply chain nang hindi pinalalabis ang saklaw ng mga ito.

## Tukuyin ang mga hangganan ng tiwala

Naglalaman ang isang MCP host ng mga client component na nakikipag-ugnayan sa mga server. Maaaring
magmungkahi ng pagtawag sa tool, ngunit nananatiling responsable ang host at server sa mga patakaran.
Hindi katumbas ng awtorisasyon ang mga paglalarawan ng tool, prompt, at anotasyon ng output.
Patotohanan ang tumatawag, suriin ang mga pahintulot para sa operasyon, at tiyakin ang pagiging wasto ng mga
argumento nito, kunin ang kinakailangang pagsang-ayon, at saka lamang ito isagawa.

Para sa stdio, inilulunsad ng host ang isang lokal na proseso at nagbibigay ng mga kredensyal sa pamamagitan ng
kapaligiran nito o mekanismo ng mga lihim. Hindi ang mga daloy ng HTTP OAuth ang mekanismo ng pagpapatotoo para sa stdio.
Kailangan pa rin ng isang lokal na proseso ng paghihiwalay ng filesystem, pinakamababang pribilehiyo, at isang sinuring configuration ng paglulunsad.
.

## Checklist para sa awtorisasyon ng HTTP

Gamitin ang normatibong
[espesipikasyon ng awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
kasabay ng mga
[pinakamahuhusay na kasanayan sa seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Saklaw | Kinakailangang asal ng implementasyon |
| --- | --- |
| Pagtuklas ng resource | Metadata ng RFC 9728 at pampublikong 401 na hamon |
| Pagtuklas ng issuer | Beripikahin ang RFC 8414/Metadata ng issuer ng OpenID Connect |
| Daloy ng browser | PKCE S256, state, at eksaktong nakarehistrong redirect URI |
| Pag-target sa token | RFC 8707 `resource` para sa kanonikal na MCP resource |
| Tugon sa awtorisasyon | Itali sa inaasahang issuer; beripikahin kung mayroon `iss` |
| Ipinahayag na `iss` suporta | Tanggihan ang nawawalang `iss` kapag ipinahayag ang suporta |
| Pagpapatunay ng token | Lagda, issuer, audience, expiration, scope o role |
| Pag-iimbak ng kredensyal | Ihiwalay ang mga kredensyal ayon sa issuer ng authorization server |
| Pagpaparehistro ng client | CIMD o paunang pagpaparehistro; hindi na ginagamit ang DCR |

Gamitin ang authorization code flow na may PKCE S256 para sa mga interactive na client. Ipadala ang
RFC 8707 `resource` sa parehong mga kahilingan ng authorization at token. Itala ang
inaasahang issuer kasama ng transaksyon ng PKCE at ihambing ang anumang tugon na naroroon
`iss` sa pamamagitan ng eksaktong paghahambing ng string bago i-redeem ang code. Kung itinatakda ng metadata ang
`authorization_response_iss_parameter_supported: true`, tanggihan ang nawawalang
`iss` din. I-validate ang token at mga pahintulot na partikular sa operasyon sa bawat
kahilingan sa resource, hindi lamang sa panahon ng discovery.

Mas piliin ang Client ID Metadata Documents (CIMD) kung sinusuportahan, o
paunang pagpaparehistro. Huwag muling gamitin ang mga kredensyal ng client pagkatapos magpalit ang issuer.

Hindi ginagawang ligtas ng CIMD ang arbitraryong metadata ng HTTPS. Limitahan ang laki at tagal ng pagkuha,
suriin ang mga redirect, lutasin at muling suriin ang mga address ng destinasyon, at harangin ang
mga target na pribado, loopback, link-local, at cloud-metadata maliban kung hayagang
pinahintulutan ng hiwalay na patakaran para sa lokal na development. Ilapat ang parehong mga kontrol laban sa SSRF
sa metadata ng resource, metadata ng issuer, at mga pagkuha ng URL na pinasimulan ng tool.

Hindi kayang panatilihing sikreto ng mga public client ang isang client secret. Dapat protektahan ng mga confidential client ang
kanilang mga kredensyal, mas mainam sa pamamagitan ng managed identity o isang ligtas na imbakan ng mga kredensyal.
Huwag gamitin ang kakayahan ng isang modelo na ulitin ang isang lihim bilang paraan ng pagpapatotoo.

## Walang pagpapasa ng token

Dapat tanggihan ng MCP server ang mga token na hindi inilabas para sa sarili nitong resource audience.
Huwag tumanggap ng token na nakalaan para sa Microsoft Graph o Foundry at ipasa ito
nang hindi binabago. Kumuha ng hiwalay na downstream credential sa pamamagitan ng isang tahasang
pinahintulutang pagpapalitan, delegated flow, o workload identity. Ipatupad ang parehong
awtorisasyon para sa operasyon ng MCP at awtorisasyon ng downstream API.

Kapag kumikilos bilang OAuth proxy, kumuha ng **pahintulot para sa bawat client bago** simulan
ang upstream flow. Iugnay ang pahintulot sa user, client ID, scopes, at eksaktong
redirect URI. Hindi nagbibigay-awtorisasyon ang umiiral na consent cookie ng upstream provider sa
bagong rehistradong MCP client. Gumamit ng proteksyon laban sa CSRF, single-use na state, secure
na cookies, at mga kontrol laban sa pag-frame para sa pahintulot sa browser.

## Hindi nangangahulugan ang pagiging stateless na hindi nangangailangan ng pahintulot

Walang protocol session o initialization handshake sa kasalukuyang core.
Kasama sa bawat kahilingan ang bersyon at mga kakayahan sa `_meta`; gumagamit ang HTTP routing ng
`Mcp-Method` at `Mcp-Name` kung kinakailangan. Hindi pinagkakatiwalaang metadata ang mga field na ito,
hindi pagkakakilanlan. Huwag kailanman magbigay ng pahintulot batay sa pangalan ng client, isang connection ID, o isang naaalalang
session.

Ang [halimbawa ng konteksto](../../../../05-AdvancedTopics/samples/advanced_server.py) ay nagpapakita ng tahasang
mga handle na nilikha ng server na may pag-expire, pagbawi, at pagsusuri sa may-ari. Ang pagkakaugnay nito sa OS user
ay para lamang sa lokal na stdio. Dapat iugnay ng isang remote server ang mga handle sa
principal na na-validate at muling pahintulutan ang bawat paggamit batay sa isang shared store. Ang paghadlang sa paghula
lamang ay hindi nagbibigay ng awtorisasyon.

MRTR `requestState` ay kontrolado ng umaatake kapag ibinalik ng kliyente.
Protektahan ang estadong nakaaapekto sa lohika ng negosyo sa pamamagitan ng pagbubuklod sa integridad, principal, operasyon,
parameter, at oras ng pag-expire. Ipatupad sa server ang paggamit nang isang beses lamang para sa
mga pagkilos na minsanan. Huwag ituring ang pagkuha ng impormasyon sa form bilang kapalit ng
pagpapatotoo o pag-apruba sa isang side effect.

## Mga kontrol sa lokal na transportasyon

Ang [HTTP fixture server](../../../../05-AdvancedTopics/samples/http_server.py) ay nagbi-bind sa `127.0.0.1`
at nagbibigay-daan sa mga tahasang allowlist para sa Host at Origin. Naglalantad lamang ito ng mga operasyong aritmetika
at **hindi** isang secure na production endpoint. Mga pagsusuri sa Loopback at Origin
nagpapababa sa panganib ng DNS rebinding; hindi pinapalitan ng mga ito ang authentication.

Gamitin ang [OAuth greeting](../mcp-oauth2-demo/README.md) para sa protektadong lokal na
daloy na machine-to-machine. Sinusubok ng mga test nito ang aktuwal na pag-isyu ng token, maling
pagtanggi sa resource, mga pagsusuri sa issuer at audience, at mga tawag sa tool ng opisyal na SDK.
Hindi ito authorization server para sa production o implementasyon ng pag-sign in sa browser.

## Kaligtasan ng modelo at mga tool

Ituring ang mga snippet ng paghahanap, dokumento, output ng tool, at argumento ng ahente bilang
hindi pinagkakatiwalaang datos. Ihiwalay ang mga tagubilin, panatilihin ang pinagmulan, at magtakda ng listahan ng mga pinapayagang
tool at destinasyon, at humingi ng tahasang pag-apruba para sa mga sensitibong aksyon.
Limitahan ang laki ng input, laki ng output, concurrency, oras ng pagpapatupad, at gastos sa provider.
Gumamit ng proseso/container isolation para sa mga executable na workload; huwag maglantad ng isang
shell na walang limitasyon o tool na makakasulat sa file bilang halimbawa para sa mga baguhan.

Maaaring magdagdag ang Microsoft Prompt Shields at Azure AI Content Safety ng mga signal ng
pagtukoy; hindi sila garantiya laban sa prompt injection o kapalit ng hangganan ng awtorisasyon
. Suriin ang mga maling positibo, maling negatibo, pagkaantala ng serbisyo, at mga kinakailangan sa pagpapanatili ng data
bago i-enable ang mga ito. Walang aktibong integrasyon sa Content Safety ang
inaangkin dito.

## Pagsubaybay at kadena ng suplay

Isulat ang mga stdio log sa stderr at gamitin ang OpenTelemetry o ang inaprubahan mong telemetry
pipeline para sa mga deployment. I-redact ang mga token, mga API key sa query string, personal
na nilalaman, at mga raw na exception ng provider. Itala ang mga pangalan ng operasyon, mga ligtas na status
code, mga tagal, mga identifier ng ugnayan, at mga pagpapasya sa patakaran. Limitahan ang
access sa telemetry at sadyang magtakda ng panahon ng retention.

I-pin ang mga dependency, suriin ang mga upstream release, magsagawa ng katutubong pag-scan ng dependency,
at panatilihin ang mga nasubok na lockfile kapag ginagamit ang mga ito ng ecosystem. Hindi pinatutunayan ng isang pumapasang unit test
ang saklaw ng pag-scan ng dependency. Suriin ang mga naiulat na
natuklasang may kinalaman sa seguridad sa pamamagitan ng pribadong proseso ng seguridad ng repositoryo.

## Pagsasanay at ebidensiya

Mula sa `05-AdvancedTopics`, patakbuhin:

```powershell
python -m pytest tests -q
```

Siyasatin ang mga nakatuong pagsusuri para sa maling may-ari/mga nag-expire na handle, di-wastong Host at
Origin, mga error sa bersyon ng protocol, mga pagkabigo ng provider, at tahasang Foundry
pag-apruba. Patakbuhin ang hiwalay na mga pagsusuri sa Java sample mula sa direktoryo nito gaya ng nakadokumento.
Mga pagsusuri ito sa gawi, hindi penetration test o clearance sa seguridad.
Hindi sinusubok ng mga pagsusuring ito ang live na Entra, panlabas na OAuth, deployment sa Azure, o
mga tawag sa serbisyo ng seguridad; nangangailangan ang mga iyon ng naka-configure na mga resource at kredensyal.

## Suriin at balikan

Sapat ba ang OAuth token para sa ibang API upang ma-access ang MCP resource na ito? Hindi.
Tiyakin ang nilalayong tatanggap ng token at ang pahintulot para sa bawat operasyon.
Hindi patunay ng pagkakakilanlan ang metadata ng discovery at handle na ibinigay ng kliyente.

## Ano ang susunod

**Nakaraan:** [pag-scale](../mcp-scaling/README.md) ·
**Susunod:** [paghahanap sa web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->