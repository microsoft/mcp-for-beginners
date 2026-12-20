# Foundry Toolbox nedir?

**İsteğe bağlı – bulut gerektirir.** Bu ders ücretsiz başlangıç öğrenme yolunun dışındadır.

**Seviye:** Orta; isteğe bağlı. **Planlanan süre:** için 15 dakika
bir toolbox'ınız varsa uygulamalı adımlar;
okuma dahil 30–45 dakika. **Ön koşul:** [İstemci oluşturma](../02-client/README.md),
[Sunucuyu inceleme ve hata ayıklama](../13-mcp-inspector/README.md)ve
[Toolkit, Toolbox ve bridge karşılaştırması](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**İsteğe bağlı öğrenme yolu:** Önce [Sunucuyu inceleme ve hata ayıklama](../13-mcp-inspector/README.md);
ardından [öğrenme yoluna dönün](../README.md#your-learning-path).

> [!WARNING]
> **Azure gerektirir (ücretli kaynaklar).** Bir Azure aboneliğine,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projesine, toolbox'a ve dağıtılmış bir modele ihtiyacınız var. Bu kaynaklar mevcut oldukları sürece ücretlendirmeye tabi olabilir
> Ücretsiz başlangıç öğrenme yolunu izliyorsanız bu dersi atlayın; kurstaki daha sonraki hiçbir şey
> buna bağlı değildir.

<!-- Separate callouts. -->

> Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Barındırılan uç noktayla ilgili uyarı:** Bu hedef, bu dersin yerel kodu ve
araçları için geçerlidir; Microsoft'un barındırılan hizmeti için geçerli değildir. Bu ders, barındırılan Foundry Toolbox uç noktasının hangi MCP
sürümünü kullandığını doğrulamaz ve kurs bu uç noktayı
şuna göre test etmemiştir: `2026-07-28`. Herhangi bir `2026-07-28`
davranışa güvenmeden önce
[Foundry Toolbox belgelerini](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ve istemcinizin gerçekten anlaştığı protokol sürümünü kontrol edin;
[3. Adım betiği](#step-3-list-tools-with-python) sürümü yazdırır. İlerlemenizi
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## İşiniz bitince temizleyin

Bu ders yalnızca bir toolbox'tan veri okur, dolayısıyla kaynak oluşturmaz. Bu ders için bir toolbox veya proje
oluşturduysanız, ücret ödemeyi durdurmak için daha sonra silin:
erişim belirtecini kabuğunuzdan temizleyin

1. Erişim belirtecini kabuğunuzdan temizleyin (bkz. [1. Adım](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell'de veya `unset TOKEN` bash'te.
2. Toolbox'ı şununla silin:
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 veya üzeri ve `microsoft.foundry` uzantısı)ya da
   Foundry Toolkit'teki Toolboxes sekmesinden silin:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Bir toolbox'ı sildikten sonra uç noktası çalışmayı durdurur.
3. Yalnızca bu ders için bir kaynak grubu oluşturduysanız, Azure portalında kaynak grubunu silin veya
   proje klasöründen `azd down` çalıştırın; bu komut
   kaynak grubunu oluşturan projedir. `azd down` kaynak grubundaki her şeyi kalıcı olarak siler; bu nedenle paylaşılan veya mevcut bir projede çalıştırmayın. Bkz.
   Kaynakları temizleme
   [Kaynakları temizleme](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Öğrenecekleriniz

Bu dersin sonunda şunları yapabileceksiniz:

- Foundry toolbox'ın ne olduğunu ve hangi araç türlerini bir araya getirebildiğini açıklamak.
- Agent'ların toolbox'a nasıl bağlandığını açıklamak.
- Microsoft Entra ID ile oturum açıp MCP Inspector
  ve Python MCP istemcisiyle bir toolbox'ın araçlarını listelemek.
- Neden `require_approval=always` tek başına bir araç çağrısını durdurmaz, açıklamak.

## Toolkit, Toolbox ve bridge farklı şeylerdir

**Foundry Toolkit** bir VS Code uzantısıdır. **Foundry Toolbox** bir Foundry projesindeki yönetilen bir
MCP uç noktasıdır; bu dersin konusu budur.
**MCP bridge** ise [5.13. derste](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
kendi kodunuzun MCP araçlarını bir agent'a aktardığı bir kurs örüntüsüdür. Bkz.
başlıklı [karşılaştırma tablosu](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ve
sözlük [sözlük](../../00-Introduction/glossary.md#foundry-toolbox).

## Toolbox nedir?

Bir [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
Foundry'nin şu yolla kullanıma sunduğu, özenle seçilmiş bir araç kümesidir: **tek bir MCP uyumlu
uç nokta**. Bunu bir Foundry projesinde bir kez oluşturursunuz; erişimi olan herhangi bir agent veya MCP istemcisi araçlarını keşfedip kullanabilir. Her aracın kimlik bilgileri
agent kodunuzda değil, proje bağlantılarında tutulur.
Her toolbox değişikliği, değiştirilemez bir

sürüm **oluşturur.**. İlk sürüm
olur; sonraki sürümler agent'ların `default_version`görebilmesi için kullanıma alınmalıdır.
görebilmesi için kullanıma alınmalıdır.

### Bir toolbox'ta bir araya getirilebilen araç türleri

Şu kaynağa göre: [desteklenen araçlar listesi](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
tek bir toolbox şunları bir araya getirebilir:

- [MCP sunucuları](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  şunlar dahil: [bağlayıcı ad alanlarıyla desteklenen yönetilen MCP sunucuları](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Önizleme**)
- [OpenAPI araçları](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent'tan agent'a (A2A) araçları](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web araması](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), kod yorumlayıcı, dosya arama, tarayıcı
  otomasyonu, Fabric IQ, Work IQ ve hatırlatıcı aracı
- [Araç arama](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  şunları ekler: `tool_search` ve `call_tool` büyük toolbox'lar için yardımcılar
- [Beceriler](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Önizleme**)

Bazı agent araçları toolbox'a eklenemez; bunlara şunlar dahildir:
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Her araç türü her bölgede veya her modelle kullanılamaz.

## Toolbox'ların agent'lara bağlanma şekli

Toolbox, Streamable HTTP üzerinden erişilen bir MCP sunucusudur. Çağıranlar bir
kapsam için Microsoft Entra taşıyıcı belirteci gönderir `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Metin açıklaması:* bir agent veya MCP istemcisi, Entra belirteciyle bir toolbox uç noktasına MCP istekleri gönderir. Toolbox her çağrıyı, proje bağlantılarında
saklanan kimlik bilgilerini kullanarak ilgili MCP sunucusuna, OpenAPI aracına, A2A agent'ına veya yerleşik araca iletir.
saklanan kimlik bilgilerini kullanarak ilgili MCP sunucusuna, OpenAPI aracına, A2A agent'ına veya yerleşik araca iletir.
saklanan kimlik bilgilerini kullanarak ilgili MCP sunucusuna, OpenAPI aracına, A2A agent'ına veya yerleşik araca iletir.

Yaygın bağlantı yöntemleri:

- **Barındırılan agent'lar** Microsoft tarafından sürdürülen
  [Python ve .NET tümleştirmeleriyle](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (bkz. [barındırılan agent'lar](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ile [Foundry Toolbox'ı LangChain ile kullanma](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Herhangi bir MCP istemcisi**, örneğin MCP Inspector veya bu dersteki Python istemcisi; bir toolbox'ın hangi araçları sunduğunu kontrol etmek için.
  örneğin MCP Inspector veya bu dersteki Python istemcisi; bir toolbox'ın hangi araçları sunduğunu kontrol etmek için.

Bir toolbox'ın iki [uç nokta örüntüsü vardır](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rol | Uç nokta | Kullanım amacı |
| --- | --- | --- |
| Tüketici | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Agent'ları bağlar; her zaman `default_version` |
| Geliştirici | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Belirli bir sürümü kullanıma almadan önce test eder |

`{project_endpoint}` şuna benzer:
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Onay sorumluluğu agent'ınıza aittir

Bir toolbox, bir aracı şu şekilde işaretleyebilir: `require_approval=always`. Ancak uç nokta **aracı
engellemez** `tools/call` ve kimseye sorulmadan çağrılabilir. Agent'ınızın kendi kodu, kullanıcıya araç adını ve bağımsız değişkenleri göstermeli, onay beklemeli ve ancak bundan sonra çağrıyı yapmalıdır. Yalnızca bir sistem istemi
bunu uygulamaz. Bkz.
Araç onayını zorunlu kılma
şuradaki onay yönergeleri:
[Araç onayını zorunlu kılma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
İstemcinize LLM ekleme [İstemcinize LLM ekleme](../03-llm-client/README.md),
ve türlenmiş`yes` onay:
[5.13. ders](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Araçları listelemek onları çalıştırmaz. Bu dersteki örnekler yalnızca araçları listeler.

## Başlamadan önce

Şunlara ihtiyacınız var:

- Zaten toolbox'ı olan mevcut bir Foundry projesi. Toolbox oluşturmak için şu yönergeleri izleyin:
  [Toolbox oluşturma ve yönetme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  veya [toolbox hızlı başlangıç kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Proje üzerinde **Foundry Kullanıcısı** rolü
  ([ön koşullar](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Oturum açmış [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ile `az login` projenin sahibi olan kiracıda.
- MCP Inspector için Node.js 26.14.0 LTS ve Python istemcisi için Python 3.13.

### Toolbox uç noktasını alma

Şunu kullanın: **tüketici** uç noktası. Şunlardan birini yapın:

- VS Code'da **Foundry Toolkit'i** Etkinlik Çubuğu'ndan seçin. My Resources altında
  **projenizi genişletin, ardından**, Tools'u seçin. **Tools'u seçin.**. Toolboxes **sekmesinde,**
  Endpoint URL **sütunundaki değeri kopyalayın.** sütunundaki değeri kopyalayın.
- Ya da şunu çalıştırın: `azd ai toolbox show <toolbox-name>` ve URL'yi yukarıdaki
  tüketici örüntüsüne göre oluşturun.

Bunu bir ortam değişkeninde saklayın. PowerShell'de:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash'te:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1. Adım: Oturum açın ve belirteç alın

Inspector bir taşıyıcı belirteç gerektirir. Foundry için kısa ömürlü bir Entra belirteci alın ve bunu bir ortam değişkeninde tutun. Belirteci asla URL'ye koymayın.
Bunu bir ortam değişkeninde tutun. Belirteci asla URL'ye koymayın.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Belirteci parola gibi koruyun. Yazdırmayın, paylaşmayın veya commit etmeyin.
> Komut satırına yazılan belirteçler kabuk geçmişine veya işlem listelerine girebilir; bu nedenle işiniz bittiğinde değişkeni temizleyin
> işiniz bittiğinde değişkeni temizleyin (bkz.
> [Temizleme](#clean-up-when-you-finish)).

## 2. Adım: MCP Inspector ile araçları listeleme

Sabitlenmiş Inspector CLI'yi toolbox'a karşı çalıştırın. Şunu gönderir: `tools/list` ve
sonucu yazdırır.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Sonuçtaki her aracın bir `name`, bir `description`, bir `inputSchema`ve ayrıca,
toolbox araçları için bir `_meta.tool_configuration.require_approval` değeri vardır. Inspector, yazdırırken hassas üstbilgileri sansürler. Diğer Inspector seçenekleri için bkz.
yazdırırken hassas üstbilgileri sansürler. Diğer Inspector seçenekleri için bkz.
bkz. [Sunucuyu inceleme ve hata ayıklama](../13-mcp-inspector/README.md).

## 3. Adım: Python ile araçları listeleme

Bu [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) betik, şu yöntemi kullanarak oturum açar:
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
oturumunuzu yeniden kullanan `az login` istemci. Toolbox'a bağlanır, tüm araçları listeler
ve her aracın adını, onay ayarını ve açıklamasını yazdırır. Hiçbir aracı çağırmaz ve belirteci asla yazdırmaz.
ve belirteci asla yazdırmaz.

klasöründen `16-foundry-toolbox/python` klasöründen:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Betik şunu okur: `TOOLBOX_ENDPOINT` ortam değişkeninden. Bunun yerine şunu kopyalayabilirsiniz:
`.env.example` şuraya: `.env` ve uç noktayı oraya yapıştırabilirsiniz; `.env` Git tarafından yok sayılır.
Değişken yoksa betik oturum açmadan önce durur.

Betiğin temel kısmı, belirteci üstbilgi olarak gönderir ve araçları ister:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` istemcinin, sunucu gerektirdiğinde eski bağlantı el sıkışma yöntemine geri dönmesini sağlar.
Böylece toolbox'ınızın hangi sürümü kullandığını görebilirsiniz.
Böylece toolbox'ınızın hangi sürümü kullandığını görebilirsiniz.

Örnek çıktı (yalnızca örnek amaçlıdır; araç adlarınız, sürümünüz ve açıklamalarınız
farklı olacaktır):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Eğer `send_email` bir agent tarafından kullanılsaydı, agent kodunun aramadan önce kullanıcıya
sorması gerekirdi.

## Diğer diller

Microsoft, toolbox tümleştirmelerini yalnızca **Python ve .NET için** sürdürür; bu nedenle bu
derste TypeScript, Java veya Rust örnekleri bulunmaz. Başka bir dilden toolbox çağırmak için düz bir MCP Streamable HTTP istemcisi kullanmanız, kendi
Entra belirtecinizi
için almanız ve barındırılan agent `https://ai.azure.com/.default`çalışma zamanı sözleşmesini
kendiniz uygulamanız gerekir
([Bir toolbox'ı barındırılan agent'la kullanma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Özel oturum açma kodu olmadan gösterilebildiklerinde diğer diller için örnekler planlanmaktadır.
Özel oturum açma kodu olmadan gösterilebildiklerinde diğer diller için örnekler planlanmaktadır.

## Sorun giderme

| Belirti | Kontrol edilecekler |
| --- | --- |
| HTTP 401 | Belirtecin süresi dolmuş veya yanlış kapsam kullanılmış. Şunun için yeni bir belirteç alın: `https://ai.azure.com/.default`. |
| HTTP 403 | İki erişim denetimi vardır: toolbox'ı çağıran kimliğiniz ve toolbox'ın her alt aracı çağırması. Önce projeyi, sürümü ve rolünüzü kontrol edin; bkz. [Toolbox kimlik doğrulaması](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Hiç araç yok veya beklenenden az araç var | Toolbox adını ve varsayılan sürümde araçların bulunduğunu kontrol edin. MCP, A2A veya OpenAPI araçları için bağlantılarını ve izinlerini kontrol edin. Yerleşik araçların sağlanması hâlâ sürüyor olabilir; birkaç saniye bekleyip yeniden deneyin. |
| Yeni bir sürümün araçları görünmüyor | Tüketici uç noktası yalnızca varsayılan sürümü sunar. [Sürümü yükseltin](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), veya geliştirici uç noktasıyla test edin. |
| Başka bir şey mi? | Şunları izleyin: [Sorun giderme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ve [Keşif sorunlarını tanılama](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Destek taleplerine asla belirteç eklemeyin. |

## Anlayıp anlamadığınızı kontrol edin

1. Yönetilen MCP uç noktası hangisidir: Foundry Toolkit mi, Foundry Toolbox mı?
   *Foundry Toolbox. Foundry Toolkit, VS Code uzantısıdır.*
2. Bir araç `require_approval=always`. Toolbox, kimsenin onaylamadığı bir aracı reddeder mi?
   `tools/call` kimsenin onaylamadığı *Hayır. Aracınızın kodu önce kullanıcıya sormalıdır
   önce.*
3. Aracılarda tüketici uç noktası neden kullanılır? *Her zaman varsayılan
   sürümü sunar; böylece aracı kodunu değiştirmeden yeni bir sürümü kullanıma alabilirsiniz.*

## Özet ve sonraki adım

Foundry toolbox, birçok türde aracı tek bir MCP uç noktasının arkasında sunar ve oturum açar
Microsoft Entra ID ile. Araçlarını Inspector ve Python ile listelediniz
hiçbirini çalıştırmadan. Temizlemeyi [unutmayın](#clean-up-when-you-finish),
ardından öğrenme yoluna [geri dönün](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->