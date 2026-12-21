# Çok turlu gidiş-dönüş kullanıcı girdisi

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

özgün araç isteğini
açmadan kullanıcıdan bir not stili seçmesini istemek. Sunucu `input_required`döndürür; istemci bir karar alır ve
yeni bir istek kimliğiyle yeniden dener. Araç yalnızca metni önizler: bir
model çağırmaz, dosya kaydetmez veya gerçek dünyada bir işlem yapmaz.

## Öğrenme hedefleri

- Her isteğin istemci yeteneklerinde form elicitation özelliğini duyurun.
- Tanıyın `input_required`, `inputRequests`, ve korumalı `requestState`.
- Durumu değiştirmeden yansıtın; `inputResponses` ve yeni bir JSON-RPC kimliği kullanın.
- Kabul etme, reddetme, iptal etme, hatalı yanıtlar ve süresi dolmuş durumları yönetin.
- Yeniden oynatmayı önlediğini iddia etmeden veya kullanıcı girdisini yetkilendirme olarak değerlendirmeden devamı çağırana ve bağımsız değişkenlere bağlayın
  önleme ya da kullanıcı girdisini yetkilendirme olarak değerlendirme iddiasında bulunmayın.
- İstemcinizin tanımadığı bir `resultType` değeri
  tamamlanmış saymak yerine reddedin.
- URL modu elicitation ile bir gizli bilgi alın: tam hedefi gösterin, izin isteyin, önceden getirme yapmayın ve sonucu almak için özgün isteği yeniden deneyin.
  izin isteyin, önceden getirme yapmayın ve sonucu almak için özgün isteği yeniden deneyin.

## Ön koşullar

