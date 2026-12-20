# TypeScript’te Eski Eşli Alıştırması

> Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu, dersin eski eşli/yeni eşli alıştırmasının TypeScript sürümüdür.
Resmî TypeScript istemcisini,
[Python çözümünün](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) kullandığı aynı sabit eşlere bağlar, ardından hangi protokol
revizyonunun kullanıldığını kablo üzerinden kanıtlarsınız. Testler, SDK 2.4.0’ın nerede 2025-11-25’e geri döndüğünü, nerede
bunu reddettiğini ve sessiz bir alt sürüme geçişin nasıl başarısız kılınacağını gösterir.

Önce [dersi](../../README.md) ve
[TypeScript geçiş kartını](../../cards/typescript.md) okuyun. Bunlar, bu test paketinin denetlediği
kuralları açıklar.

## Gerekenler

- Node.js 26.14.0.
- Node.js’inizde `PATH` adıyla `python`adlandırılmış Python 3.10 veya üzeri. Eşler yalnızca
  Python standart kitaplığını kullanır, bu yüzden onlar için herhangi bir şey yüklemeniz gerekmez. Yorumlayıcınızın adı
  farklıysa `python3`değerini ayarlayın `PYTHON=python3` testleri çalıştırmadan önce.
  testleri.

İstemci `@modelcontextprotocol/client` 2.4.0 sürümüne sabitlenmiştir. TypeScript
6.0.3 sürümüne ve `@types/node` 26.0.0 sürümüne sabitlenmiştir. `cross-spawn` geçersiz kılma,
yukarı akıştaki 7.1.1 sürümünün commit’ini `f408280b07671b1c24d22c7282259016da80403a`,
aynı depodaki [durumsuz çekirdek çözümünün](../../../17-stateless-core/solution/typescript/README.md)
kullandığı kurala göre sabitler. npm, kilit dosyasındaki arşiv bütünlüğünü denetler.

## Testleri çalıştırma

Bu klasörde:

```powershell
npm ci
npm run build
npm test
```

Şunları bekleyin: `tests 30`, `pass 30` ve `fail 0` 15 saniyeden kısa sürede. Her test
kendi eş sürecini başlatır ve test bittiğinde durdurur.

## Test paketi nasıl çalışır?

Testler bir MCP sunucusu içermez. Python eşlerini şuradan başlatırlar:
`../python` ile `python <peer>.py`:

| Eş | Nedir? |
| --- | --- |
| `auth_error_peer.py` | Katı bir 2026-07-28 stdio sunucusu. `get_forecast` şunu gerektirir: `WEATHER_TOKEN=let-me-in`, yoksa `-32010`döndürür. Şunları yanıtlar: `initialize` ile `-32022`. |
| `legacy_peer.py` | Sabitlenmiş bir 2025-11-25 stdio sunucusu. `--discover-error` nasıl yanıtlayacağını seçer `server/discover`. |
| `broken_peer.py` | Sessiz kalan veya bozuk veri yazan ölü bir eş. |
| `http_peer.py` | 400, 401 veya 403 ile yanıt veren, sabitlenmiş bir 2025-11-25 Streamable HTTP sunucusu. `server/discover` ile yanıt verir. |

içindeki yardımcılar `src` laboratuvarın işini yapar:

- `trace.ts` stdio üzerinden gönderilen her JSON-RPC iletisini kaydeder (`recordTransport`) veya
  HTTP üzerinden gönderilenleri (`recordingFetch`). `proveRevision()` yalnızca izden hareketle belirler
  hangi revizyonun kullanıldığını. `requireModern()` hata verir `SilentDowngradeError` iz başarılı bir
  göstermezse `server/discover` ve sonraki her istek
  taşımadıysa `2026-07-28` içinde `_meta`. Bunu bir CI koruması olarak kullanın.
