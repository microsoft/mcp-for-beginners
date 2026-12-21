# CIMD yetkilendirme örneği

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**İsteğe bağlı ileri düzey laboratuvar. Tahmini süre::** 60–120 dakika; kurulum,
indirmeler, sağlayıcı yapılandırması ve bulut kaynaklarının sağlanması hariç. Önce
[güvenlik dersini](../../README.md), [basit kimlik doğrulama](../../../03-GettingStarted/11-simple-auth/README.md),
ve [OAuth dersini](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) tamamlayın.
Bu laboratuvar, uyumlu bir harici yetkilendirme sağlayıcısı ve herkese açık bir
HTTPS uç noktası gerektirir; yerel testler gerektirmez.
İleri düzey [terimler](../../README.md#terms-for-the-advanced-references)
JWT, PKCE ve ilgili yetkilendirme kavramlarını tanımlar.

Bu TypeScript örneği, bir OAuth istemcisinin korumalı bir MCP sunucusuna
erişmeden önce kimlik edinmesinin iki yolunu karşılaştırır:

- **İstemci Kimliği Meta Veri Belgeleri (CIMD)** kararlı bir HTTPS URL'sini
  `client_id`olarak kullanır. İstemciler ve
  önceden bir ilişkisi bulunmayan yetkilendirme sunucuları için tercih edilen yöntem budur.
- **Dinamik İstemci Kaydı (DCR)** yetkilendirme sunucusundan
  çalışma anında opak bir istemci kimliği oluşturmasını ister. MCP, DCR'yi yalnızca `2026-07-28` geriye dönük
  uyumluluk için korur.

Örnek, kararlı MCP TypeScript SDK v2'yi ve durum bilgisi tutmayan
MCP `2026-07-28` istek modelini kullanır. Auth0 gibi harici bir OAuth 2.1/OpenID
Connect yetkilendirme sunucusu için tasarlanmıştır. MCP sunucusu bir kaynak
sunucusudur: erişim belirteçlerini doğrular ancak kullanıcıların kimliğini doğrulamaz veya
belirteç oluşturmaz.

**Hedef:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript sunucusu/istemcisi/çekirdeği **2.4.0**, Node bağdaştırıcısı **2.1.2**, ve Express
bağdaştırıcısı **2.0.2**. Sunucu eski trafiği reddeder; test istemcileri otomatik eski sürüme geri dönüşü etkinleştirmek yerine
sürümü sabitler. Şunları izleyin:
[yetkilendirme gereksinimleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve [güvenlik en iyi uygulamaları](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Öğrenme Hedefleri

Bu örneği tamamlayarak şunları yapabileceksiniz:

- Yeni MCP istemcileri için CIMD'nin neden DCR'ye tercih edildiğini açıklamak.
- Herkese açık bir yerel istemci için geçerli bir CIMD belgesi yayımlamak.
- Bir MCP kaynak sunucusunu OAuth keşfi ve JWT doğrulaması için yapılandırmak.
- Aynı MCP sunucusu ve yetkilendirme sunucusuyla CIMD ve DCR'yi denemek.
- Bir MCP aracı içinde OAuth kapsamı uygulamak.
- İstemciye, kaynak sunucusuna ve yetkilendirme sunucusuna ait sorumlulukları
  belirlemek.

## Mimari

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Yetkilendirme sunucusu, kayıt yöntemini seçer ve doğrular.
MCP sunucusu yalnızca doğrulanmış sonucu görür: `client_id` talep. Yol içeren bir HTTPS URL'si
CIMD tanımlayıcı biçimine sahiptir; bu, sağlayıcının bir meta veri belgesini
doğruladığını kanıtlamaz. Opak bir kimlik DCR'yi kanıtlamak için yeterli değildir; önceden
kaydedilmiş bir istemci de opak bir kimlik kullanabilir. İsteğe bağlı
`DCR_CLIENT_ID_PREFIX` ayar, sağlayıcıya özgü bir demo ipucu sağlar.

## Kayıt Önceliği

Tüm mekanizmaları destekleyen MCP istemcileri şu sırayı izlemelidir:

1. Önceden kaydedilmiş istemci bilgileri zaten mevcutsa bunları kullanın.
2. Yetkilendirme sunucusu duyuruyorsa CIMD'yi kullanın:
   `client_id_metadata_document_supported: true`.
3. Sunucu bir
   `registration_endpoint`.
4. duyuruyorsa yalnızca yedek seçenek olarak DCR'yi kullanın.
   Yukarıdakilerin hiçbiri mevcut değilse kullanıcıdan önceden kaydedilmiş istemci bilgilerini

## isteyin.

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Proje Düzeni

- Node.js **26.14.0 LTS** veya üzeri. Betikler `--env-file` ve `--import`.
- Bir OAuth 2.1/OpenID Connect yetkilendirme sunucusu; şunları desteklemelidir:
  - S256 PKCE ile yetkilendirme kodu akışı.
  - OAuth Korumalı Kaynak Meta Verileri ve Kaynak Göstergeleri.
  - JWT erişim belirteçleri ve bir JWKS uç noktası.
  - CIMD; eski yedek seçeneği karşılaştırmak istiyorsanız DCR de.
- MCP Inspector **2.18.0** veya açıkça modern başka bir MCP `2026-07-28` istemcisi.
- CIMD belgesi için herkese açık bir HTTPS URL'si. Geliştirme tüneli laboratuvar
  için uygundur; üretimde kararlı bir etki alanı kullanın.

## Kurulum ve Test

Depo kök dizininden örnek dizinine geçin:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell'de bunun yerine `cd 02-Security\samples\cimd-dcr-auth` kullanın. Ardından çalıştırın:

```bash
npm ci
npm run build
npm test
```

Testlerde geçici yerel imzalama anahtarları, geri döngü test veren kurumu ve
tarafından kullanılan aynı HTTP uygulaması ile JWT doğrulayıcısı kullanılır: `npm start`. Bir
yetkilendirme sunucusu hesabı gerekmez. Başarılı bir çalıştırma, başarısız test olmadan tamamlanır.
Testler şunları kapsar:

- CIMD belgesi biçimi ve URL kısıtlamaları.
- URL ve opak istemci kimliklerinin doğru sınıflandırılması.
- DCR istek ve yanıt işlemleri.
- Güvenli olmayan, geri döngü dışı DCR uç noktalarının reddedilmesi.
- JWT imzası, veren, hedef kitle, sona erme, istemci kimliği ve kapsam doğrulaması.
- Gerçek HTTP üzerinden keşif ve her iki araç; el sıkışma veya oturum başlığı olmadan.
- `resultType`, özel önbellek ipuçları, gerekli HTTP başlıkları ve `-32022` hatalar.
- Ana bilgisayar/Origin denetimleri, Bearer ayrıştırma, belirteç reddi ve HTTP `403` kapsam yükseltmesi.
- RFC 8707 ile S256 yetkilendirme kodu değişimi `resource` ve veren anahtarlı
  resmî SDK istemcisini kullanan kimlik bilgileri. Fikstür kullanıcı onayını taklit eder;
  etkileşimli bir tarayıcı veya gerçek sağlayıcı oturum açma testi değildir.
- Kod değişimi öncesinde RFC 9207 denetimleri; buna mevcut bir `iss` duyurusu olmaması
  ve destek duyurulduğunda eksik bir `iss` dahildir.
- Farklı bir yetkilendirme sunucusu seçildikten sonra yeni kayıt.

Fikstür, herkese açık bir CIMD URL'sini getirmez veya üretim düzeyinde bir
yetkilendirme sunucusu uygulamaz. Herkese açık HTTPS belge barındırma ve sağlayıcınızın onay,
CIMD doğrulaması, yenileme belirteci ilkesi ve kontrol paneli yapılandırması yine de
elle doğrulanmalıdır.

### Inspector entegrasyonu

Şunu ayarlayın: `INSPECTOR_CLI` kurulu veya kaynaktan derlenmiş bir Inspector'ın mutlak yoluna
2.18.0 CLI giriş noktası, ardından çalıştırın:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Bu işlem yalıtılmış geri döngü hizmetlerini başlatır, gerçek Inspector'ı
`--transport http --protocol-era modern --connect-timeout 15000`ile çalıştırır,
araçları listeler, doğrulanmış bir test JWT'siyle her iki aracı çağırır ve tüm işlemleri kapatır.
Kaydedilmiş OAuth durumunuzu kullanmaz.

## Yetkilendirme Sunucusunu Yapılandırma

Denetim adları sağlayıcıya göre değişir. Şu özellikleri yapılandırın:

1. Tanımlayıcısı MCP'nizin
   URL'siyle ve `/mcp`dahil olmak üzere tam olarak eşleşen bir API veya kaynak sunucusu oluşturun; örneğin `http://127.0.0.1:3001/mcp`.
2. RS256 erişim belirteçleri kullanın ve bir `client_id` veya `azp` talebi ekleyin.
3. Şunu ekleyin: `tool:greet` izin veya kapsam.
4. Herkese açık yerel istemciler için S256 PKCE ile yetkilendirme kodu akışını etkinleştirin.
5. İstemci Kimliği Meta Veri Belgelerini etkinleştirin.
6. Yalnızca karşılaştırma için Dinamik İstemci Kaydını etkinleştirin.
7. Yetkilendirme sunucusu meta verilerinin şunları duyurduğundan emin olun:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCR etkinleştirildiğinde
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` yanıtlar
     RFC 9207 içerdiğinde `iss`

### Auth0 Örneği

Auth0 için İstemci Kimliği Meta Veri Belgesi Kaydını, OIDC Dinamik
Uygulama Kaydını ve Kaynak Parametresi uyumluluğunu etkinleştirin. Tanımlayıcısı tam MCP URL'si olan bir API oluşturun ve
iznini ekleyin. `tool:greet` Test kullanıcısının ve üçüncü taraf istemcilerin bu izni istemesine izin verin.
Sağlayıcı kontrol panelleri ve özellik kullanılabilirliği zaman içinde değişir. Bu ayarları

bu laboratuvar dışında kullanmadan önce sağlayıcı belgelerini kontrol edin.
Örneği Yapılandırma

## Şunu oluşturun:

örnekten `.env` :

```powershell
Copy-Item .env.example .env
```

bash ile uyumlu kabuklarda:

```bash
cp .env.example .env
```

Şu değerleri ayarlayın:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Önemli ayrıntılar:

- `AUTHORIZATION_SERVER_ISSUER` şununla tam olarak eşleşmelidir: `issuer` keşfedilen
  yetkilendirme sunucusu meta verilerinde; sondaki eğik çizgi de buna dahildir.
- `MCP_SERVER_URL` erişim belirteci hedef kitlesiyle eşleşmelidir.
- `CLIENT_METADATA_URL` HTTPS kullanmalı, kök olmayan bir yol içermeli ve
  meta veri yolunu sunan herkese açık URL olmalıdır. Sorgu dizeleri ve parçalar
  reddedilir; böylece yol ve `client_id` aynı kalır.
- `OAUTH_REDIRECT_URIS` virgülle ayrılmış bir izin verilenler listesidir. Varsayılan değer MCP
  Inspector geri döngü geri çağırmasıdır.
- `DCR_CLIENT_ID_PREFIX` isteğe bağlıdır ve sağlayıcıya özeldir. Şu durumda boş bırakın:
  sağlayıcınızın güvenilir bir DCR öneki yoksa.

## CIMD Belgesini Yayımlama

Herkese açık HTTPS kaynağını şuraya yönlendiren bir tünel başlatın: `127.0.0.1:3001`.
Şunu ayarlayın: `CLIENT_METADATA_URL` bu kaynak ile `/client-metadata.json`birleştirilmiş değere, ardından çalıştırın:

```bash
npm run build
npm start
```

Her iki keşif belgesini de doğrulayın:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Sağlık uç noktası şunu döndürür: `{"status":"ok"}`; meta veri uç noktaları ise
JSON döndürür. İstemci meta verilerindeki `client_id` ve korumalı kaynak meta verilerindeki kaynak tanımlayıcısının
yapılandırılmış URL'lerinizle eşleştiğini kontrol edin.

Herkese açık HTTPS meta veri URL'sinin döndürdüğü `client_id` değer, bayt düzeyinde bu URL ile
özdeş olmalıdır. Yetkilendirme sunucusu, belirteç vermeden önce belgeyi ve
yönlendirme URI'sini doğrulamalıdır.

> [!NOTE]
> Laboratuvarı küçük tutmak için örnek, istemci belgesini ve MCP kaynak sunucusunu tek bir işlemde barındırır.
> Üretimde MCP istemcisi kendi CIMD belgesinin sahibidir ve belgeyi kaynak sunucusundan
> bağımsız olarak barındırır.

## CIMD ve DCR'yi Karşılaştırma

MCP Inspector'ı başlatın:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP kullanın ve şuraya bağlanın: `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0'ı **modern** protokol modunda kullanın; otomatik
eski sürüme geri dönüşü seçmeyin. Kayıt defteri henüz 2.18.0'ı yayımlamadıysa, eski bir Inspector yerine
[resmî sürüm kaynağını](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
kullanın.

### CIMD (Tercih edilen)

1. Herkese açık `CLIENT_METADATA_URL` değerini OAuth İstemci Kimliği olarak girin.
2. Şunu isteyin: `tool:greet` ve sağlayıcınızın gerektirdiği tüm kimlik kapsamları.
3. Oturum açma ve onay işlemlerini tamamlayın.
4. Şunu çağırın: `registration-info`. Şunu bildirir: `mechanism: "cimd"`.
5. Şunu çağırın: `greet` şununla: `{"name":"Ada"}`ile `tool:greet`, metin sonucu şöyledir:
   `Hello, Ada.` Bu kapsam olmadan sunucu isteğe meydan okur.

### DCR (Uyumluluk Yedek Seçeneği)

1. Inspector'ın kaydedilmiş OAuth durumunu temizleyin.
2. Inspector'ın duyurulan
   `registration_endpoint`.
3. değerini kullanabilmesi için OAuth İstemci Kimliğini boş bırakın.
4. Oturum açma ve onay işlemlerini tamamlayın. `registration-info`.
5. Şunu çağırın: `DCR_CLIENT_ID_PREFIX` Şu değer
   sağlayıcının oluşturduğu kimliklerle eşleşiyorsa araç `mechanism: "dcr"`bildirir; aksi durumda doğru biçimde şunu bildirir:
   `opaque-client-id`.

Kayıt isteğini doğrudan da gösterebilirsiniz:

```bash
npm run build
npm run register:dcr
```

Yardımcı, döndürülen istemci kimliğini yazdırır ancak istemci sırrını hiçbir zaman yazdırmaz.
Döndürülen sırları hassas kabul edin ve uygun bir sır deposunda saklayın.

## Sorun Giderme

- **Eksik ortam değişkeni:** Şunu kontrol edin: `.env` şununla `.env.example` ve
  sunucuyu yeniden başlatın. Yardım isterken belirteçleri veya sırları paylaşmayın.
- **Veren veya hedef kitle uyuşmazlığı:** Yapılandırılmış vereni,
  sondaki eğik çizgi de dahil olmak üzere, sağlayıcı meta verileriyle tam olarak karşılaştırın. Belirteç hedef kitlesi
  şununla eşleşmelidir: `MCP_SERVER_URL`, buna `/mcp`.
- **de dahildir:** Yetersiz kapsam `tool:greet` Sağlayıcıdan şunu isteyin:
  ve çağrı yapmadan önce `greet`.
- **yeni bir belirteç alın:** CIMD getirilmiyor
  Herkese açık HTTPS meta veri URL'sinin `client_id`.
  sağlayıcı tarafından erişilebilir olduğunu ve döndürülen değerle tam olarak eşleştiğini doğrulayın.
- **Sağlayıcı desteği ve onay ayarları değişiklik gösterir.:** Inspector paketi kullanılamıyor
  Yukarıda bağlantısı verilen resmî kaynak sürümünü kullanın; yerel test paketi Inspector gerektirmez.

İşiniz bittiğinde Ctrl+C ile sunucuyu ve geliştirme tünelini durdurun.

## Araçlar

| Araç | Gerekli kapsam | Amaç |
| --- | --- | --- |
| `registration-info` | Doğrulanmış istemci | İstemci kimliği türünü bildir |
| `greet` | `tool:greet` | Araç başına yetkilendirmeyi göster |

## Güvenlik Notları

- JWT imzalarını yetkilendirme sunucusunun JWKS uç noktası üzerinden doğrulayın.
- Veren ve hedef kitle değerlerinin tam eşleşmesini zorunlu tutun.
- Sona erme ve istemci kimliği taleplerini zorunlu tutun.
- Farklı bir kaynak için verilmiş belirteci asla kabul etmeyin.
- MCP belirtecini asla alt akıştaki bir API'ye iletmeyin.
- DCR kimlik bilgilerini, bunları oluşturan verene bağlı tutun.
- Belirteçleri ve kayıtları verene göre anahtarlayın; veren değiştirildiğinde
  yetkilendirme sunucularında yeniden kayıt yapın. Bir kodu değiştirmeden önce, mevcutsa
  `iss` değerini yönlendirme öncesinde kaydedilen verenle tam olarak karşılaştırın; duyurulmamış olsa bile.
  Eksik `iss` değerini, meta veriler desteğin mevcut olduğunu duyuruyorsa reddedin.
- CIMD yönlendirme URI'lerini tam eşleşmeyle doğrulayın.
- Yetkilendirme sunucusu CIMD URL'lerini getirirken SSRF kontrolleri uygulayın.
- OAuth için çözümlenen adres ve yönlendirme politikasını uygulayın/sınırlandırılmış CIMD getirmelerinde
  yanıt boyutları/zaman aşımları ve kısıtlı ağ çıkışı. Bu yerel laboratuvar şunları denetler:
  yapılandırılmış uç nokta şemalarını ve veren kimliğini; genel amaçlı bir SSRF
  rastgele herkese açık meta veriler için politikayı değil.
- Loopback dışındaki yetkilendirme ve meta veri uç noktalarında HTTPS kullanın
  geliştirme ortamlarında.
- Sağlayıcı güvenilir bir tanımlayıcı kuralı belgelemiyorsa, opak bir istemci kimliğinden DCR çıkarımı yapmayın.
  güvenilir bir tanımlayıcı kuralı.

## Geçerli kablo davranışı

Her istek, ayrılmış protokol sürümünü, istemci bilgilerini ve yetenekleri taşır
içinde `_meta`. HTTP ayrıca şunları gerektirir: `MCP-Protocol-Version`, `Mcp-Method`,
ve `Mcp-Name` için `tools/call`. SDK bu alanları sağlar ve doğrular.
Şunu kullanın: `server/discover`, şunu değil: `initialize`; GET ve DELETE şunu döndürür: `405`.
Sunucu şunları doğrular: `Host` ve mevcutsa `Origin`, her JWT'yi doğrular ve
gerekirse çağrıdan önce `greet` ile `403 insufficient_scope` sınar.
`registration-info` doğrulanmış ancak `tool:greet`.

SDK şunu gönderir: `resultType: "complete"` ve önbelleğe alınabilir keşif/liste
sonuçlarını varsayılan olarak `ttlMs: 0`, `cacheScope: "private"`olarak ayarlar. Bu örnek yalnızca araçları duyurur
: kaynaklar, istemler, abonelikler veya MRTR etkileşimleri uygulanmamıştır.
MRTR için açık durum tutucular, dosya sistemi yalıtımı ve istek başına günlük kaydı
yönergeleri için bkz. [modül kontrol listesi](../../README.md#secure-the-current-request-model).

### Eski notlar

[Roots, Sampling, Logging ve DCR kullanımdan kaldırılmıştır; kaldırılmamıştır](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
İsteğe bağlı DCR yardımcısı kayıt mekanizmalarını karşılaştırır; ancak eski MCP protokolü sunumunu
etkinleştirmez. Yeni istemciler için CIMD'yi veya önceden kaydı tercih edin.

## Kaynaklar

- [MCP yetkilendirme belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP istemci kaydı](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP güvenlik en iyi uygulamaları](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 yetkilendirme kılavuzu](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dinamik İstemci Kaydı (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth İstemci Kimliği Meta Veri Belgesi taslağı](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Teşekkür

Yan yana öğretim yaklaşımına ilham veren çalışma
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Bu
örnek, bu müfredat için resmi
MCP TypeScript SDK v2 ile oluşturulmuş, sağlayıcıdan bağımsız özgün bir uygulamadır.

## Öğrendikleriniz

Yerel sunucu, her istekte belirteçleri doğrular ve `tool:greet`
için `greet`gerektirir. CIMD ve DCR, bir istemciyi tanımlamanın veya kaydetmenin yollarıdır; hiçbiri
kaynak sunucunun belirteç doğrulamasının veya yetkilendirmesinin yerini almaz.

## Yolculuğunuza devam edin

**Önceki:** [Güvenlik dersi](../../README.md) ve
[OAuth dersi](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Sonraki:** [Microsoft Entra güvenliği](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->