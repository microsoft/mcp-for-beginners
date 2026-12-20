# Modül 02 geçiş kanıtları

Gözlemlenme tarihi: **3 Aralık 2026 (UTC)**. Bu rapor İngilizce
Modül 02 derslerini ve `samples/cimd-dcr-auth`, tüm müfredatı değil.
Geçiş, şu ayrı bağımlılık güncellemesine dayanır:
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Bu, söz konusu çekme isteğini birleştirmez, değiştirmez veya onun yerini almaz.

## Hedef ve kaynak bilgileri

- Protokol: [MCP `2026-07-28`][spec], doğrulama tarihinde gözlemlenen en son resmi kararlı sürüm
  doğrulama tarihinde gözlemlendi.
- Çalışma zamanı: Node.js **26.14.0**, npm **11.21.3**.
- Resmi TypeScript SDK'sı: server/client/core **2.4.0**, Node bağdaştırıcısı
  **2.1.2**, Express bağdaştırıcısı **2.0.2**.
- Inspector: **2.17.0**, resmi sürüm kaynağından şu commit'te derlendi:
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Derlenen CLI'ın `--version` şunu döndürür: `2.17.0`.

Örnek, doğrulanmış SDK bildirimlerini ve aşağıdaki üst kaynakları izler:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([modern sunucu oluşturma fabrikası][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([ilkel kayıt ve kapsam sorgulamaları][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth düzenleme ve veren bağlama][oauth]).

Bunlar kaynak referanslarıdır; kurstaki örneğin kopyalandığı iddiası değildir
bir üst kaynak örneğinden. Kurs testleri özgün entegrasyon kodudur.

## Yerel komut sonuçları

Şu dizinden çalıştırıldığında: `02-Security/samples/cimd-dcr-auth` yukarıdaki çalışma zamanıyla:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Denetim | Gözlemlenen sonuç |
| --- | --- |
| Temiz kilit dosyası kurulumu | Başarılı |
| TypeScript katı derlemesi | Başarılı |
| Yerel testler | Özgün 12 test de dahil olmak üzere 21 başarılı |
| Gerçek Inspector CLI entegrasyonu | 1 başarılı: araçları listele, iki aracı da çağır |
| Önceki yerel npm denetimi | Çıkış kodu 0; bulgu yok |
| Son denetim yenilemesi | DOĞRULANMADI: HTTP 429; doğrudan kayıt defteri TLS hatası |

`test:inspector` şunu gerektirir: `INSPECTOR_CLI` kurulu veya
kaynak kodundan derlenmiş 2.17.0 CLI giriş noktasını belirtmek için. Bu dosyayı test çalıştırıcısıyla aynı Node
yürütülebilir dosyasını kullanarak çalıştırır. Inspector'ı genel olarak kurmaz veya
bir kişinin kaydettiği OAuth kimlik bilgilerini kullanmaz.

Inspector'ın npm yapıtı doğrulanmadı: yapılandırılmış kayıt defteri
denetim hazırlığı sırasında 2.17.0 yapıtını sağlamadı. Buradaki başarılı
çalıştırma, resmi **kaynak derlemesi**, için kanıttır;
şunun `npx` her kayıt defterinde bu sürümü çözdüğünün kanıtı değildir.

Yapılandırılmış kayıt defterine karşı yapılan son öneri yenileme isteği HTTP
`429 Too Many Requests`döndürdü. Şuna yapılan ayrı bir istek `registry.npmjs.org` başarısız oldu
TLS el sıkışmasında; TLS doğrulaması devre dışı bırakılmadı. Daha önceki başarılı
denetim sıfır bulgu döndürmüştü, ancak başarısız yenilemelerin hiçbiri temiz denetim sayılmaz.

## Testlerin kapsadığı konular

Kaynak sunucusu, testlerde ve normal başlangıçta aynı uygulama fabrikasını ve JWT doğrulayıcısını kullanır.
Üretimde kimlik doğrulamayı atlatma yolu yoktur.
Yalıtılmış veren yalnızca `test/` altında bulunur ve her fikstür için yeni imzalama
anahtarları üretir.

- Gerçek HTTP `server/discover`, `tools/list`ve her iki `tools/call`
  işlemi; modern istek meta verileri ve yansıtılmış üstbilgiler.
- `resultType: "complete"`, özel keşif/liste önbelleği ipuçları, desteklenmeyen
  sürüm `-32022`, eski başlatmanın reddedilmesi ve `405` için
  oturum tarzı GET/DELETE işlemleri.
- JWT doğrulaması; eksik ve hatalı yetkilendirme; süre sonu; veren;
  hedef kitle, istemci kimliği, kapsamlar, Host ve Origin davranışı.
- `403 insufficient_scope` çalıştırılmadan önce keşfedilebilir bir kapsam sorgulamasıyla
  `greet` çalışır; `registration-info` doğrulanmış çağıranlar için kullanılabilir olmaya devam eder.
- Resmi SDK ile S256 yetkilendirme kodu değişimi ve kaynak göstergeleri.
  Test vereni, kodu sorgulama değeri, istemci, yönlendirme URI'si
  ve kaynağa bağlar, ardından kaynak sunucusunun kabul ettiği gerçek bir JWT verir.
- RFC 9207 veren kontrolleri değişimden önce yapılır; veren tam olarak karşılaştırılır ve
  başka bir yetkilendirme sunucusu seçilirken kayıt veren anahtarına göre yapılır.
- DCR isteği/yanıt uyumluluğu, CIMD tanımlayıcısının/belge biçimi ve
  hizmet hatalarının kimlik doğrulama başarısı veya geçersiz kullanıcı belirteci yedeği olarak değil, hata olarak
  korunması.

Bu örnek herhangi bir kaynak, istem, abonelik, uygulama durumu tutamacı veya MRTR
etkileşimi sunmaz. Bunların güvenlik gereksinimleri
derslerde açıklanır; uygulanmış test kapsamı olarak sunulmaz.

## Belgeler ve kapsam sınırları

Altı İngilizce güvenlik dersinin tamamı ve örnek README'si hedef
sürümünü ve güncel yetkilendirme/güvenlik kaynaklarını belirtir. Sağlanan referans
bağlantısı düzeltmeleri dahildir. Çeviriler ve çevrilmiş görseller değiştirilmemiştir;
çeviri iş akışı bunları bu İngilizce kaynaklardan yeniden oluşturmalıdır.

Çeviri kaynakları, şu konuma göredir: `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standart kapsamlı Markdown lint denetimi hâlâ **başarısız** olan mevcut biçimlendirme sorunlarını gösteriyor:
özgün yedi belge genelinde, değiştirilmemiş güvenlik taban çizgisindeki 666 bulguya kıyasla 659 bulgu.
Satır uzunluğu hariç tutularak yapılan ayrı karşılaştırmada
278'e kıyasla 272 bulgu var. Geçiş, temiz bir lint
sonucu olduğunu iddia etmez veya depo genelindeki lint kurallarını bastırmaz.

Kapsamlı Markdown bağlantı denetimi, yerel 37 dosya bağlantısının tamamını çözdü ve yeni istek modeli bağlantı hedeflerini kontrol etti.
77 farklı harici URL'nin 75'i başarıyla yanıt verdi.
ISO 27001 sayfası HTTP 403, bağlantı verilen Microsoft
Tech Community API Management makalesi ise HTTP 400 döndürdü; ikisi de
**doğrulanmadı;**, bozuk oldukları teyit edilmedi ve sessizce başarılı sayılmadı.
Ham HTML bağlantıları, kod blokları içindeki URL'ler ve ilgisiz bağlantı hedefleri
bu denetimin kapsamına dahil değildi.

OAuth testleri, döngüsel bir veren kullanarak izin verme ve yönlendirmeleri taklit eder.
Gerçek bir kimlik sağlayıcıda yapılan/tarayıcı testi değildir. Herkese açık HTTPS CIMD
barındırma ve getirme, gerçek kullanıcı izni, sağlayıcı panosu ayarları,
yenileme belirteci politikası, bulut dağıtımı ve üretim SSRF/çıkış trafiği
zorlaması hâlâ **doğrulanmamıştır.**. Bakımı sürdürülen bir yetkilendirme sağlayıcısı kullanın
ve dağıtımdan önce [güncel yetkilendirme][auth] ve [güvenlik yönergelerini][security]
uygulayın.

Bağımlılık denetimi, belirli bir zamandaki paket yöneticisi sonucudur;
güvenlik onayı, GitHub uyarılarının çözüme kavuşturulması veya her
aracın davranışının denetlenmesi anlamına gelmez. Ham uyarı kayıtları ve özel denetim verileri
bu herkese açık rapora dahil değildir.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->