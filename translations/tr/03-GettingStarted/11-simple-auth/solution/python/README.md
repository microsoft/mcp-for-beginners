# Kapsamlı OAuth erişim belirteçlerini doğrulama

Bu ders [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Güvenilir bir verenden kapsamlı belirteçleri kabul eden yerel bir MCP sunucusu çalıştırın.

## Öğrenecekleriniz

Bir belirtecin imzasını ve taleplerini doğrulayın ve belirli bir kapsamı zorunlu kılın.

## Ön koşullar

CPython kullanın **3.13.17**, **mcp==2.3.0**, ve **PyJWT==2.15.1**.
Bu yerel kaynak için erişim belirteci verebilen güvenilir bir verene ihtiyacınız var.
JWT, RS256 ve JWKS terminolojisi için bkz.
[JWT laboratuvarı](../../code/jwt-lab/python/README.md).

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS veya Linux'ta `source .venv/bin/activate` ve
`[ -e .env ] || cp .env.example .env`. Kopyalama adımı mevcut
`.env` dosyasını korur.
Ayarlayın `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, ve `MCP_RESOURCE` güvenilir
yetkilendirme sunucunuz ve yerel uç noktanız için. Kaynak
`http://127.0.0.1:8000/mcp` bu başlatma komutu için olmalıdır.
Bu kaynak/hedef kitlesi ve tam kapsamla bir erişim belirteci alın
`Admin.Write`; ayarlayın `MCP_ACCESS_TOKEN`. Doğrulayıcı şunları gerektirir: `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, ve boşluklarla ayrılmış bir `scope` dize.
Veren yapılandırmasını belirtecin tam veren URL'siyle tutarlı tutun.
Yerel geliştirme dışında veren ve JWKS için HTTPS kullanın.

```powershell
python server.py
```

Aynı ortamı kullanan başka bir terminalde şunu çalıştırın `python client.py`.
Sonuç, geçerli saati `+00:00` UTC farkıyla birlikte içerir.
Asla şunu depoya eklemeyin: `.env`. `util.py` belirteçleri doğrular; artık
belirteç üretmez veya kimlik bilgilerini şuraya yazmaz `.env`.

## Öğrenecekleriniz ve doğrulayacaklarınız

Sunucu, yapılandırılmış JWKS URL'si üzerinden RS256 imzalarını,
vereni, hedef kitleyi, sona erme zamanını, kimlik taleplerini ve kapsamın tam eşleşmesini doğrular.
SDK `AuthSettings(validate_token_resource=True)` kaynak bağlaması ekler.
SDK, RFC 9728 korumalı kaynak meta verilerini ve 401 yanıtlarını sağlar;
RFC 8707, verilen belirteçleri bu kaynağa bağlar.
Sunucu, erişim belirteçlerini başka bir hizmete iletmez.

Bu [temel aşama](../../code/basic/python/README.md) aynı doğrulayıcıyı kullanır, ancak
şunu gerektirir `mcp:read`; bu aşama farklı bir yetkilendirme politikasını gösterir.
Bu [JWT laboratuvarı](../../code/jwt-lab/python/README.md) imzaları açıklar, OAuth belirteci verilmesini değil.
Hiçbir aşama gerçek bir yetkilendirme sunucusunun yerini tutmaz.

Şu [ortak Python testlerini](../../../tests/python/README.md) şuradan
depo kök dizininden çalıştırın. Testler gerçek bir HTTP dinleyicisini ve yalnızca testlerde kullanılan JWKS
vereni, hatalı Bearer başlıklarını, geçersiz imzaları ve veren,/hedef kitle,/sona erme
hatalarını; tam kapsam denetimlerini, meta verileri, UTC zaman damgalarını ve Host/Origin denetimlerini sınar.
Bu çevrimdışı testler harici veren entegrasyonunu veya etkileşimli
oturum açmayı/kanıtlamaz; bunlar ayrıca yapılandırılmış bir yetkilendirme sunucusu gerektirir.

Kaynak örüntüsü: [resmî SDK yetkilendirmesi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Anlayıp anlamadığınızı kontrol edin

Bu sunucu belirteç verir mi? Hayır. Yapılandırılmış bir yetkilendirme sunucusundan gelen erişim belirteçlerini
doğrular.

## Sorun giderme

İstemci bağlanamıyorsa sunucunun 8000 numaralı bağlantı noktasında çalıştığını kontrol edin.
401 veya 403 hatasında belirtecin verenini, hedef kitlesini, sona erme zamanını ve
`Admin.Write` kapsamının ayarlarla eşleştiğini doğrulayın. Belirteci veya onu içeren günlükleri
paylaşmayın.

## Özet

Sunucu, veren tarafından sağlanan belirteçleri doğrular ve gerekli kapsamı zorunlu kılar.

## Sırada ne var?

Şurayla devam edin: [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->