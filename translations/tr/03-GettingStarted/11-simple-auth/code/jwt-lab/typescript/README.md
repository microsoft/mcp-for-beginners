# TypeScript'te imzalı JWT taleplerini öğrenin

Bu dersin hedeflediği [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu yerel alıştırma bir JSON Web Token'ı (JWT) sabit bir
öğretim amaçlı gizli anahtar kullanarak imzalar ve doğrular. Bir MCP sunucusu başlatmaz veya OAuth uygulamaz. Gerçek kimlik doğrulama için
gizli anahtarı veya oluşturulan token'ları kullanmayın.

## Neler öğreneceksiniz

Bir JWT'yi imzalayın ve doğrulama sonucunda döndürülen talepleri inceleyin.

## Ön koşullar

Node.js 26.14.0 LTS kullanın ve önce
[kimlik doğrulama dersini](../../../README.md) gözden geçirin. Bu dizinden
kilitlenmiş bağımlılıkları yükleyin:

```sh
npm ci
```

## Kodu çalıştırın

```sh
npm run build
```

```sh
npm start
```

Çıktı, oluşturulan bir token ve kodu çözülmüş talepleri içerir. Veriliş ve sona erme
zamanları değişir. Doğrulama başarısız olursa programın yazdırdığı hatayı kontrol edin; yardım isterken gerçek kimlik bilgilerinizi veya token'larınızı
paylaşmayın.

## Kavramlar

Bir JWT; konu ve sona erme tarihi gibi talepleri taşır. İmzası bu taleplerdeki
değişiklikleri saptamaya yardımcı olur; token imzalamak, OAuth ile oturum açma özelliğini uygulamaz.

## Anladıklarınızı kontrol edin

Bu laboratuvarın sabit gizli anahtarını gerçek kimlik doğrulama için kullanmalı mısınız? Hayır. Bu değer
yalnızca öğretim amaçlıdır.

## Özet

Örnek, ortak bir gizli anahtar kullanarak öğretim amaçlı bir token'ı imzalar ve doğrular.

## Sırada ne var?

Şu çözümü keşfedin: [yerel JWT yetkilendirme çözümü](../../../solution/typescript/README.md),
Bu çözüm, oluşturulmuş bir gizli anahtar kullanır ve yetkilendirme kapsamını denetler.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->