- `peers.ts` eşleri başlatır. `InPlaceStdioClientTransport` boş bir
  alt sınıfıdır `StdioClientTransport`. SDK 2.4.0, stdio yoklamasını yalnızca temel sınıfta kısa ömürlü bir kardeş süreçte çalıştırır; bu nedenle alt sınıf
  yoklamayı oturumun sürecinde tutar; böylece iz onu görebilir.
  iz onu görebilir.
- `outcomes.ts` bildirir `unsupported` eş bir
  yeteneği duyurmadığında veya araç listelemediğinde, isteği göndermeden. Şunu bildirir:
  `failed` istek gönderildi ve başarısız oldu.
- `policy.ts` laboratuvarın izin kuralını içerir; bu kural
  [Gözlemlenen SDK davranışı](#observed-sdk-behavior).

## Her test neyi kanıtlıyor?

Test adları `suite > test`.

| Test | Kanıtladığı şey | Kural |
| --- | --- | --- |
| otomatik modda 2026-07-28 kullanan bir eş > 2026-07-28’i keşfeder, initialize mesajını hiçbir zaman göndermez ve şema açısından geçerli yapılandırılmış içerik alır | `mode: 'auto'` şunları verir: `getProtocolEra() === 'modern'` ve `2026-07-28`. İz `server/discover`, `tools/list`, `tools/call`şeklindedir; her istek `2026-07-28` taşır `_meta`içinde ve `requireModern()` başarılı olur. | stdio: iki dönemi destekleyen bir istemci "**GEREKMELİDİR** ile yoklama yapmalıdır `server/discover` başka herhangi bir isteği göndermeden önce" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| otomatik modda 2026-07-28 kullanan bir eş > temel StdioClientTransport ile kardeş süreçte yoklama yapar; bu nedenle oturum izi dönemi kanıtlayamaz | Temel `StdioClientTransport`ile oturum izi şu noktadan başlar: `tools/list`, bu yüzden `proveRevision()` şunu söyler: `unproven` ve `requireModern()` hata verir; oysa `getProtocolEra()` şunu söyler: `modern`. | Alıştırma: dönemi kaydettiğiniz bir kablo izinden kanıtlayın |
| otomatik modda 2025-11-25 kullanan bir eş > sunucu keşfi şu yanıtı verdiğinde initialize isteğine geri döner:/method-not-found, invalid-params, uygulamaya özgü veya boş sonuç (4 test) | `-32601`, `-32602`, `-32000` ve boş sonuç da şu sürüme geri döner: `initialize` ile `2025-11-25`. Çağrı yine çalışır ve `requireModern()` hata verir. | stdio: "Geri dönüş **MUST NOT** tek bir belirli hata koduna bağlı olmalıdır" |
| otomatik modda 2025-11-25 kullanan bir eş > temel StdioClientTransport kardeş süreçte yoklama yaptığında yoklamayı değil initialize mesajını gösterir | Kardeş süreçteki yoklamayla oturum izi şunları gösterir: `initialize` ve `notifications/initialized` hiçbir `server/discover`. | yoktur |
| Alıştırma, yukarıdaki gibi > sabit mod, initialize öncesinde 2025-11-25 kullanan bir eşi reddeder | `{ pin: '2026-07-28' }` şu kodla reddeder: `SdkError` kodu `EraNegotiationFailed`. Yalnızca `server/discover` gönderildi. | [Sürümleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), eski sunucuya bağlanan modern istemci: "stdio üzerinde istemciler **GEREKMELİDİR** şunu göndermelidir: `server/discover` önce, hatanın belirleyici olmasını sağlamak için" |
| Sessiz alt sürüme geçiş başarısız olur > kardeş süreçte yoklamayla sabit mod, oturumun kendi sürecini hiç başlatmaz | Kardeş süreçteki yoklamayla sabit mod, oturum süreci herhangi bir şey göndermeden önce başarısız olur. | Sürümleme, yukarıdaki gibi |
| Sessiz alt sürüme geçiş başarısız olur > varsayılan mod yoklama yapmadan 2025-11-25’i kullanır ve iz koruması bunu yakalar | Varsayılan mod (`'legacy'`) önce şunu gönderir: `initialize` şu sürümle bağlanır: `2025-11-25`, çağrı da çalışır. Yalnızca `requireModern()` bunu fark eder. | Alıştırma: laboratuvarın iz koruması |
| Sessiz alt sürüme geçiş başarısız olur > varsayılan mod, yalnızca 2026-07-28’i destekleyen bir eş karşısında yüksek sesle başarısız olur | Katı eş şunu reddeder: `initialize` şu yanıtla: `UnsupportedProtocolVersionError` (`-32022`) ve `supported: ['2026-07-28']`, bu yüzden `connect()` reddeder. | [Sürümleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): modern sunucuya bağlanan eski istemci başarısız olur ve hata kodu uygulamaya özgüdür. Yalnızca modern sürümleri destekleyen bir sunucu "**GEREKMELİDİR** bir `initialize` isteğine verdiği herhangi bir hata yanıtında desteklediği protokol sürümlerini belirtmelidir" |
| yoklamaya hiç yanıt vermeyen bir eş > otomatik modda 500 ms’lik yoklama zaman aşımından sonra stdio üzerinde eski sürüm kabul edilir | Şu süre içinde yanıt gelmezse: `probe.timeoutMs` şuna geri döner: `initialize`. | stdio: "makul bir zaman aşımı süresi içinde yanıt vermiyorsa sunucu eskidir" |
| yoklamaya hiç yanıt vermeyen bir eş > geri dönmek yerine sabit modda başarısız olur | Aynı sessizlik, şu kodla reddedilir: `EraNegotiationFailed` sabit modda. | Sürümleme, yukarıdaki gibi: belirleyici biçimde başarısız ol |
| yoklamaya hiç yanıt vermeyen bir eş > eş ölü olduğunda belirlenen süre içinde başarısız olur (sessizdir veya bozuk veri gönderir) | Ölü bir eş şu kodla reddedilir: `SdkError` kodu `RequestTimeout` yoklama ve istek zaman aşımları içinde. İz `unproven`. | olarak kalır |
| Alıştırma: her beklemeyi sınırlayın > kimlik doğrulama, Streamable HTTP üzerinden hiçbir zaman bir dönem seçmez() yoklamadaki bir 401, bağlantı kurulmasını reddeder | ve initialize mesajını hiçbir zaman göndermez `SdkHttpError` 401, şu kodla reddedilir: `ClientHttpAuthentication`, durum 401. Tek HTTP alışverişi yoklamadır. | Alıştırma: 401 ve 403 yanıtları şuradan gelir: [yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), sürümlemeden değil |
| kimlik doğrulama, Streamable HTTP üzerinden hiçbir zaman bir dönem seçmez > şu yanıtla gelen bir 403: insufficient_scope InsufficientScopeError olarak iletilir ve initialize mesajı hiçbir zaman gönderilmez | şu yanıtla gelen bir 403: `WWW-Authenticate: Bearer error="insufficient_scope"` şu kodla reddedilir: `InsufficientScopeError`, bu bir `SdkError`değildir. Hiçbir `initialize`. | Yukarıdakiyle aynı |
| kimlik doğrulama, Streamable HTTP üzerinden hiçbir zaman bir dönem seçmez > yoklamadaki yalın bir 403, ClientHttpForbidden ile reddedilir | Bu başlık olmadan gelen bir 403, şu kodla reddedilir: `SdkHttpError` kodu `ClientHttpForbidden`. Test, yoklamaya yerel bir `fetch` iskele ile yanıt verir. | Yukarıdakiyle aynı |
| bir kesinti, Streamable HTTP üzerinden dönem kanıtı değildir > yoklamadaki bir 500, EraNegotiationFailed ile reddedilir | 500 yanıtı şu kodla reddedilir: `SdkHttpError` kodu `EraNegotiationFailed`, durum 500. Bir iskele kullanır. | Alıştırma: kesinti dönem kanıtı değildir |
| bir kesinti, Streamable HTTP üzerinden dönem kanıtı değildir > yoklama zaman aşımı içinde yanıt gelmezse RequestTimeout ile reddedilir | Yanıt vermeyen bir yoklama şu kodla reddedilir: `SdkError` kodu `RequestTimeout` HTTP üzerinden. Geri dönüş yapmaz. Bir iskele kullanır. | Yukarıdakiyle aynı |
| yoklamaya verilen boş bir 400 yanıtı > otomatik modda 2025-11-25’e geri döner | Boş bir 400 yanıtı şuna geri döner: `initialize`, ardından `tools/list` ve `tools/call` çalışır. | Streamable HTTP: 400 yanıtında istemci "**GEREKMELİDİR** yanıt gövdesini incelemelidir"; boş gövde, "şuna geri dön" anlamına gelir: `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| yoklamaya verilen boş bir 400 yanıtı > geri dönmek yerine sabit modda başarısız olur | Aynı 400 yanıtı şu kodla reddedilir: `EraNegotiationFailed` sabit modda. | Yukarıdakiyle aynı |
| desteklenmiyor, başarısız demek değildir > eksik yeteneği ve eksik aracı, bunları göndermeden desteklenmiyor olarak bildirir | `resources` ve `get_alerts` olarak işaretlenir. `unsupported`Ne `resources/list` ne de `tools/call` gönderilir. | Alıştırma: desteklenmiyor ve başarısız durumları için farklı çözümler gerekir |
| izin hatası bir başarısızlıktır, asla alt sürüme geçiş nedeni değildir > engellenen bir tools/çağrısı başarısızdır ve oturum 2026-07-28’de kalır | `-32010` üzerinde `tools/call` şöyledir: `failed`, dönem `modern`olarak kalır ve hiçbir `initialize` gönderilmez. Belirteçle çağrı `ok`. | başarılı olur |
| Alıştırma: kimlik bilgilerini düzeltin, asla alt sürüme geçmeyin > SDK 2.4.0 otomatik modu, engellenen bir stdio yoklamasını eski sürüm olarak algılar ve initialize mesajını gönderir | İle `--guard-discover`, yoklama şu yanıtı alır: `-32010`, ardından `'auto'` yine de gönderir. `initialize` SDK davranışını kaydeder. | Harfiyen stdio: "başka herhangi bir hata ... sunucu eskidir" |
| izin hatası bir başarısızlıktır, asla alt sürüme geçiş nedeni değildir > laboratuvar koruması, engellenen bir stdio yoklamasının initialize mesajından önce durdurulmasını sağlar | `refusePermissionFallback()` şu kodla reddeder: `connect()` şu yanıtla: `PermissionDeniedError` şu gönderilmeden önce: `initialize` gönderilir. | Alıştırma: laboratuvarın metinden kasıtlı olarak ayrılması |
| izin hatası bir başarısızlıktır, asla alt sürüme geçiş nedeni değildir > sabit mod da engellenen bir stdio yoklamasını initialize mesajından önce durdurur | Sabit mod şu kodla reddeder: `EraNegotiationFailed`, yalnızca `server/discover` gönderildi. | Sürümleme, yukarıdaki gibi: belirleyici biçimde başarısız ol |
| çıktı şemasını bozan yapılandırılmış içerik > istemci tarafından reddedilir ve başarısız olarak bildirilir (modern, eski) | İle `--bad-output`, `callTool()` hata verir `ProtocolError` `-32602` "Yapılandırılmış içerik, aracın çıktı şemasıyla eşleşmiyor"; bu her iki dönemde de geçerlidir. Hatalı içerik kablo üzerinden iletildiğine göre araç çalışmıştır. | [Araçlar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Sunucular **ZORUNDADIR** bu şemaya uygun yapılandırılmış sonuçlar sağlamalıdır" ve "İstemciler **ÖNERİLİR** yapılandırılmış sonuçları bu şemaya göre doğrulamalıdır" |
| çıktı şemasını bozan yapılandırılmış içerik > callTool çalıştığında SDK 2.4.0 tarafından denetlenmez() listTools'tan önce() | Daha önce bir `listTools()`, `callTool()` hata vermeden hatalı içeriği döndürür. SDK davranışını kaydeder. | Yukarıdakiyle aynı |

## Gözlemlenen SDK davranışı

Bunlar, SDK 2.4.0, Node.js 26.14.0
ve Windows'ta Python 3.13.14 ile 2026-12-05 tarihinde yapılan test çalışmalarından elde edilmiştir.

- **stdio yoklaması kardeş bir süreçte çalışır.** Temel
  `StdioClientTransport` kısa ömürlü ikinci bir süreçte yoklamalar yapar; bu nedenle
  oturumunuzun izinde hiçbir zaman görünmez `server/discover`. Yoklamanın aynı izde görünmesi gerekiyorsa
  `InPlaceStdioClientTransport`gibi bir alt sınıf kullanın.
- **HTTP'de kimlik doğrulama hiçbir zaman bir dönemi seçmez.** 401,
  `SdkHttpError(ClientHttpAuthentication)` yalın bir 403 ise
  `SdkHttpError(ClientHttpForbidden)`verir. Şu değerle birlikte gelen bir 403
  `error="insufficient_scope"` verir `InsufficientScopeError` bunun yerine:
  bir OAuth sağlayıcısı yapılandırmadığınızda taşımanın kapsam yükseltme yolu bu hatayı verir ve hata
  OAuth sağlayıcısına ulaşır `connect()` değişmeden. 403'ü
  işliyorsanız ikisini de yakalayın. Python SDK 2.3.0, yalın bir 401'de eski sürüme geri döner; TypeScript SDK
  2.4.0 bunu yapmaz.
- **stdio yoklamasındaki izin hatası bir dönemi seçer.** `'auto'`
  herhangi bir tanınmayan hata gibi ele alır ve `-32010` gönderir `initialize`.
  Bu, stdio kuralının lafzına uyar ancak asıl sorunu gizler.
  Sabitleme modunu veya `refusePermissionFallback()`.
- **gibi bir koruma kullanın..** `callTool()` Çıktı doğrulaması için önbelleğin ısınmış olması gerekir
  `structuredContent` denetler `outputSchema` daha önceki bir
  `listTools()`tarafından önbelleğe alınana göre; bu her iki dönemde de böyledir. Bu çağrı olmadan doğrulama yapmaz. İşte bu nedenle
  araçları `tryTool()` önce listeler.
- **Yanıt vermeyen bir stdio eşine `initialize`.** stdio yoklamasındaki sessizlik
  eski sürüm anlamına gelir; bu yüzden `'auto'` gönderir `initialize` ve ardından şu hatayla zaman aşımına uğrar:
  `RequestTimeout`. Bu bekleyişi sınırlamak için `{ timeout }` şunu `connect()` şuna aktarın.

## Kapsam dışı

**DOĞRULANMADI:**

- **Linux ve macOS.** Test paketi yalnızca Windows'ta çalıştırıldı. Örnek CI, testi
  Linux'ta çalıştırıyor; ancak hiçbir CI çalıştırması henüz testi yürütmedi.
- **Düzeltici `-32022` yeniden deneme.** Python test paketi, istemcinin
  sonrasında ortak bir sürümde bir kez daha denediğini kontrol eder `-32022`. Bu bağlantı noktası bunu yapmaz; çünkü
  önce bilinmeyen bir sürüm sunan bir istemci gerektirirdi. SDK'nın
  `supportedProtocolVersions` seçeneği buna izin verebilir, ancak bu denenmedi.
- **`-32020` ve `-32021` yoklamada.** bunları gönderen dondurulmuş bir eş yok; bu nedenle
  SDK'nın bunları nasıl ele aldığı çalıştırılmadı.
- **Genel `npm ci`.** Kilit dosyası,
  diğer depolanmış kilit dosyalarının kullandığı dahili npm proxy'sini kaydeder. `npm ci` genel kayıt defterinden alınan sürüm
  çalıştırılmadı.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->