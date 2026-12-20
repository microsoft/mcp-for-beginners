# Bir modeli MCP araçlarına bağlama

Bu ders şu hedefi kapsar: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir Python istemcisi aracılığıyla modeli yerel bir MCP hesap makinesine bağlayın.

## Öğrenecekleriniz

Modelin bir araç seçmesini ve son yanıt için aracın sonucunu döndürmesini sağlayın.

## Ön koşullar

CPython kullanın **3.13.17**, **mcp==2.3.0**, ve **openai==3.44.0**.
OpenAI ile uyumlu bir sağlayıcıya ve yapılandırılmış bir modele ihtiyacınız var.
Keşif ve stdio [Python istemcisi örneğini](../../../02-client/solution/python/README.md)
için inceleyin (standart girdi ve çıktı).

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS veya Linux'ta şunu kullanın: `source .venv/bin/activate` ve
`[ -e .env ] || cp .env.example .env`. Kopyalama adımı mevcut bir
`.env` dosyayı korur.
Şunları doldurun: `OPENAI_BASE_URL`, `OPENAI_API_KEY`, ve `OPENAI_MODEL` içine `.env`.
Azure OpenAI kaynağınızın
`https://<resource>.openai.azure.com/openai/v1/`ve dağıtılmış modelinizin adı gibi OpenAI ile uyumlu bir uç nokta kullanın.
Şunu asla commit etmeyin: `.env` veya sağlayıcı kimlik bilgisini MCP sunucusuna göndermeyin.
Dosyayı gizli tutun; sağlayıcı istekleri ücrete tabi olabilir.
Sağlayıcı; istemi, araç açıklamalarını ve araç sonuçlarını alır. Hassas olmayan
örnekler kullanın ve sağlayıcınızın veri işleme politikalarını inceleyin.

```powershell
python client.py
```

Önerilen araç adını ve bağımsız değişkenleri inceleyin, ardından onaylamak için `y` girerek
çağrıyı onaylayın. Reddetme veya etkileşimli olmayan girdi, araç çağrılmadan işlemin güvenli biçimde başarısız olmasına neden olur.
İstemci, modelin son yanıtını `Add 2 to 20`konumuna yazdırır. Doğru
aritmetik sonucu `22`olsa da modelin ifade biçimi ve davranışı değişebilir.

İstemci, stdio üzerinden `server.py` başlatır, modern
sunucusunu açıkça keşfeder, araç şemalarını modele sunar, seçilen MCP aracını çalıştırmadan önce izin ister
ve son yanıt için araç sonucunu sağlayıcıya döndürür.
Bilinmeyen araç adları ve hatalı JSON bağımsız değişkenleri açıkça hata verir.

## Sorun giderme

Gerekli bir `OPENAI_` değişken eksikse, `.env` dosyasının bu
dizinde olduğunu ve uç noktayı, API anahtarını ve dağıtılmış model adını içerdiğini kontrol edin. Sağlayıcı
bir isteği reddederse, anahtarınızı paylaşmadan bu değerleri ve dağıtımın
kullanılabilirliğini kontrol edin.

## Öğrendikleriniz ve doğruladıklarınız

Model aracı seçer; MCP istemcisi aracı çalıştırır. Araç şeması, aracın
girdi parametrelerini açıklar. Özgün asistan araç çağrısını ve sonucuyla
`tool_call_id` (bir sonucu çağrıyla ilişkilendiren tanımlayıcıyı) sağlayıcı
konuşmasında tutmak, modelin sonucu tahmin etmek yerine kullanmasını sağlar.

Şuradan [paylaşılan Python testlerini](../../../tests/python/README.md) çalıştırın:
Depo kökündeki çevrimdışı sağlayıcı taklidi, `add(2, 20)` isteklerini gerçek bir
SDK istemcisi üzerinden gönderir ve `22` sağlayıcıya döndüğünü doğrular.
Canlı bulut yürütmesi için sağlayıcı kimlik bilgileri ve dağıtılmış bir model gerekir.

Kaynak örüntüsü: [resmî SDK istemcisi](https://py.sdk.modelcontextprotocol.io/client/).

## Anladığınızı kontrol edin

Modelin seçtiği aracı kim çalıştırır? MCP istemcisi MCP sunucusunu çağırır,
ardından sonucu modele döndürür.

## Özet

İstemci, modelin seçtiği aracı çalıştırır ve sonucunu modele döndürür.

## Sırada ne var?

Şununla devam edin: [VS Code'da bir sunucu kullanma](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->