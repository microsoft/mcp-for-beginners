# TypeScript'te durum bilgisi tutmayan çekirdek

Bu ders şu hedefe yöneliktir: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Modern uzlaşmayı, çağrı başına meta verileri, açık tanıtıcıları ve dönüşümlü
yönlendirmeyi öğrenin. HTTP kipini çalıştırmadan önce [dersi ve yalnızca yerel kullanıma yönelik kimlik uyarısını okuyun](../../README.md)
.

## Ön koşullar ve kurulum

Standart kitaplık test çalıştırıcısı için Node.js 26.14.0 ve Python 3.13.17 kullanın.
Bu dizinde:

```powershell
npm ci
npm run build
```

Modüler istemci/sunucu/çekirdek paketleri 2.4.0 sürümüne, Node bağdaştırıcısı
2.1.2 sürümüne, Zod 4.6.7 sürümüne ve TypeScript 6.0.3 sürümüne sabitlenmiştir. Modüler SDK için desteklenen en düşük sürüm
2.0.0'dır; örnek, depoda hedeflenen daha yeni sürümü kullanır.

Şu `cross-spawn` geçersiz kılma, upstream 7.1.1 sürümünün commit'ini sabitler
`f408280b07671b1c24d22c7282259016da80403a`, depo geleneğini izleyerek
yamalanmış Windows süreç başlatma bağımlılığını kullanır. npm, kilit dosyasının arşiv bütünlüğünü doğrular;
TLS doğrulamasını devre dışı bırakmak gerekmez.

## Çalıştırma

```powershell
npm run client
```

İstemci, modern sürüme özel otomatik uzlaşmayla gerçek bir STDIO sunucusunu yoklar.
Keşif bilgilerini, iki araç adını ve şu ifadeyi içeren bir sonucu görmeniz gerekir: `guide`.

HTTP için bu sunucuyu çalışır durumda bırakın:

```powershell
npm start -- --http
```

Başka bir terminalde:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Şunu görmeniz gerekir: `guide` sonuçta. Testler, döndürülen kopyanın oluşturma kopyasından farklı olduğunu doğrular
. Sunucuyu Ctrl+C ile durdurun.

## Doğrulama

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Şu kaynaktan beş testin geçtiğini görmeniz gerekir: `test_protocol.py`, ardından şu kaynaktan bir testin geçtiğini görmeniz gerekir:
paylaşılan `test_transcript.py`ve listelenen iki araç. Testler kendi sunucularını başlatıp durdurur. API'nin kökeni ve kanıtların sınırları
şurada açıklanmıştır: [ders](../../README.md#inspector-and-source-provenance).

## Sunucu neden stdio aktarımını sarmalıyor?

Belirtim, sunucunun **MUST** protokol sürümünü
uygulamadığı bir sürümle yanıtlaması gerektiğini ve `UnsupportedProtocolVersionError` (`-32022`), ayrıca
her isteği bağımsız olarak kabul ettiğini veya reddettiğini
([belirtir. Protokol sürümü uzlaşması](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0'ın `serveStdio` sürümü yalnızca bağlantı açılırken denetlemesine yol açar.
İlk modern istekten sonra, sonraki istekleri denetlemeden iletir.

`server.ts` bu nedenle küçük bir `VersionCheckedStdio` aktarımı
`serveStdio`içinden geçirir. Şunu döndürür: `-32022` desteklenmeyen bir sürüm kullandığını belirten her istek için
sürümü; diğer her şeyi iletir. Paylaşılan dökümdeki
`unsupported-version` adımı bu olmadan başarısız olur. HTTP işleyicisi her
isteği zaten denetlediğinden sarmalayıcıya ihtiyaç duymaz. Ayrıntılar
[TypeScript geçiş kartında](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
yer alıyor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->