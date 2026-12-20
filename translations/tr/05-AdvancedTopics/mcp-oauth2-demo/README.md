# OAuth korumalı MCP selamlaşması

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS kullanın (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
ve MCP Java SDK 2.2.0. Spring Boot sürümünü şu dosyada bulabilirsiniz: [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Aşama 3 · Orta Seviye · Tahmini süre: 60–120 dakika**, kurulum,
indirmeler ve bulut sağlama hariç. Önce [Modül 02 güvenlik](../../02-Security/README.md)
ve [basit kimlik doğrulama](../../03-GettingStarted/11-simple-auth/README.md).

OAuth, bir istemcinin korumalı bir kaynak için erişim belirteci almasını sağlar. Burada
kaynak MCP uç noktasıdır ve belirtecin hedef kitlesi bu
uç noktayı tanımlar. Bu örnek, kendi adına hareket eden bir program için istemci kimlik bilgileri
yetkilendirme akışını kullanır; bir kullanıcının oturum açmasını göstermez.
Erişim belirteci bir JSON Web Token'dır (JWT): imzalayanı, hedef kitlesi ve izinleri dâhil olmak üzere
bir dizi imzalı talep. Kapsam, istemcinin
istediği bir izni adlandırır.

Bir **yayıncı** belirteci düzenleyen yetkilendirme sunucusudur. Bir
**taşıyıcı belirteç** istemci tarafından, erişmesi gereken kaynağa ulaşmak için sunulur;
bu nedenle onu gizli tutun. Korumalı kaynak meta verileri, istemciye hangi
kaynağın korunduğunu ve yetkilendirme sunucusunu nerede bulacağını bildirir.

> [!WARNING]
> Bu, yerel ortamda makineden makineye iletişimi öğrenmeye yönelik bir örnektir; üretim ortamında kullanılacak bir kimlik
> sağlayıcısı değildir. İstemciler ve belirteçler bellekte saklanır, imzalama anahtarları da
> başlangıçta değiştirilir. Paylaşılan veya kaynak denetiminde tutulan bir istemci sırrını asla dağıtıma almayın.

## Neler öğreneceksiniz

- OAuth istemci kimlik bilgileri yetkilendirme akışıyla bir erişim belirteci düzenleyin.
- RFC 9728'i kullanarak korumalı kaynak meta verilerini keşfedin.
- MCP kaynağı için RFC 8707'nin `resource` parametresini kullanarak bir belirteç isteyin.
- MCP isteklerinde JWT yayıncısını, hedef kitlesini ve `mcp.access` kapsamını doğrulayın.
- Resmî SDK'yı ve taşıyıcı kimlik doğrulamasını kullanarak gerçek bir MCP aracını çağırın.

MCP aracı `hello` şu adreste kullanılabilir: `/mcp`. Oturum veya başlangıç
el sıkışması yoktur. SDK, her istek için meta verileri ve HTTP üst bilgilerini sağlar.

## Kurulum

PowerShell'i şu dizinde açın: `05-AdvancedTopics\mcp-oauth2-demo`. Şunu, kaynak
`OAUTH_CLIENT_SECRET` dosyalarında ve kabuk geçmişinde tutmadan benzersiz bir yerel değerle ayarlayın.
Değeri istemde girin:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` ayarları listeler;
Spring Boot, `.env` dosyalarını otomatik olarak yüklemez.

```powershell
mvn clean verify
```

Testler geçici bir yerel sır sağlar, rastgele bir yerel bağlantı noktası başlatır, bir belirteç alır
ve selamlama aracını keşfedip çağırmak için resmî SDK'yı kullanır.
Azure kimlik bilgileri veya harici bir yetkilendirme sağlayıcısı kullanılmaz.
Derleme şu sonuçla bitmelidir: `BUILD SUCCESS`. Maven veya Java bulunamazsa,
yukarıda listelenen sürümleri yükleyip terminali yeniden açın; derleme başarısız olursa
sunucu komutuna geçmek yerine ilk Maven hatasını okuyun.

## Yerel olarak çalıştırma

Bu dizinde, `OAUTH_CLIENT_SECRET` ayarlanmış durumdayken:

```powershell
mvn spring-boot:run
```

Hizmet şu adrese bağlanır: `127.0.0.1:8081`. MCP aktarımı yalnızca döngüsel
Host ve Origin üst bilgilerine izin verir. Taşıyıcı belirteç yoksa, korumalı kaynak meta verilerine bağlantı veren bir
`WWW-Authenticate` challenge ile birlikte 401 yanıtı döndürülür:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Başka bir PowerShell terminalinde aynı yerel `OAUTH_CLIENT_SECRET`,
değeri ayarlayın, ardından belirteci bir dosyaya yazmadan isteyin:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Yetkilendirme sunucusu, eksik veya farklı kaynak göstergelerini reddeder.
Kaynak sunucusu yalnızca bu demoya ait anahtarla imzalanmış, yapılandırılmış yayıncıya, MCP kaynağını hedef kitle olarak belirten ve gerekli kapsama sahip
JWT'leri kabul eder.

`OAuthMcpProtocolTest.java` her resmî SDK
isteğine belirteç eklemeyi gösterir:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Çağırın: `client.discover()`, `client.tools().list()`, ardından
`client.tool("hello").arguments(Map.of()).call()`. Selamlama
`Hello from MCP OAuth2 Demo!`şeklindedir; araç sonucu `resultType: "complete"`.
Kaynaklar ve istemler boştur.

Aynı bellek içi `$token`değerle, Inspector üzerinden selamlamayı kontrol edin:
Bu isteğe bağlı adım için Node.js **26.14.0** ve belirtilen Inspector paketini edinmek üzere ağ erişimi gerekir.
belirtilen Inspector paketini edinmek üzere ağ erişimi gerekir.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Protokol dönemini açıkça belirtin ve belirteci dosyalardan ve kaynak
denetiminden uzak tutun. `--stored-auth-only` beklenmedik etkileşimli oturum açmayı önler; bu
komut, tarayıcı OAuth'u kullanmak yerine taşıyıcı belirtecini doğrudan sağlar.
Tamamlanmış bir araç sonucunda `Hello from MCP OAuth2 Demo!` bekleyin. Bir
401 alırsanız sunucunun çalıştığını, iki terminalde de aynı sırrın kullanıldığını
ve belirtecin şu kaynak için istendiğini kontrol edin: `http://127.0.0.1:8081/mcp`. İşiniz bittiğinde sunucuyu
Ctrl+C ile durdurun.

## Anladığınızı kontrol edin

Burada başka bir API için alınmış bir erişim belirteci neden yeterli değildir? Sunucu
belirtecin hedef kitlesini kendi MCP kaynağıyla karşılaştırarak denetler. Yerel örnek
bu sınırı doğrular; üretim ortamında kullanılacak bir kimlik hizmeti oluşturmaz.

## Kapsayıcı

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kapsayıcı Java 25 kullanır. Yayımlanan ana makine bağlantı noktası yalnızca döngüsel arabirime açıktır.
Kapsayıcıda çalıştırma, Maven testlerinden ayrıdır. Bunu,
değerinin hâlâ ayarlı olduğu terminalde çalıştırın ve Ctrl+C ile durdurun. `OAUTH_CLIENT_SECRET` değerinin hâlâ ayarlı olduğu terminalde çalıştırın ve Ctrl+C ile durdurun.

Yerel veya isteğe bağlı kapsayıcı alıştırmasından sonra değişkenleri ve
ortam ayarını her PowerShell terminalinde temizleyin:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Üretim ve etkileşimli oturum açma

Etkileşimli istemciler için,
yetkilendirme kodu ve PKCE, yayıncı denetimleri, kalıcı anahtarlar, kısa ömürlü
kaynağa bağlı belirteçler ve yönetilen kimlik bilgileri sunan harici bir OAuth 2.1 yetkilendirme sunucusu kullanın. Bu örnekteki istemci
kimlik bilgileri yetkilendirme akışı; tarayıcıda oturum açmayı, PKCE'yi, CIMD'yi veya DCR'yi uygulamaz.
Dinamik İstemci Kaydı (DCR) bir istemciyi bir yetkilendirme
sunucusuna kaydeder. Bu demo, model sağlayıcı belirteçlerini MCP sunucusuna iletmez.
PKCE, bir yetkilendirme kodunu onu isteyen istemciye bağlar; S256
yöntemi, SHA-256 karma işlevini kullanarak bir sorgulama değeri türetir. CIMD
(İstemci Kimliği Meta Veri Belgeleri) bir istemciyi yayımlanmış meta veriler aracılığıyla tanımlar.
Daha ayrıntılı bilgi için [Entra dersine](../mcp-security-entra/README.md) etkileşimli
akış açıklanıyor.

Yerel adresi değiştirirseniz, `DEMO_OAUTH_ISSUER` ve
`DEMO_OAUTH_RESOURCE` değerlerini belirteç isteği ve meta verilerle tutarlı biçimde yapılandırın ve
HTTP izin listelerini gözden geçirin. İşlem içi yetkilendirme sunucusunu üretim hizmeti olarak kullanıma açmayın.
Canlı Entra ID, harici sağlayıcı, Azure dağıtımı
ve kapsayıcı akışları, kimlik bilgilerine bağlı ayrı doğrulama süreçleri olarak kalır.

Güncel [yetkilendirme gereksinimlerine bakın](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Sırada ne var?

**Önceki:** [basit kimlik doğrulama](../../03-GettingStarted/11-simple-auth/README.md) ·
**Sonraki:** [Microsoft Entra ID ve MCP yetkilendirmesi](../mcp-security-entra/README.md).
İsteğe bağlı, ileri düzeyde yeniden ele alma için [Azure dağıtım tasarımına](./apimoauth.md) bakabilirsiniz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->