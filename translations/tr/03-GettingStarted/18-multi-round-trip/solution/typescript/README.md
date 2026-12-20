# TypeScript'te çok turlu girdi

Bu ders şu sürümü hedefler [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tür denetimli elicitation yardımcılarını, imzalı durumu, açık kullanıcı girdisini ve yeniden deneme yapmayı
yeni bir kimlikle. Şunu okuyun: [kimlik ve yeniden oynatma sınırları](../../README.md#protect-continuation-state).

## Önkoşullar ve kurulum

Standart kitaplık test çalıştırıcısı için Node.js 26.14.0 ve Python 3.13.17 kullanın.
Bu dizinde:

```powershell
npm ci
npm run build
```

Modüler istemci/sunucu/çekirdek paketleri 2.4.0 sürümüne, Node bağdaştırıcısı ise
2.1.2 sürümüne, Zod 4.6.7 sürümüne ve TypeScript 6.0.3 sürümüne sabitlenmiştir. Modüler SDK'nın desteklediği en düşük sürüm
2.0.0'dır; bu örnekte daha yeni depo hedefi kullanılmıştır.

Bu `cross-spawn` geçersiz kılması, upstream 7.1.1 sürümünün yayın commit'ini sabitler
`f408280b07671b1c24d22c7282259016da80403a`, depo geleneğini izleyerek
Windows'ta süreç başlatma bağımlılığına uygulanan yama için. npm,
kilit dosyasının arşiv bütünlüğünü doğrular; TLS atlatması gerekmez.

## Çalıştırın

```powershell
npm run client
```

Şunu bekleyin: `input_required: original request has ended`yazın `brief` istendiğinde.
İstendiğinde. İçerik dizisi şunları içerir: `complete:` içerir `brief note about MCP`.
Şununla tekrarlayın `decline` veya `cancel`; not içermeyen bir hata sonucu bekleyin.

HTTP için bu sunucuyu çalışır durumda bırakın:

```powershell
npm start -- --http
```

Başka bir terminalde:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Etkileşim aynıdır. Sunucuyu Ctrl+C ile durdurun.

## Doğrulayın

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Beş testin geçtiğini ve `preview_note` aracını bekleyin. Testler kendi sunucularını başlatıp durdurur.
Inspector keşif kontrollerini yapar; SDK istemci testleri
tam gidiş-dönüşü çalıştırır. Bkz. [API kaynakları ve kanıtlar](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->