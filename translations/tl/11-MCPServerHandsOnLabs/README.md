# Mga lab sa database at retrieval ng MCP

Nilalayon ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sinusundan ng opsyonal at abanteng landas na ito ang module 10 at inilalapat ang mga naunang konsepto ng MCP
sa isang sitwasyon sa retail. Bumuo ng read-only na server para sa analytics ng retail gamit ang PostgreSQL,
seguridad sa antas ng row (RLS), at retrieval ng produkto gamit ang Azure OpenAI sa Microsoft
Foundry. Gamitin ang **CPython 3.13.17**, **mcp 2.3.0**, at, opsyonal, ang
**MCP Inspector 2.18.0**.
Ang [mga naka-pin na dependency](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) at ang
[solusyong maaaring patakbuhin](./solution/README.md) ay bahagi ng kurikulum na ito.
Ang generation na dinaragdagan ng retrieval (RAG) ay gumagamit ng nakuhang data upang maging batayan ng modelo sa
Ang isang kahilingang may maraming round trip (MRTR) ay nagbibigay-daan sa server na humingi sa client ng
nawawalang input bago tapusin ang isang operasyon.

## Piliin ang susunod mong lab

Gumagamit ang 13 lab na ito ng iisang nakabahaging application; hindi magkakahiwalay na server ang mga ito. Maglaan ng
45–90 minuto para sa bawat lab, hindi kasama ang setup, mga download, at provisioning sa cloud.
Ipinapaliwanag ng mga unang lab ang disenyo; nakabatay ang mga susunod na lab sa setup at gawaing
may kinalaman sa database. Opsyonal ang mga pagsasanay sa cloud at host at nangangailangan ang mga ito ng mga karagdagang serbisyo.
Hindi sertipikasyon para sa produksyon ang halimbawang panturo na ito.

| Aralin | Pokus | Pinagmulan o pagsasanay |
| --- | --- | --- |
| [00 Panimula](./00-Introduction/README.md) | Mga benepisyo ng MCP, mga kinakailangan sa retail, arkitektura, mga pattern para sa enterprise, mga teknolohiya | Kaso sa negosyo at mga hangganan ng tiwala |
| [01 Arkitektura](./01-Architecture/README.md) | Mga layer, multi-tenancy, pooling, lifecycle ng resource, mga error at kompromiso | `server.py`, `retail.py`, `schema.sql` |
| [02 Seguridad](./02-Security/README.md) | RLS, pagkakakilanlan sa Azure, awtorisasyon, audit, pagsubok at pagtugon sa mga banta | Mga pagsusuri sa principal, kontekstong lokal sa transaksyon, kasalukuyang disenyo ng awtorisasyon sa HTTP |
| [03 Setup](./03-Setup/README.md) | Mga tool, provisioning sa Azure, mga container, konektibidad, pag-troubleshoot, daloy ng trabaho | Unahin ang offline na setup; opsyonal ang mga serbisyong kontrolado ng operator |
| [04 Database](./04-Database/README.md) | Schema ng retail, pgvector, RLS, sintetikong data, performance, backup at recovery | `schema.sql`, `seed.sql`, beripikasyon ng totoong database |
| [05 Server](./05-MCP-Server/README.md) | SDK server, pooling, introspection, pagpapatakbo ng query, konteksto, kalusugan, lokal na pagsubok | Opisyal na `MCPServer`, pagtuklas, komposisyon ng stdio |
| [06 Mga Tool](./06-Tools/README.md) | Pagpapatunay, mga ligtas na query, introspection, analytics, mga error, pag-optimize | Limang naka-route na tool at pagpili ng store gamit ang MRTR |
| [07 Paghahanap](./07-Semantic-Search/README.md) | Mga embedding, pgvector, semantiko/hybrid na paghahanap, pag-optimize, mga rekomendasyon | Adapter ng provider, ingestion, pagraranggo at mga tool sa rekomendasyon |
| [08 Pagsubok](./08-Testing/README.md) | Mga unit/pagsubok ng integrasyon, pag-debug, makatotohanang load, pagsubaybay, CI | Mga offline na SDK/pagsubok sa wire at opsyonal na live na pagsubok sa RLS |
| [09 VS Code](./09-VS-Code/README.md) | Mga setting ng host, chat, pag-debug, mga prompt, workspace at maraming server | Kasalukuyang konfigurasyon ng stdio at tahasang mga argumento ng kahilingan |
| [10 Deployment](./10-Deployment/README.md) | Multi-stage na container, Container Apps, networking, PostgreSQL HA, CI/CD, pag-scale, pagsubaybay | Container ng stdio at pagsasanay sa remote deployment na may gate; elektibo [lab na may dalawang replica](./10-Deployment/two-replicas/README.md) |
| [11 Pagsubaybay](./11-Monitoring/README.md) | Application Insights, mga log, sukatan, alerto, dashboard, mga runbook | Lokal na telemetry at opsyonal na mga pagsasanay sa pagmamasid sa cloud |
| [12 Mga pinakamahusay na kasanayan](./12-Best-Practices/README.md) | Performance, pagpapatibay ng seguridad, pag-scale, pagpapatakbo, gastos, komunidad | Nasusukat na capstone at mga pamantayan sa pagtanggap para sa produksyon |

