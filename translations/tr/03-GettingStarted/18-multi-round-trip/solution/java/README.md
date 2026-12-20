# Java'da URL modu istemcisiyle elicitation

> Bu ders şu hedefe yöneliktir: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu, `url_client.py`dersindeki istemcinin Java'ya aktarılmış sürümüdür
[URL modu laboratuvarı](../../README.md#run-the-url-mode-lab). Yalnızca resmi
API'sini (`io.modelcontextprotocol.modern`) kullanır
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ve Python `url_server.py`ile iletişim kurar. Bu laboratuvar için Java sunucusu yoktur.

İstemci sunucu adını, tam URL'yi ve hedef ana bilgisayarı gösterir, ardından
herhangi bir şeyi açmadan önce izin ister. URL'nin kendisine hiçbir zaman istek göndermez ve
sonucu yalnızca ilk isteği yeniden deneyerek öğrenir `tools/call`.

## Ön koşullar

- Temurin JDK 25 (25.0.5.1+2 ile denetlendi) ve Maven 3.9.x.
- Python [çözümünün](../python/README.md) ortamı;
  `url_server.py` ve eşitlik denetimini çalıştırır.

## Derleme ve test

İçinde `solution/java`:

```powershell
mvn -B -ntp verify
```

Şunları bekleyin: `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ve
`BUILD SUCCESS`. Derleme çıktıları şuraya yazar: `target/url-client.jar`.

## Çalıştırma

STDIO üzerinden istemci şununla başlar: `../python/url_server.py` ile `python` şuradan
kendi `PATH`ortamınız. Python ortamını etkinleştirin, ardından `solution/java`:

```powershell
java -jar target/url-client.jar
```

Başka bir yorumlayıcı kullanmak için `--python <path>` ekleyin; `--no-browser` yazdırmak için
tarayıcı açmak yerine URL'yi ya da `--city` şehri değiştirmek için.

Yazın `open`. Varsayılan tarayıcınız sayfayı açar. Şu adla oturum açın: `local-process`,
gibi uydurma bir anahtar girin `demo-key-12345`ve **Bağlan**. Şuraya dönün:
terminal ve Enter tuşuna basın.

HTTP için sunucuyu `solution/python` içinde, ortamı etkinken başlatın:

```powershell
python -W error url_server.py --http
```

Ardından, başka bir terminalde, `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

İstemci şunu gönderir: `Bearer local-alice`, bu nedenle sayfada şu kullanıcı adıyla oturum açın: `local-alice`.
Bu çalıştırmada `--no-browser`kullanıldı ve tarayıcı
adımı tamamlanmadan önce Enter tuşuna bir kez basıldı. Bağlantı noktası ve bağlantı kimliği her çalıştırmada değişir:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Sunucuyu yeniden başlatın, istemciyi tekrar çalıştırın ve yazın `decline` belirgin bir
başarısızlık görmek için:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python istemcisiyle eşitliği doğrulayın

Python ortamı etkin durumdayken, `solution/java`derlemeden sonra:

```powershell
python -W error parity_check.py
```

Şunları bekleyin: `Ran 6 tests` ve `OK`. Her senaryo yeni bir `url_server.py`,
başlatır; çünkü sunucu bağlı bir anahtarı hatırlar. Betik kişinin
yanıtlarını yazar ve tarayıcı gibi davranır: sayfayı yükler, ardından formu sayfanın kendi
ile gönderir `Origin`. Gerçek bir tarayıcı açılmaz. Testler şunları kanıtlar:

- `test_http_open_connect_and_retry`: bağlantı noktaları ve bağlantı kimlikleri maskelendiğinde
  Java ve Python dökümleri aynıdır. Her ikisi de izin isteğini, erken bir
  yeniden denemeyi, tarayıcı adımını ve ardından `complete:`.
- `test_http_decline`: sonunda `error: decline:`.
- `test_http_unrecognized_answer_cancels`ile biten özdeş dökümler:
  tanınmayan bir yanıt işlemi iptal eder ve tarayıcıyı hiçbir zaman açmaz.
- `test_stdio_open_connect_and_retry`: STDIO üzerinden alınan özdeş dökümler;
  oturum açma `local-process` adımıyla.
- `test_unknown_result_type_is_invalid_not_complete`: bir proxy,
  son `resultType` değerini `mystery`olarak değiştirir; Java istemcisi de bir sonuç
  yazdırmak yerine hata verir.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: bir proxy, son
  değerini kaldırır `resultType`ve Java istemcisi sonucu tamamlanmış olarak kabul eder.
  Bkz. [Java SDK'sının burada yaptıkları ve yapmadıkları](#what-the-java-sdk-does-and-doesnt-do-here).

içindeki JUnit testleri `UrlClientTest` URL incelemesini, denetim
ve benzer görünen karakterlerin kaçışlanmasını, izin almayı ve bir bağlantıyı iki kez açmamayı kapsar.

## Alıştırma adımları ve kanıtlar

Bunlar, dersteki Java eşitlik alıştırmasının altı adımıdır.

1. **Her istekte `elicitation.url` bildirin.** İstemci yalnızca
   bir URL işleyicisi kaydeder `ToolSpec.urlElicitation`ve SDK her
   isteğin istemci yeteneklerini kayıtlı işleyicilerden oluşturur. `url_server.py`
   şu değer olmadan gelen bir isteği reddeder: `elicitation.url` ile `-32021` oluşturmadan önce
   bir bağlantı; bu nedenle hem ilk çağrı hem de erken yeniden deneme bunu kanıtlar.
2. **Sunucuyu, tam URL'yi ve ana bilgisayarı gösterin, ardından izin isteyin.** Bkz.
   `UrlModeUser.consent`; dökümler Python istemcisinin dökümleriyle eşleşir.
3. **Yalnızca şu koşuldan sonra açın: `open`.** Yalnızca `open` çağrıları `java.awt.Desktop.browse` (ya da
   URL'yi şu değerle yazdırır: `--no-browser`). İstemcide URL'ye
   istek gönderen bir kod yolu yoktur. `onlyOpenStartsTheBrowser` izin kuralını denetler.
4. **İlk isteği yeniden deneyin.** Her `callOnce()` yeni bir JSON-RPC isteği gönderir
   ve yeni bir kimlik kullanır. Yeniden denemede aynı bağımsız değişkenler, tam olarak aynı `requestState`,
   ve `inputResponses.connect`kullanılır. Sunucu, mühürlenmiş durumu kabul eder; bu durumu
   çağırana ve bağımsız değişkenlere bağlar ve işlemi tamamlar.
5. **Bilinmeyen bir `resultType`.** değeri reddedin
   `test_unknown_result_type_is_invalid_not_complete` SDK bunu yapar;
   `resultType` gösterildiği üzere. Eksik bir
6. **değer bilinen bir eksikliktir ve sonraki bölümde açıklanmıştır..** Python istemcisiyle aynı satırları yazdırın
   Dört döküm testi `complete:` ve `error: decline:` satırları dahil olmak üzere tüm çıktıyı karşılaştırır.

## Java SDK'sının burada yaptıkları ve yapmadıkları

- **Yapar mı?:** `ToolSpec.callOnce()` şunlardan birini döndürür: `CallToolResult` veya
  `InputRequiredResult`, bu nedenle istemci turları kendisi yürütür ve her
  `input_required` satırı Python istemcisi gibi yazdırır. `call()` turları yürütür
  kayıtlı işleyici aracılığıyla sizin için; bkz.
  [Turları Kendiniz Yürütme](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Yapar mı?:** Her istek yalnızca bir
  işleyicisi bulunan elicitation modlarını bildirir. Bu istemci yalnızca URL modunu bildirir. Python istemcisi, SDK'sı tek bir geri çağırım için her ikisini de duyurduğundan, form ve URL modlarını birlikte bildirir.
  Yapmaz
- **Eksik bir:** değerini reddetmez `resultType`. 2026-07-28'den itibaren bir sonuç
  şunu içerir: `resultType`ve istemci eksik bir değeri yalnızca `complete` olarak kabul eder
  önceki sürümleri kullanan sunucular için. Java SDK 2.2.0, eksik bir değeri tüm sunucular için
  `complete` olarak çözümler ve çözümlenen kayıtlar değerin
  eksik olup olmadığını belirtmez; bu nedenle bu istemci bu denetimi ekleyemez. `url_client.py` değeri reddeder.
- **Tasarım gereği farklı:** Terminaldeki girdi sonu, `cancel`.
  olarak sayılır `EOFError`.
- **Tasarım gereği farklı:** İstemci URL'leri `java.net.URI`ile ayrıştırır; bu
  Python'ın `urlsplit`kullanımından daha katıdır. Ayrıştırılamayan bir URL'yi `URI` iptal eder.
  Ana bilgisayar adını ham yetkiliden okur; bu nedenle ASCII dışı ana bilgisayar adları için de
  Punycode uyarısı gösterilir.
- **DOĞRULANMADI:** Gerçek bir tarayıcı açma `Desktop.browse`ile. Otomatik
  denetimler `--no-browser`kullanır; bu nedenle tarayıcı başlatılmaz.
- **Kapsam dışı:** Java URL modu sunucusu, form modu, Tasks ve diğer
  uzantılar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->