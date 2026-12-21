# TypeScript ile pratik sunucu

Bu ders şunları hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Node.js kullanın `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, ve Zod
`4.6.7`. Bu,
[pratik uygulama dersi](../../README.md), kurulum ve indirmeler hariç tahmini süre 60–120
dakikadır. Temel TypeScript ve MCP araçlarını bilin.
Sunucuyu oluşturup çalıştıracak, tür güvenli aracını ve kaynağını kullanacak ve
hangi yanıtların simüle edildiğini belirleyeceksiniz.
SDK, sunucuyu oluşturmak için kullanılan kütüphanedir. Kaynak şablonu,
değişken bir bölüm içeren adresleri tanımlar; doğrulama ise araç bağımsız değişkenlerinin türlerini denetler.
İzleme olayları, programın neler olduğunu kaydetmek için gönderdiği iletilerdir.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) tür belirtilmiş araç kaydını, doğrulamayı,
izleme olaylarını ve `test://{query}` kaynak şablonunu gösterir. Onun `demo-model`
tamamlama ve arama sonuçları simüle edilmiştir; sağlayıcı kimlik bilgileri
gerekmez. Tamamlama seçenekleri gerçek bir akış veya model
üretimi uygulaması değildir.

## Yükleme, derleme ve çalıştırma

Bu dizinden:

```powershell
npm ci
npm run build
npm start
```

Sunucu, bir istemciyle standart giriş/çıkış üzerinden iletişim kurmayı bekler (stdio).
`serveStdio` geçerli protokolü başlatmak ve eski bağlantı
açılışlarını reddetmek için kullanır. Günlükler standart hataya (stderr)yazılır; standart çıktıya (stdout),
değil; standart çıktı protokol iletilerini taşır.
Durdurmak için Ctrl+C tuşlarına basın. Inspector olmadan denemek için sunucuyu durdurup
aşağıdaki ortak testleri çalıştırın; testler kendi sunucularını başlatır.

## Her iki Node uygulamasını da test edin

Ortak test paketi şurada bulunur:
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
İstemci bağımlılığını da yükleyin:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Keşif, istemcinin sunucunun neleri desteklediğini öğrenmesini sağlar. Dört denetim
her iki sunucuyu başlatır; keşif, araç ve kaynak işlemlerini, geçersiz modelleri
ve desteklenmeyen sürümleri kapsar. Ayrıca
sonuç ve önbellek meta verilerini inceler: önbellek meta verileri, bir sonucun
saklanıp yeniden kullanılabileceğini belirtir.
Dört testin geçmesini ve hiç hata olmamasını bekleyin. Bir bağımlılık eksikse,
şunun `npm ci` her iki dizinde de başarıyla çalıştığını kontrol edin. Derleme eksikse yeniden çalıştırın
`npm run build` bu dizinde.

## Derlenmiş sunucuyu inceleyin

Önce [Inspector CLI kurulum](../../README.md#inspector-cli-setup) adımını tamamlayın:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Örnekte HTTP dinleyicisi veya OAuth uygulaması yoktur. OAuth, hizmetlere
erişim izni vermeye yönelik bir çerçevedir. Bu alt süreç aktarımını
kimlik doğrulaması olmayan bir uzak hizmet olarak sunmayın.

## Kontrol edin ve devam edin

Tür belirtilmiş `completion` kaydını şurada bulun: [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Bir modelle iletişim kurmadan ne döndürür?

Sunucu, tür belirtilmiş araç kaydı kullanır ve girdileri doğrular. Tamamlama
ve kaynak sonuçları simüle edilir; herhangi bir sağlayıcıyla iletişim kurulmaz. Şuraya dönün:
[ders alıştırması](../../README.md#exercise) ya da deneyin
[sayfalandırma](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->