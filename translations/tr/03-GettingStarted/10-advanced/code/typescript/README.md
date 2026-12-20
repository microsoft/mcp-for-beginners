# Düşük düzeyli araç işleyicileri

Bu ders şu belirtimi hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Türlenmiş bir araç kayıt defteri ve düşük düzeyli istek işleyicileriyle yerel bir sunucu çalıştırın.

## Öğrenecekleriniz

Araçları listeleyin ve bir işleyiciyi çağırmadan önce bağımsız değişkenlerini doğrulayın.

## Ön koşullar

Node.js 26.14.0 LTS ve modüler SDK 2.4.0 kullanın. Bu örnek, türlenmiş bir
araç kayıt defteri tutar ve şu öğeler için düşük düzeyli dize yöntemi işleyicileri kurar: `tools/list`
ve `tools/call` aracılığıyla `McpServer.server`. Zod, çalıştırılmadan önce bağımsız değişkenleri doğrular
geri çağırmalar; SDK ise modern istek ve yanıt kapsayıcısını ekler.
Önce [gelişmiş sunucu dersini](../../README.md) inceleyin.

## Yükleyin, derleyin ve çalıştırın

Bu dizinde:

```sh
npm ci
npm run build
npm start
```

Sunucu, başlangıç tanılamalarını stderr'e yazar ve JSON-RPC isteklerini
stdin üzerinden bekler. stdout'un sessiz kalması bir hata değildir. Sunucuyu **Ctrl+C**.

## Test etme

```sh
npm test
```

Test, örneği derler, aritmetik geri çağırmaları ve JSON şemalarını denetler
ve her iki aracı da resmi SDK istemcisi üzerinden çağırır; istemci şu sürüme sabitlenmiştir: `2026-07-28`.

Inspector 2.18.0 ile:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Liste şunları içerir: `add` ve `subtract`, her biri sayısal bir `a` ve `b`.
Çağrı, geri çağırmanın yanıtını içeren bir metin sonucu döndürür `3`.
Araç sonucu, sağlanan bağımsız değişkenleri de içerir; örneği denerken hassas olmayan
değerler kullanın.

Şunu kullanın: `--tool-name add2` bilinmeyen bir aracı denemek için veya `--tool-arg a=1 c=2`
zorunlu olanı atlamak için `b`. Inspector, bilinmeyen adları dağıtımdan önce reddedebilir;
doğrudan bir çağrı sunucunun `isError: true` sonucuna ulaşır. Geçersiz bağımsız değişkenler, başarılı bir
aritmetik sonucu yerine Zod tanılamasını içeren bir araç hatası döndürür.
Aritmetik sonucu döndürülmez.

Şuraya bakın: [paylaşılan protokol paketi](../../../tests/javascript/README.md) şunlar için:
ham kablo biçimi denetimleri ve kayıt defterinde sabitlenmiş sürüm bulunmadığında resmi kaynaklı Inspector yedeği.
Kayıt defteri sabitlenmiş sürümü içermiyorsa bu yedek kullanılabilir.

## Sorun giderme

Bir komut derlenmiş bir dosyayı veya paketi bulamıyorsa, yeniden denemeden önce `npm ci` ve
`npm run build` komutlarını bu dizinde çalıştırın.

## Anladığınızı kontrol edin

Bir çağıran zorunlu bir bağımsız değişkeni atlarsa ne olur? Doğrulayıcı bir
aritmetik sonucu döndürmek yerine araç hatası bildirir.

## Özet

Kayıt defteri araçları tanımlar ve dağıtımdan önce bağımsız değişkenlerini doğrular.

## Sırada ne var?

Şuraya dönün: [gelişmiş sunucu dersi](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->