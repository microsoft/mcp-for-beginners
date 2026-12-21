# Yerel JWT yetkilendirmesi

Bu dersin hedeflediği sürüm: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

İmzalı bir eğitim belirtecini ve kapsamını denetleyen yerel bir sunucu çalıştırın.

## Öğrenecekleriniz

Bir belirteç oluşturun, korumalı bir aracı çağırın ve reddedilen bir kapsamı inceleyin.

## Ön koşullar

Node.js 26.14.0 LTS kullanın. Bu yerel HS256 alıştırması, belirteç doğrulamayı ve
kapsam denetimlerini öğretir; üretim OAuth'u değildir. Bunu herkese açık hâle getirmeyin veya
eğitim belirteçlerini yeniden kullanmayın.
Önce [kimlik doğrulama dersini](../../README.md) gözden geçirin.

## Kurulum ve çalıştırma

Bu dizinde bağımlılıkları yükleyin ve derleyin:

```sh
npm ci
npm run build
```

PowerShell'de bir imzalama gizli anahtarı, ardından kısa ömürlü bir belirteç oluşturun:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Oluşturucu, belirteci yok sayılan `.env.token` dosyasında saklar;
ekrana yazdırmadan veya değiştirmeden `.env`. Başka bir belirteç oluşturmak, `.env.token`.
Belirteci paylaşmayın veya dosyayı depoya eklemeyin. İşletim sisteminizin izinlerini kullanarak dosyaya erişimi kısıtlayın.
Belirtecin süresi bir saat sonra dolar.
POSIX sistemlerinde oluşturucu, mevcut bir dosyayı değiştirirken de yazma işleminden önce yalnızca sahibine izin veren izinleri ayarlar.
Windows'ta dosyanın ACL'sini kendiniz yapılandırın; POSIX izin bitleri Windows ACL koruması sağlamaz.
ikinci bir
Bu dizindeki başka bir terminalde `npm run client`çalıştırın. İstemci
bu belirteci okur ve sabit olarak `2026-07-28`;
sunucu her istekte HS256'yı, sona erme zamanını, düzenleyeni, hedef kitleyi, kullanıcıyı ve `User.Read` kapsamı
doğrular. Sunucuyu yeniden başlatırken aynı `JWT_SECRET` değerini ayarlayın.

Sunucu şu adrese bağlanır: `127.0.0.1:8000/mcp`, güvenilmeyen Host/ve Origin değerlerini reddeder
ve oturum taşıma mekanizmalarının durumunu tutmaz. `process-files` dosya listesini
gizli oturum başına durum saklamak yerine açıkça alır. İstemci
şunu bildirir: `Files processed: 3`örnek, sağlanan adları sayar; bu dosyaları
okumaz. İçinde `src/server.ts`gerekli kapsamı `User.Read`
olarak değiştirin `User.Write`, bir `403`gözlemlemek için yeniden derleyip başlatın. İşiniz bittiğinde özgün
kapsamı geri yükleyin ve yeniden derleyin.

## Kavramlar

Bir JSON Web Belirteci (JWT) düzenleyeni ve hedef kitlesi gibi talepler içerir.
HS256, belirteci paylaşılan bir gizli anahtarla imzalar; kapsam bir izni belirtir.
Bu yerel alıştırma bir OAuth yetkilendirme sunucusu değildir.

## Sorun giderme

İstemci veya belirteç denetleme betiği `Run npm run generate first`,
hatasını bildirirse, `npm run generate` oluşturmak için bu dizinde `.env.token`çalıştırın ve yeniden deneyin.

İstemci `401`yanıtını alırsa, çalışan sunucunun kullandığı aynı `JWT_SECRET`
ile yeni bir belirteç oluşturun. Bağlantı
reddediliyorsa sunucunun çalıştığını kontrol edin.

## Regresyon testlerini çalıştırın

Belirteç oluşturma ve belirteç dosyasıyla ilgili `npm test` regresyon testlerini çalıştırmak için bu dizinde
çalıştırın. Paylaşılan JavaScript doğrulama paketi de bu testleri çalıştırır.
POSIX izin testi Windows'ta atlanır ve Windows ACL'lerini doğrulamaz.

## Anladıklarınızı sınayın

Tek başına geçerli bir imza erişim izni verir mi? Hayır. Bu sunucu ayrıca
belirtecin taleplerini ve gerekli kapsamı da denetler.

## Özet

Sunucu, belirtecin imzasını, taleplerini ve gerekli kapsamı denetler.

## Sırada ne var?

Devam edin: [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->