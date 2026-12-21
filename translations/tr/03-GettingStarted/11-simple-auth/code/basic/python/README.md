# Bir MCP uç noktasını koruma

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yerel bir MCP istemcisini, yayıncı tarafından sağlanan bir belirteçle korunan sunucuya bağlayın.

## Öğrenecekleriniz

Belirteç doğrulamayı yapılandırın ve kimlik doğrulamayı belirteç yayınlamadan ayırt edin.

## Ön koşullar

CPython kullanın **3.13.17**, **mcp==2.3.0**, ve **PyJWT==2.15.1**.
Bu yerel kaynak için erişim belirteci verebilen güvenilir bir yayıncıya ihtiyacınız var.
JWT, RS256 ve JWKS terimleri için şu kaynağa bakın: [JWT laboratuvarı](../../jwt-lab/python/README.md).

## Kurulum ve çalıştırma

Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS veya Linux'ta şunu kullanın: `source .venv/bin/activate` ve
`[ -e .env ] || cp .env.example .env`. Kopyalama adımı, mevcut bir
`.env` dosyasını korur.
Ayarlayın `OAUTH_ISSUER` ve `OAUTH_JWKS_URL` güvenilir yayıncınıza ve onun herkese açık
anahtar kümesi URL'sine ayarlayın ve
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Bu yayıncıdan, hedef kitlesi/kaynağa eşit olan
ve `MCP_RESOURCE` tam kapsamı `mcp:read`olan bir RS256 erişim belirteci alın. Bunu `MCP_ACCESS_TOKEN`.
Yerel geliştirme dışında yayıncı ve JWKS için HTTPS kullanın.

```powershell
python server.py
```

Çalıştırın `python client.py` aynı ortamı kullanarak ikinci bir terminalde.
İstemci modern sunucuyu keşfeder ve çağırır `get_time`; bu da
UTC saat dilimini içeren bir zaman damgası döndürür. Şunu asla depoya eklemeyin: `.env` veya bir sağlayıcının API anahtarını MCP erişim belirteci olarak kullanmayın.
MCP erişim belirteci.

## Öğrendikleriniz

Resmî SDK'nın `TokenVerifier` ve `AuthSettings` kimlik doğrulamayı,
tam kapsamları ve kaynak bağlamasını uygular. Bu aşamada paylaşılan
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)kullanılır; bu bileşen RS256
imzalarını JWKS, yayıncı, hedef kitle, zorunlu kimlik beyanları ve
süre sonuna göre denetler. Çözüm aşamasında `Admin.Write` yerine `mcp:read`.
sabit bir belirteç veya özel bir üstbilgi ayrıştırma ara yazılımı kullanılmaz.

SDK, `/.well-known/oauth-protected-resource/mcp` (RFC 9728'i).
yayımlar. Kimlik doğrulaması yapılmamış çağrılar, şu bilgiyi içeren 401 yanıtı alır: `WWW-Authenticate` ve bir meta veri işaretçisi. Gerekli kapsama sahip olmayan geçerli belirteçler 403 yanıtı alır.
Tam kaynak için belirteç istemek RFC 8707'yi izler.
Bu örnek mevcut bir belirteci kullanır; etkileşimli
oturum açma, izin veya PKCE'yi göstermez.
Şu testleri çalıştırın:

paylaşılan Python testlerini [depo kök dizininden. Testlerde, gerçek RSA](../../../../tests/python/README.md) imzaları kullanan, yalnızca test amaçlı yerel bir JWKS yayıncısı kullanılır
; doğrulamayı atlayan bir yöntem kullanılmaz. Harici yayıncı entegrasyonu için
kimlik bilgileri ve güvenilir bir yayıncı gerekir.
Kaynak örüntüsü:

resmî SDK yetkilendirmesi [Anladıklarınızı kontrol edin](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Bu örnek erişim belirteci verir mi? Hayır. Güvenilir bir

yayıncıdan alınan belirteçleri doğrular.
Sorun giderme

## İstemci bağlanamıyorsa sunucunun 8000 numaralı bağlantı noktasında çalıştığını kontrol edin.

401 veya 403 hatasında belirtecin yayıncısının, hedef kitlesinin, süresinin dolma durumunun ve
kapsamının ayarlarla eşleştiğini doğrulayın. Belirteci veya onu içeren günlükleri paylaşmayın. `mcp:read`
Özet

## Sunucu, isteği karşılamadan önce yayıncı tarafından sağlanan bir belirteci doğrular.

Sırada ne var?

## Şu içerikle devam edin:

kimlik doğrulama çözümü [.](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->