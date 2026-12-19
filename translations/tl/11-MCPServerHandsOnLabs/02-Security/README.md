# Seguridad at multi-tenancy

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Basahin ang kasalukuyang [mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at [mga pinakamahuhusay na kasanayan sa seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
kasabay ng [aplikasyong maaaring patakbuhin](../solution/README.md).
Maglaan ng 45–90 minuto, hindi kasama ang pagse-set up at pag-download. Basahin muna ang
[laboratoryo sa arkitektura](../01-Architecture/README.md) ; kailangan din sa pagsusuri ng live isolation ang nakalaang database mula sa
laboratoryo 04 [kailangan din ang](../04-Database/README.md).

## Mga layunin sa pagkatuto

- Ipatupad at beripikahin ang RLS para sa paghihiwalay ng data ng bawat tenant.
- Magdisenyo ng authentication at authorization gamit ang Microsoft Entra ID.
- I-configure ang audit logging na may angkop na proteksyon ng data.
- Ilapat ang defense in depth sa buong application at database.
- Patunayan ang mga kontrol sa pamamagitan ng sistematikong pagsusuri.
- Subaybayan ang mga pangyayaring may kinalaman sa seguridad at magtakda ng pamamaraan sa pagtugon.

## Itakda ang hangganan ng tiwala

Ang inilabas na app ay **stdio-only**. Ibinibigay ng pinagkakatiwalaang lokal na operator nito ang
`DATABASE_URL` at `ALLOWED_STORES`. Hindi pinagkakatiwalaan ang mga argumento ng tool, tugon sa elicitation,
metadata ng client, at nakuhang teksto ng produkto. Wala sa mga ito ang maaaring magdagdag ng store
sa allowlist ng principal. Gumamit ng hiwalay na proseso at pinaghihigpitang kredensyal ng database
para sa bawat lokal na hangganan ng seguridad.

`Principal.authorize` tumatakbo sa bawat operasyon ng tool bago ang pag-access sa/provider
. Kumukuha lamang ang MRTR ng nawawalang pagpili ng store; hindi ito nagbibigay ng access.
Maaaring magpadala ang tumatawag ng anumang tugon sa elicitation, kaya muling
tumatakbo ang awtorisasyon pagkatapos ng pagpili. Hindi patunay ng pagkakakilanlan ang anumang naunang tawag sa tool, tugon sa discovery, koneksiyon,
o opaque na continuation state.

## Ipatupad ang mga kontrol sa database sa magkakapatong na layer

Suriin ang [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) at
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Gumamit ng runtime login na hindi may-ari o superuser, at nagmamana ng `mcp_reader`,
   walang `BYPASSRLS`, at walang pribilehiyo sa pagsusulat o paggawa ng schema.
1. Paganahin at ipilit ang RLS sa bawat talahanayang pag-aari ng tenant, kabilang ang mga embedding
   at line item. Isinasama ng mga composite foreign key ang susi ng tenant.
1. Gumamit ng mga SELECT policy na isinasara bilang default kapag nawawala ang/setting ng store.
1. Magbukas ng read-only na transaksiyon bago itakda ang konteksto gamit ang
   `set_config('app.store_id', $1, true)`.
1. Itali ang bawat halaga ng query. Maglantad ng mga pinangalanang operasyon, hindi ng SQL ng tumatawag o arbitraryong
   mga talahanayan/identifier ng column.
1. Limitahan ang saklaw ng petsa, bilang ng resulta, laki ng pool, at oras ng pagpapatakbo.

Ang custom na setting ng PostgreSQL ay **hindi mekanismo ng authentication**. Sinumang may hawak
ng login sa database ay maaaring makapagtakda nito. Dapat panatilihing pribado ng application ang
kredensyal nito sa database, tanggihan ang mga hindi awtorisadong store, at huwag maglantad ng arbitraryong
ruta ng SQL. Para sa mas matibay na proteksiyon laban sa nakompromisong application, gumamit ng
magkakahiwalay na kredensyal ng tenant,/database, o mapping ng pagkakakilanlan na ipinapatupad ng database.

`FORCE ROW LEVEL SECURITY` ay hindi naghihigpit sa mga superuser o `BYPASSRLS` role.
Gumagamit ang provisioning at ingestion ng hiwalay na awtoridad ng operator. Huwag kailanman ilagay ang mga
kredensyal na iyon sa configuration ng MCP host. Mga sintetikong pangalan lamang ng customer ang binabasa ng sample; kung magdaragdag ng PII, kailangan ng pagsusuri sa klasipikasyon at pagpapanatili ng data.
at pagsusuri sa pagpapanatili.

## Magdisenyo ng hangganan ng awtorisasyon para sa remote HTTP

Hindi sapat ang lokal na principal para sa Azure Container Apps o isang HTTP server na pinagsasaluhan.
Ipinagkakaloob ng OAuth ang access gamit ang mga token; isang **issuer** ang lumilikha ng token at
ang **audience** ang tumutukoy sa nilalayong tatanggap. Ikinakabit ng Proof Key for Code
Exchange (PKCE) ang authorization code sa client na humiling nito.
Pamemeke ng kahilingan sa iba't ibang site (CSRF) ang nanlilinlang sa browser upang gumawa ito ng hindi gustong kahilingan;
pamemeke ng kahilingan sa panig ng server (SSRF) ang nanlilinlang sa server upang kumuha ito ng hindi gustong
destinasyon. Binabago ng DNS rebinding ang mga resulta ng name resolution upang i-redirect ang
kahilingan sa hindi nilalayong address. Pinoprotektahan ng Transport Layer Security (TLS) ang
trapiko sa network. Kumpletuhin ang mga kontrol na ito bago maglantad ng endpoint:

| Bahagi | Kinakailangang disenyo |
| --- | --- |
| Discovery ng protected resource | I-publish ang metadata ng RFC 9728 at isang kapaki-pakinabang na `WWW-Authenticate` challenge; natutuklasan ng mga client ang metadata ng pinagkakatiwalaang authorization server sa pamamagitan ng RFC 8414 o OpenID Connect discovery. |
| Daloy ng authorization code | Gumamit ng OAuth 2.1, PKCE na may S256, eksaktong pagtutugma ng redirect URI, proteksiyon laban sa CSRF, at state na minsanang gamitin at panandalian lamang. |
| Mga resource indicator | Isama ang RFC 8707 `resource` sa mga kahilingan para sa authorization at token, na tumutukoy sa canonical na URI ng MCP server. |
| Pagberipika ng token | Sa bawat kahilingan, beripikahin ang signature/algorithm, pinagkakatiwalaang issuer, audience ng MCP server, pag-expire/not-before, at mga scope na partikular sa operasyon; imapa sa mga store ang beripikadong pagkakakilanlan sa panig ng server. |
| Pagberipika ng tugon ng issuer | Itala ang inaasahang issuer na napatunayan kasama ng kahilingan ng PKCE. Ihambing nang `iss` eksakto ang anumang ibinigay na `iss` kahit sa mga tugon ng error, bago ipadala ang code sa token endpoint. Tanggihan ang nawawalang `authorization_response_iss_parameter_supported=true`kung inanunsiyo ito ng metadata |
| ; kung hindi ito inanunsiyo at wala rin ito, pinahihintulutan ng specification na magpatuloy. Huwag i-normalize ang string ng issuer. | Pagpaparehistro ng client (Mas piliin ang Client ID Metadata Documents) CIMD |
| o paunang pagpaparehistro, ayon sa suportadong paraan. Hindi na ginagamit ang Dynamic Client Registration at hindi ito ang default ng bagong sample. Ituring na hindi pinagkakatiwalaan ang kinuhang metadata at magdepensa laban sa SSRF at DNS rebinding. | Mga kredensyal para sa downstream/Kredensyal. |
| Hangganan ng network | Gumamit ng TLS, beripikahin ang Host at Origin laban sa tahasang mga allowlist, tanggihan ang mga hindi wastong origin, protektahan ang DNS resolution, at panatilihin sa loopback ang mga lokal na listener. Hindi katumbas ng authentication ang kawalan ng Origin. |
| Pahintulot at saklaw | Humiling ng pinakamababang pribilehiyo at magdagdag lamang ng pahintulot para sa kasalukuyang operasyon. Kailangan ng proxy ang pahintulot ng user para sa bawat client bago ang awtorisasyon ng third party. |

Gamitin ang kasalukuyang stateless na suporta ng SDK para sa Streamable HTTP at mga
client na gumagamit ng kasalukuyang protocol. Kailangang tumugma ang mga raw na kahilingan sa HTTP sa mga header ng routing (`Mcp-Method`,
at `Mcp-Name` para sa mga pinangalanang operasyon), metadata ng bersiyon, at Authorization sa
bawat kahilingan. Huwag muling magpasok ng handshake, session ID, legacy na SSE endpoint,
o persistent na `logging/setLevel` setting.

Inilalarawan ng araling ito ang remote na hangganan; walang kasamang token
verifier o cloud endpoint ang app. Subukan ang interoperability ng authorization server, gateway, at Entra
sa aktuwal na deployment, kabilang ang mga negatibong pagsubok.

## Mag-audit at magpatunay

Panatilihin ang mga audit event ng operator para sa mga pagtanggi sa awtorisasyon, resulta ng tool, tagal,
at hindi sensitibong correlation identifier. Limitahan ang pag-access at panahon ng pagpapanatili.
Huwag mag-log ng mga bearer token, connection string, kumpletong argumento, embedding ng produkto,
o data ng customer. Katibayan para sa imbestigasyon ang mensahe ng log,
hindi patunay na tinanggihan ng PostgreSQL ang access.

Patakbuhin ang [mga offline na pagsubok](../solution/README.md#run-without-external-services)
para sa mga store na tinanggihan at pagkansela ng MRTR. Patakbuhin ang
[live na pagsubok sa database](../solution/README.md#verify-real-postgresql-isolation)
para sa aktuwal na RLS, muling paggamit ng pool, rollback, at mga pribilehiyong read-only. Sinusubok ng mga mock ang
kontrata ng application lamang; syntax lamang ang sinusubok ng mga SQL parsing test.

## Gawain

Gumawa ng talahanayan ng mga banta na may hindi pinagkakatiwalaang tumatawag ng tool, nakompromisong host, mapanlinlang na
paglalarawan ng produkto, na-leak na kredensyal ng database, at maling papel ng operator.
Para sa bawat isa, tukuyin ang pag-iwas, pagtuklas, natitirang panganib, at may pananagutan.

Para sa remote na awtorisasyon, magdagdag ng mga planong negatibong pagsubok para sa maling audience, nag-expire na
token, maling issuer, naroroon ngunit hindi tugma `iss`, nawawalang ipinahayag na `iss`,
hindi pinagkakatiwalaang Origin, binawi na access sa store, at muling paggamit ng handle sa iba't ibang tenant. Itala ang
inaasahang HTTP/pagkabigo ng protocol at kumpirmahing walang downstream na tawag na naganap.

Suriin ang talahanayan ng mga banta: ang na-leak na kredensyal ng runtime database ay isang natitirang
panganib dahil hindi sapat ang setting ng database lamang upang patotohanan ang isang store. Ang tinanggihang
tawag sa tool ay hindi dapat makarating sa repository o provider.

Para sa isang insidente, paghigpitan ang access, panatilihin ang na-sanitize na ebidensiya, bawiin ang mga apektadong
kredensyal/handle sa pamamagitan ng inaprubahang proseso, tiyakin ang mga hangganan ng tenant,
at sundin ang [patakaran sa seguridad](../../SECURITY.md). Huwag ilathala ang
mga detalye ng kahinaang hindi pa isiniwalat sa publiko.

## Mga natutuhan mo

Itinatakda ng authentication kung sino ang tumatawag; nililimitahan ng authorization ang mga operasyon;
nagbibigay ang RLS ng karagdagang kontrol sa database.
[Nakaraan: arkitektura](../01-Architecture/README.md) |
[Susunod: pag-setup ng kapaligiran](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->