Tamamlayın: [istemci dersi](../02-client/README.md) ve
[durumsuz istekler](../17-stateless-core/README.md). Bir uygulama seçin:

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Talimatlar |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modüler paketler 2.4.0; Node adaptörü 2.1.2 | [TypeScript çözümü](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ve ASP.NET Core tümleştirmesi 2.4.1 | [C# çözümü](solution/dotnet/README.md) |

Bulut kaynakları veya model kimlik bilgileri gerekmez. Bunlar depoda hedeflenen
sürümlerdir; destek sunan en eski sürümler değildir. Bkz.
[destek alt sınırı tablosu](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java'da yalnızca URL modu istemcisi vardır; bkz.
[Eşdeğerlik alıştırması (Java)](#parity-exercise-java). Rust burada uygulanmamıştır;
bu eksiklik, SDK özelliğinin sınırlı olduğuna kanıt değildir.

## Alışverişi çalıştırın ve gözlemleyin

Dilinizin README dosyasındaki adımları izleyin. İstemci varsayılan olarak gerçek bir STDIO sunucusu başlatır.
HTTP için sunucuyu şu komutla başlatın: `--http`, ardından istemciye
`--url http://127.0.0.1:8018/mcp` iletin.

| Aşama | Gerçek davranış |
| --- | --- |
| Girdi öncesi | İstemci şunu çağırır: `preview_note` ile `topic: "MCP"` ve form elicitation yetenek meta verileri. |
| Girdi gerekli | Sunucu bu isteği şununla tamamlar: `resultType: "input_required"`, bir `style` method değeri şu olan girdi isteği `elicitation/create`ve korumalı devam durumu. |
| Kullanıcı kararı | İstemci şunu sorar: `brief`, `detailed`, `decline`, veya `cancel`. Tanınmayan girdi onay sayılmaz. Sunucu tarafından istemciye istek gönderilmez. |
| Yeniden deneme | İstemci aynı aracı aynı bağımsız değişkenlerle, yeni bir JSON-RPC kimliğiyle, tam olarak aynı `requestState`değeriyle ve `inputResponses.style`ile çağırır. Gerekli tüm meta veriler yeniden gönderilir. |
| Tamamlama | Sunucu durumu ve yanıtı doğrular, ardından şunu döndürür: `resultType: "complete"`. Kabul etmek `brief` şunu üretir: `brief note about MCP`; reddetme/ve iptal, not içermeyen bir hata sonucu üretir. |

Python ve TypeScript iki çağrıyı açıkça gösterir. C# SDK'sinin
elicitation işleyicisini ve otomatik yeniden denemeyi kullanır; kablo testleri, bunları varsaymak yerine yeni kimliği,
değişmemiş durumu, bağımsız değişkenleri ve girdi yanıtını doğrular.

Bu yetenek olmadan form girdisi istenmesi `-32021`döndürür. Python ve C#
bunu her araç çağrısında açıkça denetler. TypeScript'in elicitation yardımcısı,
girdi isteği döndürürken, eksik yanıt sonrasında yeniden sorarken de denetim yapar.
Önceden tamamlanmış bir önizlemenin döndürülmesi için elicitation gerekmez. Her üç
SDK istemcisi de yeniden denemelerinde form yeteneğini duyurmaya devam eder.

### Şunu `resultType` işlem yapmadan önce denetleyin

Temel [protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
sonuçlar için üç kural belirler:

- Bir sonuç **MUST** şunu içermelidir: `resultType`. 2026-07-28 revizyonundaki bir sunucunun bunu
  dışarıda bırakması geçersiz bir sonuç gönderdiği anlamına gelir.
- İstemcinin tanımadığı bir `resultType` değer **MUST** geçersiz kabul
  edilmelidir. Desteklenen küme, temel değerler, `complete` ve
  `input_required`ile, ayrıca
  yetenekleri aracılığıyla duyurulan uzantıların değerlerinden oluşur. Bu istemci hiçbirini duyurmaz.
- İstemciler **MUST** bulunmayan bir `resultType` değerini yalnızca `complete` olarak değerlendirmelidir; bu,
  alanı göndermeyen eski protokol revizyonlarını çalıştıran sunucularla geriye dönük uyumluluk içindir.
  alanı göndermez.

Python SDK'si, 2026-07-28 `resultType` bağlantısında
bulunmayan bir araç sonucunu reddeder, ancak `"mystery"`gibi bilinmeyen bir dizeyi kabul eder. Python
istemcileri bu açığı küçük bir `known()` hata oluşturan denetimle kapatır;
sonucu yazdırmak yerine hata verir. `test_result_type.py` gerçek sunucuya karşı her iki durumu da kanıtlar.
gerçek sunucuya karşı her iki durumu da kanıtlar.

## Devam durumunu koruyun

> [!WARNING]
> HTTP modu, eğitim amaçlı herkese açık kimlikler kullanır: `Bearer local-alice` ve
> `Bearer local-bob`. Bunlar üretim kimlik doğrulaması değildir: başka bir yerel
> kullanıcı ikisini de taklit edebilir. Dinleyiciler yalnızca loopback adresine bağlanır, Host değerini sınırlar
> ve tarayıcı Origin başlıklarını reddeder. Bunları dışarı açmayın veya tünellemeyin.

Sunucu kimliği bu yerel sınırda belirler; asla `clientInfo`
ya da bir araç bağımsız değişkeninden almaz. STDIO, süreç sınırını kullanır; `local-process`.
Üretim dağıtımları bağımsız olarak doğrulanmış kimlik bilgileri ve her çağrı için
yetkilendirme gerektirir.

| Uygulama | Durum koruması |
| --- | --- |
| Python | `RequestStateSecurity` rastgele, süreç yerelinde bir anahtar, sona erme süresi, SDK istek bağlama ve çağıranı bağlayan bir geri çağırım kullanır. |
| TypeScript | `createRequestStateCodec` rastgele bir anahtar ve sona erme süresi kullanır; imzalı method/çağıran bağlaması ile korumalı araç/konusu değerleri yeniden denemede denetlenir. Belirteç imzalıdır, **şifrelenmiş değildir**. |
| C# | ASP.NET Core'un geçici ve süre sınırlı veri korumasını kullanır; korumalı çağıran, method, araç ve konu değerleri yeniden denemede denetlenir. Kullanıcının profiline anahtar yazılmaz. |

Durum on dakika sonra sona erer. Testler, `SAMPLE_STATE_TTL_SECONDS=1` değerini
uzun süre beklemeden sona ermeyi sınamak için ayarlar. Tüm uygulamalar yeniden
başlatıldığında anahtarlarını kaybeder. Gerçek bir çok örnekli dağıtım, güvenli biçimde paylaşılan anahtarlar ve tutarlı bir
kimlik sınırı gerektirir.

Belirteçleri istemciler için opak tutun ve içlerine gizli bilgi koymayın. Bütünlük ve
sona erme, belirteci tek kullanımlık yapmaz. Test, geçerli bir devamın
bilerek yeniden oynatılmasını sağlar ve aynı zararsız önizlemeyi alır. Durumu değiştiren bir araç
kalıcı, çağırana bağlı bir idempotency mekanizmasına veya işlemsel nonce tüketimine ihtiyaç duyar.
Girdi doğrulaması ve kullanıcı izni, yetkilendirmenin yerini tutmaz.

## Davranışı doğrulayın

Her dil, gerçek SDK sunucusuna karşı aynı beş testi çalıştırır. Testler
her iki aktarımı, gerçek SDK istemcilerini, bildirilen yetenekleri, kabulü,/reddetmeyi,/
iptali, geçersiz stilleri, eksik yanıtları, kurcalamayı, çağıran/konusu değişikliklerini,
sona ermeyi ve güvenli yeniden oynatmayı kapsar. İletim yapan bir HTTP kaydedicisi, SDK istemcisinin
yeni yeniden deneme kimliğini ve durumu tam olarak yansıttığını denetler. Testler deterministik yanıtları yalnızca
test tarafından başlatılan istemciye sağlar; normal istemci kullanıcının seçimini bekler.

Her sunucuyu bulmak ve listelemek için Inspector 2.18.0'ı modern modda kullanın: `preview_note`.
Kaydedilen Inspector 2.17.0 denetimi **araç keşfini**, kapsıyordu; etkileşimli MRTR
tamamlamasını değil. Tam girdi alışverişi için SDK istemcisini veya testleri kullanın.

HTTP testleri ancak sunucu gerçek bir `server/discover`
isteğine yanıt verdikten sonra başlar. Paylaşılan `readiness.py` yardımcı, en fazla 20
saniye boyunca gecikmeli yeniden dener ve ardından son hatayla başarısız olur; böylece yavaş bir makine yanlış bir
başarısızlığa yol açmaz. Sunucular URL'lerini yazdırmadan önce de dinlemeye başlar.

## Kimlik bilgilerini açığa çıkarmadan tarayıcıda sorun

Form, resepsiyon görevlisinin sorusunu sesli yanıtlamak gibidir: resepsiyon görevlisi
yanıtınızı duyar ve iletir. URL moduysa resepsiyon görevlisinin sizi bankaya ait özel
bir kabine yönlendirmesi gibidir. PIN'inizi kabinde yazarsınız ve resepsiyon görevlisi
bunu asla duymaz. Geri döndüğünüzde resepsiyon görevlisi
bankaya yeniden sorar ve banka işlemi tamamlayıp tamamlamadığınızı söyler.

Bu laboratuvarda resepsiyon görevlisi MCP istemcisidir; kabin, sunucunun
üzerinde barındırdığı küçük bir sayfadır `127.0.0.1`ve yeniden sorma, özgün araç
çağrısının yeniden denenmesidir. Bu `demo_forecast` araç, uydurma bir tahmini döndürmeden önce uydurma bir API anahtarına
ihtiyaç duyar. Anahtar istemciye, günlüklerine veya bir modele asla ulaşmaz.
Bu bölüm yalnızca Python'da uygulanmıştır.

### Form modunu veya URL modunu seçin

| | Form modu (`preview_note`) | URL modu (`demo_forecast`) |
| --- | --- | --- |
| Sunucu şunları gönderir: | `mode: "form"`, `message`, ve `requestedSchema` | `mode: "url"`, `message`, ve `url`; alan yok |
| Kişi yanıtlar | İstemcinin kendi kullanıcı arayüzünde | Tarayıcıda, sunucunun sayfasında |
| İstemci şunu döndürür: | `accept` ile `content`, `decline`, veya `cancel` | `accept` (yalnızca izin), `decline`, veya `cancel`; içerik yok |
| Yanıtı kim görür? | Önce istemci, sonra sunucu | Yalnızca sunucu |
| Şu durumlarda kullanın: | Not stili gibi hassas olmayan seçimler | Parolalar, API anahtarları, erişim belirteçleri, ödeme bilgileri |
| İstemcinin katılımı | `elicitation.form` (boş bir `elicitation` nesne de form anlamına gelir) | `elicitation.url` |

> [!IMPORTANT]
> Sunucular **MUST NOT** parola, API anahtarı, erişim
> belirteci veya ödeme bilgisi istemek için form modunu kullanmalı ve **MUST** bunlar için URL modunu kullanmalıdır
> ([Elicitation: kullanıcı etkileşimi modeli](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Bir demo için bile forma parola alanı eklemeyin.

### Alışverişi izleyin

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Katılımı belirtin.** İstemci, her isteğin
   `{"elicitation": {"form": {}, "url": {}}}` bölümünde
   `_meta["io.modelcontextprotocol/clientCapabilities"]`özelliğini duyurur. Sunucular **MUST NOT**
   istemcinin desteklemediği bir modu göndermelidir
   ([yetenekler](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   olmadan `url`, sunucu `-32021` ile hata döndürür
   `data.requiredCapabilities` ve bağlantı oluşturmaz. Form seçeneğine geri dönüş yoktur,
   çünkü gizli bilgi form modunu kullanamaz. Python SDK'si, herhangi bir
   değerini ilettiğinizde her iki modu da duyurur; bu nedenle `elicitation_callback`iptal edilen `url_client.py` form isteklerini görüntülemez.
   iptal edilen form isteklerini görüntülemez.
2. **Opak biçimde ilişkilendirin.** Bağlantı, rastgele 32 karakterlik bir kimlikle biter. Bu kimlikte
   kullanıcı adı, şehir veya anahtar bulunmaz. Sunucu sahibi ve sona erme zamanını kendi belleğinde tutar ve aynı kimliği
   içine koyar; böylece `requestState`mühürler ve `MCPServer` istemci bunu okuyamaz veya değiştiremez.
   istemci bunu okuyamaz veya değiştiremez.
3. **İzin isteyin.** İstemci, hangi sunucunun neden sorduğunu,
   tam URL'yi ve vurgulanan ana bilgisayar adını gösterir; ayrıca Punycode, metin
   öncesi `@`ve HTTPS olmayan sayfalar için uyarılar verir. Yalnızca `open` tarayıcıyı açar; diğer tüm
   yanıtlar iptaldir. İstemci URL'yi veya meta verilerini asla getirmez.
4. **İşlemi başka bir kanalda tamamlayın.** Sayfa, anahtarı yalnızca isteği başlatan
   aynı kişiden, yalnızca kendi kaynağından ve yalnızca bir kez kabul eder.
5. **Sonucu almak için yeniden deneyin.** `accept` “İzin verdim” anlamına gelir; “işlemi tamamladım” değil.
   İstemci özgün `tools/call` isteği yeni bir JSON-RPC kimliğiyle,
   aynı bağımsız değişkenlerle, tam olarak aynı `requestState`değeriyle ve `inputResponses.connect`.
   Sunucu kendi deposunu denetler. Sayfada işlem tamamlanmadıysa sunucu
   aynı bağlantıyla başka bir `input_required` döndürür ve istemci
   yeniden izin istemez
   ([URL modu istekleri](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

2026-07-28 revizyonu `notifications/elicitation/complete` ve
`elicitationId` alanını kaldırdı. İstemci sonucu, özgün isteği yeniden deneyerek öğrenir; yeniden denemeleri ilişkilendirmesi gereken sunucular kendi tanımlayıcılarını
alanına koyar.
`requestState` ([changelog item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Tamamlanma bildirimi beklemeyin.

### URL modu laboratuvarını çalıştırın

Şu `solution/python`, Python çözümündeki ortamla
[Python çözümü](solution/python/README.md) etkin:

```powershell
python -W error url_client.py
```

Yazın `open`. Varsayılan tarayıcınız sayfayı açar. Şu kullanıcı olarak oturum açın: `local-process`,
şu gibi uydurma bir anahtar girin: `demo-key-12345` (8-64 harf, rakam, tire veya
alt çizgi), ardından **Bağlan**. Terminale dönüp Enter tuşuna basın.
Bağlantı noktası ve bağlantı kimliği her çalıştırmada farklıdır:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

İşlemi tamamlamadan Enter tuşuna basarsanız ikinci bir
`input_required` satır görürsünüz ve `The server says the browser step isn't finished yet.`
Yeniden çalıştırıp `decline` yazarak başarılı olmayan sonucu açıkça görebilirsiniz:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Şunu kullanarak `--no-browser` tarayıcı açmak yerine URL'yi yazdırın. HTTP için
şunu `python -W error url_server.py --http` bir terminalde,
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` diğerinde çalıştırın.
İstemci şunu gönderir: `Bearer local-alice`, bu nedenle sayfada şu kullanıcı olarak oturum açın: `local-alice`.
Bu eğitim amaçlı oturum açma bilgileri herkese açıktır; gerçek bir sayfanın OpenID Connect oturumu gibi kendine ait bir oturum açma yöntemi vardır.
OpenID Connect oturumu.

### Laboratuvar güvenlik kurallarını nasıl karşılıyor?

Tüm kurallar, aksi belirtilmedikçe
[bilgi isteme sayfasından](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
alınmıştır.

| Kural | Gereklilik düzeyi | Bu laboratuvarda |
| --- | --- | --- |
| Bilgi isteyen sunucuyu belirtin | İstemci **ZORUNLU** | İstemde sunucunun adı ve aktarım yöntemi belirtilir. |
| Açıkça reddetme ve iptal seçenekleri sunun | İstemci **ZORUNLU** | `decline` ve `cancel` istemde; `cancel` bekleme sırasında. |
| URL'yi veya meta verilerini önceden getirmeyin | İstemci **YAPMAMALI** | İstemci sayfaya hiçbir zaman bağlanmaz; testler her sayfa isteğini sayar. |
| Açık izin almadan URL'yi açmayın | İstemci **YAPMAMALI** | Yalnızca `open` tarayıcıyı açar. |
| İzin almadan önce URL'nin tamamını gösterin | İstemci **ZORUNLU** | `Full URL:` ASCII dışı karakterlerin kodlanmış olduğu satır. |
| Alan adını vurgulayın; Punycode konusunda uyarın | İstemci **ÖNERİLİR** | `Destination: >>> host <<<` ve uyarılar. |
| URL'yi, istemcinin ve modelin içeriği veya girdiyi göremeyeceği şekilde açın | İstemci **ZORUNLU** | Sistem tarayıcısı URL'yi açar; istemci sayfayı hiçbir zaman okumaz. |
| URL'de son kullanıcı verisi veya önceden kimliği doğrulanmış erişim bulunmamalıdır | Sunucu **BULUNMAMALI** | Bağlantı yalnızca rastgele bir kimlik içerir; sayfa yine de oturum açmayı gerektirir. |
| Adımı tamamlayan kullanıcı, adımı başlatan kullanıcı olmalıdır | Sunucu **ZORUNLU** | Sayfadaki oturum açma, bağlantıyı oluşturan çağıranla eşleşmelidir. |
| Bilgi istemeyi istemciye ve kullanıcı kimliğine bağlayın | Sunucu **ZORUNLU** | Bağlantı ve mühürlenmiş `requestState` çağırana bağlanır. |
| Kimlik bilgileri istemciden geçmez; sunucu bunları istemciye göndermez | **ZORUNLU** ([OAuth akışları bölümü](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Araç sonucu yalnızca anahtarın sunucuda kaldığını belirtir. |
| Reddetme ve iptali ele alın | Sunucu **ZORUNLU** | Sunucu bağlantıyı siler ve bir hata sonucu döndürür. |
| Geliştirme dışında HTTPS kullanın | Sunucu **ÖNERİLİR** | Döngüsel adres HTTP'si yalnızca bu laboratuvar içindir. |

Bu tercihler protokol kuralları değil, alıştırma amaçlıdır: her bağlantı bir kez çalışır ve
istek durumu on dakika sonra sona erer; sayfa da `Host`
ve `Origin` kontrol eder, ayrıca `no-store` ve kısıtlayıcı bir İçerik Güvenliği Politikası gönderir.
URL modu üçüncü taraf bir hizmete bağlanır; MCP sunucusunda oturum açma yöntemi değildir.
Sunucular **YAPMAMALI** kullanıcıları kendi başlarına yetkilendirmek için URL moduna güvenmemelidir.

### URL modunu doğrulayın

Şurada `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Şunları bekleyin: `Ran 27 tests` ve `OK`. Testler, enjekte edilen geri çağırmalar aracılığıyla kişi adına yanıt verir ve yerel bir HTTP istemcisiyle tarayıcı gibi davranır; bu nedenle gerçek bir tarayıcı
açılmaz.
açılmaz.

| Kanıtlananlar | Şuradaki testler `test_url_mode.py` aksi belirtilmedikçe |
| --- | --- |
| Yerel açık katılım | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Hedefin ve iznin tam olarak doğrulanması | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Önceden getirme yok | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Opak bağıntı | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Gizli bilgi istemciden uzak kalır | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Sonuç için yeniden deneme; `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Form ve URL ayrımı | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Reddetme, başarılı olmayan açık bir sonuç verir | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Başlatan ve tamamlayan aynı kullanıcıdır | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Bilinmeyen `resultType` geçersizdir | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Eşdeğerlik alıştırması (Java)

URL modu istemcisini Java SDK'sının modern API'sine taşıyın
(`io.modelcontextprotocol.modern`). Çözümlü yanıt
[Java URL modu istemcisi](solution/java/README.md). Yalnızca bir istemcidir; Python
Python `url_server.py`.

1. Her isteğin istemci yeteneklerinde `elicitation.url` duyurun.
2. Bir araç `input_required` URL modu isteğiyle döndüğünde, şunları yazdırın:
   sunucu adını, URL'nin tamamını ve ana bilgisayarı; ardından okuyun `open`, `decline`, veya
   `cancel`.
3. URL'yi yalnızca `open`sonra açın; `java.awt.Desktop.browse` ya da
   yazdırın. İstemciden URL'ye hiçbir HTTP isteği göndermeyin.
4. Orijinal `tools/call` isteğini yeni bir istek kimliğiyle, aynı
   argümanlarla, tam olarak aynı `requestState`ve `inputResponses.connect`.
5. değerini `resultType` dışında `complete` veya `input_required`.
6. Şunu hedef olarak kullanın: `url_server.py --http` Python istemcisiyle aynı
   `complete:` ve `error: decline:` satırlarını yazdırdığını doğrulayın.

Çözümlü yanıtta 4 JUnit testi bulunur ve `parity_check.py` 6 senaryo çalıştırır.
Bunlar Java ve Python dökümlerini satır satır karşılaştırır. Bir eksiklik sürmektedir:
Java SDK 2.2.0, `resultType` olarak `complete`bulunmayan bir sonucu, hatta
2026-07-28 sunucusundan gelen bir sonucu bile kabul eder ve eşdeğerlik testi bunu kaydeder. Gerçek bir tarayıcının açılması
**DOĞRULANMADI**; otomatik kontroller `--no-browser`.

## Bunun yerine geçenler

Bilgi isteme, güncel
[MRTR modelini kullanır](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Kullanımdan kaldırılmış Sampling veya Roots yüklerini önerilen API'lere dönüştürmez.
Model üretimi için mevcut
[doğrudan sağlayıcı istemcilerini](../03-llm-client/README.md) veya
[bir modeli doğrudan çağırmayı kullanın (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Bağlam için [izin verilen belge bağımsız değişkenlerini kullanın](../17-stateless-core/README.md).
Şuraya bakın: [3.14. dersin nereye taşındığı](../14-sampling/README.md) ve
[kullanımdan kaldırılmış kayıt defteri](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Kaynak bilgileri

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  ve `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR kılavuzu](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  ve `packages/server/src/server/requestStateCodec.ts`
  ([kaynak](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  ve `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([kaynak](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL modu, kurulu `mcp==2.3.0` türleri `ElicitRequestURLParams` ve
  `InputRequiredResult` (`mcp_types/_types.py`)kullanır. İstemci yeteneği şuradan gelir:
  şuradan `ClientSession` (`mcp/client/session.py`), bu da bir
  ayarlandığında form ve URL modlarını birlikte bildirir. `elicitation_callback` ayarlanır.
- Spesifikasyon: [bilgi isteme](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [çok turlu gidiş-dönüş istekleri (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` kuralları](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  ve [değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Kaydedilen çalıştırmalar ve sınırlamalar şurada yer alır: [geçiş raporu](../../working/mcp-2026-07-28-migration.md).
Şuraya dön: [modül öğrenme yolu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->