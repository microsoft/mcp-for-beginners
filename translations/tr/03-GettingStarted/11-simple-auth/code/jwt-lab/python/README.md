# İmzalı JWT taleplerini öğrenin

Bu ders şu sürümü hedefler: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir MCP sunucusu başlatmadan yerel bir eğitim belirtecini imzalayıp doğrulayın.

## Öğrenecekleriniz

Yaygın JWT taleplerini belirleyin ve imzanın neyi doğruladığını açıklayın.

## Ön koşullar

CPython kullanın **3.13.17** ve **PyJWT[crypto]==2.15.1**.
Çevredeki MCP örneklerinde **mcp==2.3.0**; kullanılır; bu ön koşul laboratuvarı ise
bir MCP uç noktası sunmaz.

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

macOS veya Linux'ta şu komutla etkinleştirin `source .venv/bin/activate`.
Program geçici bir RSA anahtarı oluşturur, beş dakikalık bir RS256 JWT'si imzalar
ve talepleri yazdırmadan önce imzayı, veren tarafı, hedef kitleyi ve sona erme süresini doğrular.
Anahtar ve belirteç diske yazılmaz.

Çıktı, şunları içeren bir Python sözlüğüdür: `iss` (veren), `aud` (hedeflenen
kitle), `sub` (konu), `client_id`, `scope`, `iat` (verilme zamanı), ve
`exp` (sona erme süresi). Saatler her çalıştırmada değişir.

## Öğrendikleriniz

JSON Web Token'ları (JWT'ler) talepler taşır: belirteci kimin verdiği ve
kimin için tasarlandığı gibi ifadeler. RS256, imzalamak için özel anahtar
ve doğrulamak için açık anahtar kullanan bir imza algoritmasıdır. JWKS, bir doğrulayıcının imzaları kontrol etmek için kullanabileceği
yayımlanmış bir açık anahtar kümesidir.

JWT imzalama, bütünlüğü gösterir; bir OAuth oturum açma veya yetkilendirme
sunucusu değildir. Örnekte oluşturulan anahtar yalnızca öğrenme amaçlıdır; bu laboratuvarı korumalı sunucu için belirteçler
üretmek amacıyla kullanmayın.
Temel [MCP sunucusu](../../basic/python/README.md) bunun yerine
harici bir yayıncının JWKS'sine güvenir ve kaynakla sınırlandırılmış bir erişim belirteci gerektirir.

Çalıştırın [paylaşılan Python testlerini](../../../../tests/python/README.md) depo kök dizininden
laboratuvar ve gerçek HTTP doğrulayıcı hata durumları için.
Bu laboratuvarda etkileşimli oturum açma ve PKCE uygulanmamıştır.

Başvuru: [PyJWT kullanımı](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Sorun giderme

Python içe aktarma işlemini yapamıyorsa `jwt` veya `cryptography`, sanal ortamı etkinleştirin
ve yeniden çalıştırın `python -m pip install -r requirements.txt` bu dizinden.

## Anladığınızı kontrol edin

JWT imzalamak OAuth oturum açma işlemini gerçekleştirir mi? Hayır. İmzalama bütünlüğü gösterir;
oturum açma ve yetkilendirme ek mekanizmalar gerektirir.

## Özet

Bir JWT imzası, taleplerin fark edilmeden değiştirilmesini önler; oturum açma işlemini
gerçekleştirmez.

## Sırada ne var?

Şununla devam edin: [temel MCP sunucusu](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->