## Magsimula rito

**Nakaraang landas:** [module 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Kung mayroon ka nang katumbas na karanasan sa pagpapatakbo ng MCP server at client,
magpatuloy sa opsyonal na yugtong ito. Makabubuti ang pagiging pamilyar sa Python, terminal, batayang
SQL, at mga variable ng kapaligiran.
Basahin [ang panimula](./00-Introduction/README.md), at pagkatapos ay sundan ang mga lab
ayon sa pagkakasunod-sunod. Magsimula sa [mga offline na pagsubok](./solution/README.md#run-without-external-services)
bago mag-provision ng anuman. Kinakailangan ang Python at pag-download ng mga dependency;
hindi kailangan ang Azure, PostgreSQL, Docker, at VS Code para sa mga offline na pagsubok.

Nagbibigay ang app ng mga pinangalanan at naka-parameter na read operation sa halip na walang limitasyong SQL na isinulat ng modelo.
Sinasaklaw pa rin ng aralin tungkol sa ligtas na pag-query ang introspection at
analytics nang hindi ipinahihiwatig na hangganan sa seguridad ang filter ng mga keyword ng SQL.
Hayagang pinipili ang store sa bawat tawag; kung walang napiling store, gumagamit ito ng
kahilingang may maraming round trip (MRTR), hindi ng estado ng koneksyon.

## Piliin ang mga tamang pagsusuri

Sinusubukan ng mga offline na pagsubok ang **aktuwal na opisyal na SDK**, discovery, JSON-RPC stdio,
kinakailangan `resultType`, pagtanggi sa bersyon, lahat ng limang tool, MRTR, pagpapatunay ng argumento
, pag-log para sa operator sa stderr, at mga hangganan ng iniksyon sa database/ng provider.
Hindi **nila** napatutunayan ang RLS ng PostgreSQL, kalidad ng pagraranggo ng pgvector, pagkakakilanlan sa Azure,
pagiging available ng deployment sa Foundry, interoperability ng VS Code, mga build ng container,
o imprastraktura ng Azure.

Tumatakbo lamang ang live na pagsubok sa database kapag `TEST_DATABASE_URL` tinutukoy ang isang dati nang
na-provision, na-seed, at disposable na database ng lab. Kung wala ang setting na iyon, nilalaktawan ng pytest
ang live na pagsubok; gumamit ng totoong database upang suriin ang RLS. Hindi nagde-deploy ang default na command para sa pagsubok
ng mga resource sa cloud, nagpapatakbo ng Docker, o nagkakaroon ng singil sa cloud.

## Mga opisyal na sanggunian

- [Talaan ng mga pagbabago sa rebisyon](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Mga pinakamahusay na kasanayan sa seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Komunidad ng MCP](https://modelcontextprotocol.io/community/communication)

Pagkatapos ng capstone, magpatuloy sa [module 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->