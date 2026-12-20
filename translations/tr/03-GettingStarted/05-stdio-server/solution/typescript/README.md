# TypeScript stdio sunucusu

Bu dersin hedeflediği [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Standart girdi ve çıktı üzerinden iletişim kuran yerel bir MCP sunucusu çalıştırın.
Ana makine, sunucuyu bir alt süreç olarak başlatır ve yapılandırılmış JSON-RPC
isteklerini ve yanıtlarını bu akışlar üzerinden değiş tokuş eder.

## Öğrenecekleriniz

stdio aktarımını kullanarak araçları keşfedin ve çağırın.

## Ön koşullar

Node.js 26.14.0 LTS ve modüler SDK 2.4.0 kullanın.
Bu örnek, [stdio dersi](../../README.md).

## Kurulum ve çalıştırma

Bu dizinden:

```sh
npm ci
npm run build
npm run inspector
```

Inspector'da modern protokol çağını seçin. Yalnızca CLI ile kontrol etmek için:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Araç listesinde şunlar bulunur `add`, `multiply`, `get_greeting`, ve `get_server_info`.
Örneğin, `add` için `a` değeri `2` ve `b` değeri `3` döndürür
`2 + 3 = 5`.

Paket kayıt defteriniz Inspector 2.18.0'ı bulamazsa,
[kaynak koddan derleme talimatlarını](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
yalnızca CLI kullanımı için bir alternatif olarak kullanın.

Çağırın `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, ve `get_server_info()`.
`serveStdio(createServer)` keşfi ve modern istek zarflarını yönetir
(her isteğe eşlik eden bilgiler). SDK, wire `resultType`
yanıtların eksiksizliğini ve yeniden kullanımını açıklamak için alanlar ekler; çağıranlar
bir MCP oturumu başlatmaz. Başlangıç tanılama iletileri stdout'a değil, stderr'e gider.

`npm start` JSON-RPC girdisini bekler ve bir HTTP bağlantı noktası açmaz. Bir ana makine
genellikle bu süreci kendisi başlatır. Şunları destekleyen bir ana makine kullanın: `2026-07-28`
keşif; SDK'nın varsayılanını varsaymak yerine o sürümü sabitleyin.

## Sorun giderme

Inspector sunucuyu başlatamıyorsa, `npm ci` ve `npm run build`
yeniden denemeden önce bu dizinde tamamlandıklarını kontrol edin.

## Anladığınızı kontrol edin

bir HTTP bağlantı noktası `npm start` açar mı? Hayır. Sunucu stdio iletilerini bekler.

## Özet

Bir MCP ana makinesi sunucuyu alt süreç olarak başlatır ve stdio üzerinden ileti alışverişi yapar.

## Sırada ne var?

Şununla devam edin: [Akış Yapılabilir HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->