# Foundry Toolbox ile barındırılan bir aracı oluşturma

**İsteğe bağlı – bulut gerekir.** Bu ders, ücretsiz başlangıç düzeyindeki öğrenim yolunun dışındadır.

**Aşama 5 · İleri Düzey · İsteğe Bağlı.** **Tahmini süre:** 60–90 dakika,
bulut kaynaklarının sağlanması hariç. **Ön koşul:**
[Foundry Toolbox nedir?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(3.16. ders) ve
[MCP'yi Foundry aracılarıyla tümleştirme](../mcp-foundry-agent-integration/README.md)
(5.13. ders).

> [!WARNING]
> **Azure (ücretli kaynaklar).** Bir Azure aboneliğine, toolbox içeren bir
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projesine ve dağıtılmış bir modele ihtiyacınız var. Bu kaynaklar mevcut oldukları sürece ücret doğurabilir
> Ücretsiz başlangıç düzeyindeki öğrenim yolunu izliyorsanız bu dersi atlayın;
> kursun ilerleyen bölümleri buna bağlı değildir. İşiniz bittiğinde
> [İşiniz bitince temizleme](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Barındırılan uç noktayla ilgili uyarı:** Bu hedef, bu kursun yerel kodu ve
araçları için geçerlidir; Microsoft'un barındırılan hizmeti için değil. Bu ders, barındırılan Foundry Toolbox uç noktasının hangi MCP
sürümünü kullandığını doğrulamaz ve kurs bu uç noktayı
ile sınamamıştır. Buradaki örnekler toolbox'ı `2026-07-28`aracılığıyla çağırır
Microsoft'un aracı kitaplıklarını kullanarak, bu nedenle protokol sürümünü yazdırmaz.
Herhangi bir `2026-07-28` davranışa güvenmeden önce
[Foundry Toolbox belgelerini](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
kontrol edin ve
[3.16. dersin listeleme betiğini](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
çalıştırın; bu betik, toolbox'ınızın üzerinde anlaştığı sürümü yazdırır. İlerlemenizi şurada takip edin:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Neler öğreneceksiniz

Bu dersin sonunda şunları yapabileceksiniz:

- Araçlarını bir Foundry
  toolbox'ından alan bir barındırılan aracıyı Python veya .NET'te çalıştırmak.
- şunun `require_approval=always` tek başına bir araç çağrısını durdurmadığını göstermek ve
  önce kullanıcıya soran, çağıran tarafında bir onay denetimi eklemek.
- Bir aracıyı tek bir toolbox sürümüne sabitlemek ve sürüm yükseltmenin nasıl çalıştığını açıklamak.
- Büyük bir toolbox için araç aramasının ne zaman etkinleştirileceğini açıklamak.
- Bir toolbox'ın, kullanıcı adına sonraki araçta nasıl kimlik doğrulaması yaptığını açıklamak.

## Toolkit, Toolbox ve köprü farklı şeylerdir

**Foundry Toolkit** bir
toolbox için başlangıç kodu oluşturabilen bir VS Code uzantısıdır. **Foundry Toolbox** bu derste kullanılan yönetilen MCP uç noktasıdır.
**MCP köprüsü** şuradaki [5.13. ders](../mcp-foundry-agent-integration/README.md) ise
kendi kodunuzun MCP araçlarını bir aracıya aktardığı bir kurs örüntüsüdür. Şuradaki
[karşılaştırma tablosuna](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ve sözlükteki şu girdilere bakın:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ve
[MCP köprüsü](../../00-Introduction/glossary.md#mcp-bridge).

## Örnek nasıl bir araya geliyor?

Her örnekte iki program bulunur:

- Bir **barındırılan aracı** üzerinde Responses protokolünü sunar
  `http://localhost:8088`. MCP üzerinden toolbox'ınıza bağlanır, bir
  Microsoft Entra belirteci kullanır ve modelin araçları seçmesine olanak tanır.
- Küçük bir **istemci** aracıya bir soru gönderir. Aracı, onay gerektiren
  bir aracı çalıştırmak istediğinde istemci araç adını ve
  bağımsız değişkenlerini gösterir ve çalıştırmadan önce size `y/N` sorar.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Metin açıklaması:* siz istemciye bir soru sorarsınız; istemci de bunu
barındırılan aracıya gönderir. Aracı, toolbox'ın araçlarını listeler. Model onay
gerektiren bir aracı seçtiğinde, aracı aracı çağırmak yerine bir onay isteği
döndürür. İstemci size araç adını ve bağımsız değişkenlerini gösterir ve `y`.
yanıtınızı aynı konuşmada geri gönderir. Aracı, aracı yalnızca onay verdiyseniz
çağırır; aksi takdirde araç kullanmadan yanıt verir.

| Dil | Barındırılan aracı | İstemci | Onay denetimi |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Kurulum ve çalıştırma adımları [Python README dosyasında](python/README.md) ve
[.NET README dosyasında](dotnet/README.md).

## bulunur.

Onay sizin kodunuzun sorumluluğundadır `require_approval=always`
([Bir toolbox'ta bir aracı require_approval Configure](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
olarak işaretleyebilirsiniz. **Bu ayar**. barındırılan toolbox MCP uç noktası **için bir**
`tools/call` aracı çağrısını engellemez; dolayısıyla bir aracı, kimseye
sorulmadan da çağrıda bulunabilir. Sistem istemindeki "her zaman önce sor" gibi
bir cümle de bunu zorunlu kılmaz. Aracıyı çalıştıran kod duraklamalı, kullanıcıya
sormalı ve yalnızca evet yanıtından sonra devam etmelidir. Bkz.
[Araç onayını zorunlu kılma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Aracı çerçeveleri yardımcı olur, ancak denetimin kendisi değildir:

- Python'da, `FoundryToolbox` ayarlamadığınızda aracın `require_approval` metadata
  bilgilerini okur ve `approval_mode`bu nedenle o araca yapılan çağrıyı bir
  `mcp_approval_request`.
- .NET'te, `AddFoundryToolboxes` araçları `always` sarmalayarak bir
  çalıştırmak yerine onay isteği üretmelerini sağlar.

Her ikisi de yalnızca isteği **oluşturur.** Yine de birinin bunu bir kişiye göstermesi
ve yanıtı geri göndermesi gerekir. Bu örneklerde bunu istemci yapar ve karar
test edebileceğiniz küçük bir işlev tarafından verilir:

- Yalnızca `y` veya `yes`.
- yazdığınızda onay verir. **Başka her şeyi** reddeder; boş satır da buna dahildir.
- Şu durumlarda **reddeder:** Sorulacak kimse yoksa ((örneğin, girdi bir yönlendirme işleminden geçiriliyorsa veya
  program CI'da çalışıyorsa).).
- Almadığı bir isteği ya da araç adı eksik olan veya **JSON nesnesi biçiminde olmayan bağımsız değişkenler içeren bir isteği** reddeder.
  Yanıtı, aynı konuşmada eşleşen
- ile bir `mcp_approval_response` olarak gönderir.
  `approval_request_id`Python (`previous_response_id`).

, kısaltılmış biçim; tam sürüm ayrıca neden reddettiğini de yazdırır (`approval.py`Tam sürüm ayrıca neden reddettiğini de yazdırır):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) aynı kurallara uyar ve `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Yanıt depolamayı devre dışı bırakmayın.** Barındırılan aracı, bekleyen her
> onay isteğini saklar; böylece yanıtınızı istekle eşleştirebilir. İstemci
> `"store": false`gönderirse Python ana bilgisayarı bu durumu kaydetmez ve
> `mcp_approval_response` eşleştirilemez. Örnekler hiçbir zaman `store`.

Learn, `require_approval: never` kullanılmasını önerir; ancak çalışma zamanınız duraklatma,
yanıt toplama ve devam etme işlemlerini destekliyorsa farklıdır. Bu örnekler bunları yapabilir; bu nedenle
`always`ayarını korurlar. Bunu kursun diğer onay materyalleriyle karşılaştırın:

- Şuradaki onay yönergeleri: [İstemcinize bir LLM ekleme](../../03-GettingStarted/03-llm-client/README.md).
- Şuradaki tür denetimli`yes` onay: [5.13. ders](../mcp-foundry-agent-integration/README.md).
- [Onay, aracınızın sorumluluğundadır](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  3.16. derste.
- Şuradaki [güvenlik modülü](../../02-Security/README.md).

## Toolbox sürümünü sabitleme

Bir toolbox'taki her değişiklik, yeni ve değiştirilemez bir **sürüm**
([Toolbox sürümlerini yönetme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
oluşturur. İlk sürüm toolbox'ın `default_version`sürümü olur. Sonraki sürümler, siz
varsayılan sürüme yükseltmedikçe
[aracılara ulaşmaz.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Bir toolbox'ın iki uç noktası vardır
([Toolbox MCP uç noktasını alma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rol | Uç nokta | Davranış |
| --- | --- | --- |
| Tüketici | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Her zaman geçerli sürümü sunar `default_version` |
| Geliştirici | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Tam olarak belirtilen sürümü sunar |

İhtiyacınıza uygun olanı seçin
([Toolbox uç noktasını seçme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Varsayılanı izleyin** (tüketici uç noktasını)kullanın. Yeni bir sürümü yükseltmek,
  yeniden dağıtım yapmadan aracınızın araçlarını değiştirir. Her iki örnek de varsayılan olarak böyle çalışır.
- **Bir sürümü sabitleyin** (geliştirici uç noktasını)kullanın. Yapılandırmasını değiştirene kadar aracınız aynı araçları kullanmaya devam eder.
  Bunu bir sürümü yükseltmeden önce sınamak veya değişiklikleri
  her seferinde tek bir aracıya sunmak için kullanın.

Python örneğinde, `TOOLBOX_ENDPOINT` ayarını
geliştirici uç noktasına `TOOLBOX_NAME`olarak ayarlayarak bir sürümü sabitleyin; bu ayar
önceliklidir. .NET örneği `AddFoundryToolboxes` toolbox adıyla
kullanır; bu, tüketici uç noktasına bağlanır ve varsayılan sürümü izler.

## Büyük bir toolbox'ta araç bulma

Bir toolbox çok sayıda araç içerdiğinde, tüm açıklamalarını modele göndermek
bağlamı boşa harcar ve yanlış seçim olasılığını artırır.
[Araç arama](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
bunu çözer. Toolbox'a `{"type": "toolbox_search"}` ekleyin veya Foundry Toolkit'te **Araç
aramayı** seçin. Böylece `tools/list` toolbox'ın araçlarını gizler ve
bunun yerine iki yardımcı araç döndürür.
([Araç aramanın işleyişi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` doğal dilde bir `query` ve isteğe bağlı bir `limit`
  ((varsayılan 5, en fazla 10)) alır ve eşleşmesi en iyi araç tanımlarını
  BM25 ile sıralanmış olarak döndürür.
- `call_tool` Bulunan bir aracı adına göre çalıştırır.

Learn, toolbox'ta 10–15'ten fazla araç olduğunda araç aramasını önerir. Önemli
araçların kolay bulunmasını sağlamak için bir araçta `pin` veya `additional_search_text` ayarını yapın.
([Araç keşfini iyileştirme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Onay yine geçerlidir: istemcinin denetimi, onay isteğindeki **gerçek** araç adını ve
bağımsız değişkenlerini görür; bu nedenle isteği onaylamadan önce dikkatle inceleyin.
`call_tool` Örneklerde araç aramasını kullanmak için kod değişikliği gerekmez.

## Kullanıcı adına oturum açma

Aracınız toolbox'ta her zaman kendi Entra kimliğiyle oturum açar (yerel olarak çalıştırdığınızda
geliştirici kimlik bilgilerinizle). Sonraki bazı araçların,
istekte bulunan **kullanıcının kim olduğunu** bilmesi de gerekir; örneğin yalnızca o kullanıcının e-postalarını veya
dosyalarını okumak için. Bu ayarı aracının **proje bağlantısında**, yaparsınız; aracı
kodunda değil. ([Microsoft Entra kullanıcı temsilciliğini yapılandırma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Bağlantı için bir kimlik doğrulama türü seçin
([Kimlik doğrulama türü seçme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Kimlik doğrulama türü | İşlemi yapan | Notlar |
| --- | --- | --- |
| `UserEntraToken` | Kullanıcı adına Foundry veya aracı kimliği | Gelen aracı isteğindeki kullanıcı bağlamını kullanır |
| `AgentOnBehalfOfUser` (**Önizleme**) | Kullanıcı adına aracı kimliği | Şunu gerektirir: `AgentBlueprint` uç nokta şeması |
| `OAuth2` | Kullanıcı, konuşma sırasında araçta oturum açar | Kullanıcı ayrı bir OAuth iznini tamamlar |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Metin açıklaması:* kullanıcı istemci uygulamasında oturum açar ve uygulama
isteğini barındırılan aracıya gönderir. Aracı, kendi belirteci ve isteğin çağrı
kimliğiyle toolbox'ı çağırır. Toolbox aracının bağlantısını bulur, o kullanıcı
için temsilci belirtecini alır ve sonraki aracı çağırır. Araç yalnızca o
kullanıcının görebileceği verileri döndürür.

Şu kuralları aklınızda tutun:

- Barındırılan aracı tümleştirmeleri, isteğin çağrı kimliğini sizin yerinize
  toolbox'a (şu `x-agent-foundry-call-id` başlığında)iletir. Bunu asla sabit kodlamayın veya
  başka bir istekteki değeri yeniden kullanmayın.
- [OpenAPI araçları OAuth kimliği aktarımını desteklemez](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox içinde bile. Bunlar için anonim, anahtar tabanlı veya yönetilen kimlik
  doğrulaması kullanın.
- İki farklı kullanıcıyla test edin ve her birinin yalnızca kendi verilerini gördüğünü doğrulayın.
  Belirteçleri veya izin bağlantılarını günlüklere kaydetmeyin.

Kavramlar için şuraya bakın:
[Kullanıcı temsilciliği seçenekleri](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ve
[Aracıyı toolbox'a bağlama](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Önizleme özellikleri

Bu toolbox özellikleri **Önizleme**. aşamasındadır. Değişebilirler ve her bölgede
kullanılamayabilirler:

- **Beceriler** (**Önizleme**):
  [Beceriler](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Yönetilen bağlayıcılar** (**Önizleme**): tarafından desteklenen yönetilen MCP sunucuları
  [bağlayıcı ad alanları](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Uzun süre çalışan görevler** (**Önizleme**):
  [Uzun süre çalışan işlemler](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn, bu özelliği MCP belirtimine bağlar `2025-11-25`. Bu kurs
  bunu şu spesifikasyona karşı test etmedi `2026-07-28`; bkz.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** kimlik doğrulama (**Önizleme**): bkz.
  [Kullanıcı adına oturum açma](#sign-in-on-the-users-behalf).

Örnekler hiçbir Önizleme özelliğine bağlı değildir.

## Örnekleri çalıştırma

1. En az bir aracı olan bir araç kutusu oluşturun veya mevcut olanı yeniden kullanın. Onay denetiminin
   çalıştığını görmek için bir aracı işaretleyin `require_approval=always`. Şu adımları izleyin:
   [Araç kutusu uç noktasını alma](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   3.16. derste.
2. Kurulum için [Python README dosyasını](python/README.md) veya
   [.NET README dosyasını](dotnet/README.md) izleyin; `.env`ardından aracıyı başlatıp
   çağıranı çalıştırın.
3. Onay aracını gerektiren bir soru sorun. Önce `n` yanıtlayın ve
   aracın çalışmadığını doğrulayın. Ardından tekrar sorun ve `y`.
4. Çevrimdışı testleri çalıştırın. Bunlar, Azure olmadan onay kurallarını denetler.

## Diğer diller

Microsoft, yalnızca **Python ve .NET** için araç kutusu tümleştirmeleri sunuyor; bu nedenle bu
derste TypeScript, Java veya Rust örnekleri yok. Başka bir dil
düz bir MCP Streamable HTTP istemcisi, kendine ait Entra oturum açma yöntemi
`https://ai.azure.com/.default`ve barındırılan aracı
çalışma zamanı sözleşmesinin
([Barındırılan bir aracı olan araç kutusu kullanma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Diğer diller için örnekler planlanıyor. Bunlar şu konudaki testlerin tamamlanmasını bekliyor:
MCP belirtimi `2026-07-28`; ilerlemeyi şuradan takip edin:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## İşiniz bitince temizleme

Oluşturduklarınızı silerek ücret ödemeyi durdurun. Şunu kullanın:
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 veya üzeri ve `microsoft.foundry` uzantısı):

1. Yerel aracıyı durdurun (Ctrl+C) dosyanızı silin. Python ana bilgisayarını çalıştırdıysanız, onun yerel durum klasörünü de silebilirsiniz `.env`
   veya
   (`~/.agentserver/state_stores`klasörünü. `AGENTSERVER_STATE_ROOT`).
2. Araç kutusunu silin. Ardından uç noktası çalışmaz:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Araç kutusu sizin `azure.yaml`, `azd deploy --all`
   içinde tanımlanmışsa, onu yeniden oluşturur; onu `azure.yaml` içinden de kaldırın.
3. Yalnızca bu ders için oluşturduğunuz bağlantıları silin:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Eğer `azd` bu ders için Foundry projesini oluşturduysanız, şu komutu `azd down` şu klasörden çalıştırın:
   bu işlem projenin kaynak grubunu ve içindeki her şeyi kalıcı olarak siler
   ; bu nedenle paylaşılan bir projede çalıştırmayın. Eğer
   mevcut bir **projeyi** seçtiyseniz, `azd down` projeyi, kaynak grubunu
   ve dağıttığınız tüm barındırılan aracı olduğu gibi bırakır; artık ihtiyacınız olmayanları
   ayrı olarak (örneğin Foundry portalında).
5. silin. Yalnızca bu ders için bir kaynak grubu oluşturduysanız, onu
   bunun yerine Azure portalından silebilirsiniz.

Bkz. [Kaynakları temizleme](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Sorun giderme

| Belirti | Denetlenecekler |
| --- | --- |
| Aracı, eksik ayar hatasıyla kapanıyor | Şunu kopyalayın: `.env.example` şuraya `.env` ve tüm değerleri doldurun. |
| Araç kutusundan HTTP 401 veya 403 hatası alınıyor | Şununla yeniden oturum açın: `az login`ve projedeki rolünüzü denetleyin. Bkz. [Aracının araç kutusunda kimlik doğrulaması yapması](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Aracı başlıyor ancak hiç aracı yok | Şunu denetleyin: `TOOLBOX_NAME` ve varsayılan sürümde araçlar bulunduğunu doğrulayın. Bkz. [Bağlantı sorunlarını giderme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Onay istemi görünmüyor | Araç, aracınızın kullandığı sürümde `require_approval=always` olarak işaretlenmemiş. Sürümü denetleyin veya sabitleyin. |
| Onay yanıtı reddediliyor | Çağıran, yanıtı yeni bir konuşmada gönderdi veya depolama kapalıydı. Yanıtı şu komutla gönderin: `previous_response_id` ve `store` değerini `false`. |
| olarak ayarlamayın. | Çağıran, sormadan reddediyor (Girdi etkileşimli değil)(boru hattına yönlendirilmiş veya CI ortamında). Çağıranı bir terminalde çalıştırın. |
| Diğer sorunlar | Bkz. [3.16. dersin sorun giderme bölümü](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ve [Sorun giderme](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Destek taleplerine asla belirteç eklemeyin. |

## Bilginizi sınayın

1. Bir araç `require_approval=always`olarak işaretlenmiş. Onaylanmamış bir çağrıyı ne engeller?
   *Kodunuz: çağıran kullanıcıya sorar ve yalnızca açık bir evet yanıtı onay verir.
   Araç kutusu uç noktası çağrıyı engellemez.*
2. Çağıranınız terminali olmayan CI ortamında çalışıyor. Onay denetimi ne yapmalı?
   *Çağrıyı reddetmeli.*
3. Bir araç kutusunun 3. sürümünü oluşturdunuz ancak aracılar hâlâ 2. sürümü kullanıyor. Neden?
   *3. sürüm varsayılan olarak seçilmedi. Varsayılan yapın veya aracıları şu sürüme sabitleyin:
   3. sürüm geliştirici uç noktası.*
4. Araç aramasını ne zaman açmalısınız? *Bir araç kutusunda çok sayıda araç olduğunda (Öğrenme içeriği
   10–15'ten fazla araç öneriyor).*

## Özet ve sonraki adım

Araçlarını bir Foundry araç kutusundan alan barındırılan bir aracı çalıştırdınız ve
araç kutusu bunu zorunlu kılmadığı için kendi kodunuza bir onay denetimi
`require_approval`eklediniz. Ayrıca sürümleri sabitlemeyi ve büyük araç kutularında arama yapmayı
ve kullanıcı adına oturum açmayı öğrendiniz. Şunları yapmayı unutmayın: [kaynakları temizleyin](#clean-up-when-you-finish),
ardından şu sayfaya geri dönün: [Gelişmiş Konular genel bakışı](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->