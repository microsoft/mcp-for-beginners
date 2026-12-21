# JavaScript uygulamalı sunucusu

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Node.js `26.14.0`, `@modelcontextprotocol/server` ve test istemcisi `2.4.0`,
ile Zod `4.6.7`kullanın. Bu,
[uygulamalı gerçekleştirme dersindeki](../../README.md)seçeneklerden biridir ve kurulum ile indirmeler hariç 60–120
dakika sürmesi beklenir. Temel JavaScript ve MCP araçlarını bilmeniz gerekir.
Sunucuyu çalıştıracak, bir aracı ve kaynağı deneyecek ve hangi
yanıtların simüle edildiğini belirleyeceksiniz.
SDK, sunucuyu oluşturmak için kullanılan kütüphanedir. Kaynak şablonu,
değişken bir bölüm içeren adresleri tanımlar; şema doğrulaması, araç argümanlarının
beklenen yapıda olup olmadığını denetler. İzleme olayı, programın
neler olduğunu kaydetmek için ürettiği bir mesajdır.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) bir tamamlama aracı, şablonlanmış bir
`search://{query}` kaynak, şema doğrulaması ve yerel izleme olaylarını gösterir.
Model tanımlayıcısı `demo-model`değeridir: yanıtlar, belirteç sayıları ve gecikmeler
simüle edilir. Hiçbir yapay zekâ veya arama sağlayıcısına bağlanılmaz ve bu, akışlı
üretim örneği değildir. Belirteçler, bir modelin kullandığı metin parçalarıdır; bu örnekteki
belirteç sayıları model kullanımının ölçümleri değil, simülasyondur.

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
npm ci
npm start
```

Sunucu, standart giriş/çıkış üzerinden istemci bekler (stdio). Buraya
kabuk komutları yazmayın. Günlükler standart hataya (stderr)gönderilir; standart çıkış
(stdout) MCP mesajları için ayrılmıştır.
Sunucuyu durdurmak için Ctrl+C tuşlarına basın. Inspector olmadan denemek için sunucuyu durdurun
ve aşağıdaki ortak test paketini çalıştırın; paket kendi sunucusunu başlatır.

Uygulama, SDK'nin `registerTool` ve `registerResource`
yöntemlerini kullanır. `serveStdio` güncel protokolü kullanarak iletişimi başlatır ve
eski bağlantı açılışlarını reddeder. Yalnızca desteklenen sürümlerin listelenmesi,
mesajların nasıl gönderileceğini belirlemez.

## Ortak protokol testlerini çalıştırın

Test paketi hem bu sunucuyu hem de derlenmiş TypeScript sürümünü başlatır:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Keşif, bir istemcinin sunucunun neleri desteklediğini öğrenmesini sağlar. Dört test
gerçek keşfi, tamamlama aracını, geçersiz model
girdisini, kaynak şablonlarını ve okumalarını, tutarlı araç listelemesini, istek ve
önbellek meta verilerini, desteklenmeyen sürümleri ve eski el sıkışmalarının bulunmadığını sınar. Önbellek
meta verileri, bir sonucun saklanıp yeniden kullanılıp kullanılamayacağını açıklar.
Bu testler sahte bir protokol değil, gerçek resmî SDK'yi ve ham stdio mesajlarını kullanır.
Dört testin de geçmesi ve hiçbirinin başarısız olmaması beklenir. `npm ci` başarısız olursa Node'un
sürümünü ve paket kayıt sistemi bağlantısını kontrol edin. Test paketi
TypeScript derlemesini bulamazsa aşağıdaki komutu çalıştırmadan önce kurulum ve derleme adımlarını tekrarlayın: `npm test`.

## Sunucuyu inceleyin

Önce [Inspector CLI kurulumunu](../../README.md#inspector-cli-setup) izleyin.
Bu dizinden:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Aksi takdirde, tek seferlik Inspector komutları varsayılan olarak eski protokol dönemini kullanır.
Bu örnekte uzak dinleyici veya OAuth uygulaması yoktur. OAuth,
hizmetlere erişim yetkisi vermek için kullanılan bir çerçevedir; burada güven sınırı,
sunucuyu başlatan yerel süreçtir.

## Kontrol edin ve devam edin

Şu `completion` kaydını şu dosyada bulun: [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Bir modele başvurmadan ne
döndürür?

Sunucu araç girdilerini doğrular ve bir kaynak şablonu sağlar; hem
tamamlama hem de arama yanıtları simüle edilir. Şu
[ders alıştırmasına](../../README.md#exercise) dönün veya şunu deneyin:
[sayfalama](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->