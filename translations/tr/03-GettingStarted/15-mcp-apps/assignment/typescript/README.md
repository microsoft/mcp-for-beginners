# Taş-kâğıt-makas uygulaması ödevi

Bu ders şu belirtim sürümünü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu, başka bir projenin üzerine kopyalanacak bir dosya kümesi değil, stdio için bir başlangıç projesidir.

## Neler öğreneceksiniz

MCP Uygulamasında bir araç sonucunun sunumunu genişletin.

## Ön koşullar

Şu dersi gözden geçirin: [MCP Uygulamaları dersi](../../README.md) ve Node.js 26.14.0 LTS kullanın
tam bir depo klonuyla.

## Derleyin ve çalıştırın

Bu dizinden:

```sh
cd my-app
npm ci
npm run build
```

Şuradan `my-app`, sunucuyu başlatması için MCP Uygulamalarını destekleyen modern bir ana bilgisayar yapılandırın
ile `node --import tsx main.ts`, ya da Inspector'ı kullanarak sunucuyu başlatıp çağırın:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Sonuç; kazanma, kaybetme veya berabere kalma durumunu bildirir; sunucunun seçimi rastgeledir.
Ana bilgisayar veya Inspector, sunucuyu standart girdi ve çıktı üzerinden başlatır
(stdio), bu nedenle bu bağlantı için ayrı bir `npm start` çalıştırmayın.

## Uygulamayı genişletin

Şu `play-rps` araç, birlikte gelen `ui://get-time/mcp-app.html` kaynağa bağlantı verir.
Sonuç sunumunu şurada genişletin: `src/mcp-app.ts`, ardından yeniden derleyin. Şunu kullanın:
[tam HTTP örneği](../../code/typescript/README.md) şu öğeyi bağlamak için:
masaüstü stdio ana bilgisayarını yapılandırmak yerine birlikte sunulan tarayıcı ana bilgisayarını kullanın.

## Sorun giderme

Kullanıcı arayüzü kaynağı yüklenemezse, HTML'sini oluşturmak için `my-app` konumundan yeniden derleyin.
Inspector kayıt defterinizden yüklenemezse şu sayfaya bakın:
[kaynak kodundan derleme alternatifi](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Anladığınızı kontrol edin

Bu stdio başlangıç projesi tarayıcı ana bilgisayarını içeriyor mu? Hayır. Tarayıcıda test etmek için bağlantısı verilen HTTP
örneğini ve onun ana bilgisayarını kullanın.

## Özet

Ana bilgisayar, şu öğeye bağlı bir uygulama kaynağını görüntüler: `play-rps` araç.

## Sırada ne var

Değişikliklerinizi şununla karşılaştırın: [tam HTTP örneği](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->