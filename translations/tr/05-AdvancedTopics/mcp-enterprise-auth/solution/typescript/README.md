# Kurumsal kimlik doğrulama laboratuvarı: TypeScript çözümü

> Bu ders şu hedefe yöneliktir: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu uyarlama, laboratuvarın temel sözleşmesini süreç içinde, aynı yerel token verenlerle,
hedef kitleler ve istemci kimlikleri bakımından [Python çözümü](../python/README.md). Bu uyarlama,
bir MCP aktarımına ihtiyaç duymaz; çünkü bir MCP aktarımını değil, token oluşturma ve denetleme işlemlerini kapsar. Her çalıştırmada imzalama anahtarları oluşturulur; bu nedenle depoda
anahtar
bulunmaz.

## Ön koşullar

- Node.js 26.14.0
- Bulut kaynağı, hesap veya ağ erişimi gerekmez

## Çalıştırma

Bu klasörde şu komutu çalıştırın:

```powershell
npm ci
npm run build
npm test
```

Şunları bekleyin `tests 13`, `pass 13`, ve `fail 0`. Her senaryonun
token içermeyen özetini yazdırmak için şunu çalıştırın: `npm start`.

## Testlerin kanıtladıkları

Her test, `src/audit.ts`içinde, her tokenın
oluşturulduğunu veya kabul edildiğini doğrulayan ve herhangi bir akışın erişimi genişletmesi durumunda hata veren bir denetimle sona erer. Durdurulması gereken bir akışta
token yanıtı ve araç sonucu da bulunmaz.

| Ölçüt | Test |
| --- | --- |
| ID-JAG alışverişinde birbirinden farklı üç hedef kitle ve MCP sunucusunun ID-JAG'ı reddetmesi | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| İstemci kimlik bilgileri tokenının kullanıcı konusu yoktur ve kullanıcı yetkisi devredilmiş bir aracı çağıramaz | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Yanlış hedef kitleye sahip token reddedilir; doğru hedef kitleye sahip bir kontrol tokenı da bulunur | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA duyurulmadığında kullanıcı yetkisi devrine geri dönülmesi | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA gerektiğinde veya geri dönüş seçeneği olmadığında temiz bir hata | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` uyuşmazlığı, herhangi bir token isteği yapılmadan istemciyi durdurur | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Reddedilen yenileme tokenı, aynı kapsamlarla yeniden yetkilendirme yapılmasını sağlar | `handles a declined refresh token by re-authorizing with the same scopes` |
| AS bunu listelemiyorsa `offline_access` isteği yapılmaz | `doesn't ask for offline_access when the AS doesn't list it` |
| Yenileme hiçbir zaman kapsam eklemez | `never lets a refresh add scopes` |
| SEP-2351 sırasına göre yola sahip meta veri URL'leri | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Kimlik bilgileri veren temelinde anahtarlanır | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE ile kullanıcı yetkisi devri, `resource`ve ek doğrulama | `user delegation steps up to notes:write and acts for Alice` |

Şunu kaldırırsanız: `iss` karşılaştırmasını `checkAuthorizationResponse` şunun içinden
`src/client.ts`, iki RFC 9207 testi başarısız olur.

## Bu uyarlamanın kapsamadıkları

Python laboratuvarı bunları da kapsar; bu uyarlama ise kapsamaz:

- Sabit veriler karşısında MCP Python SDK kimlik doğrulama sağlayıcıları
- Sunucu taşındıktan sonra CIMD ve DCR kaydı; ayrıca DCR `application_type`
- ID-JAG talep ihlalleri ve IdP grup ilkesi tabloları
- Eşleşmeyen `Mcp-Method` veya `Mcp-Name` başlıkları gönderen bir test. Kaynak sunucu bunları denetler ancak bu uyarlamadaki hiçbir test uyuşmazlık göndermez.
  Kaynak sunucu bunları denetler ancak bu uyarlamadaki hiçbir test uyuşmazlık göndermez.
- Konuşma dökümü ve README tutarlılık denetimleri

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->