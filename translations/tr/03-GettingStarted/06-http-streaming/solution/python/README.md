# HTTP Üzerinden Stream MCP İlerlemesi

Bu ders şu hedefi amaçlar: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir araç çağrısı sırasında ilerleme bildiren yerel bir HTTP sunucusu ve istemcisi çalıştırın.

## Öğrenecekleriniz

Streamable HTTP üzerinden istek kapsamlı ilerleme bildirimlerini alın.
Bu bildirimler, onları tetikleyen araç isteğine aittir.

## Ön koşullar

CPython kullanın **3.13.17** ve **mcp==2.3.0**.

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS veya Linux'ta şununla etkinleştirin: `source .venv/bin/activate`.
Aynı ortamı kullanan ikinci bir terminalde şunu çalıştırın: `python client.py`.
Uç nokta: `http://127.0.0.1:8000/mcp`.
Giderek artan ilerleme bildirimleri bekleyin `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, ardından
işlenen dosya adları ve ileti gelir `hello`.

## Öğrendikleriniz

`process_files` işi taklit eder; diskten dosya okumaz.
`ctx.report_progress` Server-Sent Events olarak bildirimler gönderir (SSE) içinde
HTTP POST yanıtı. Sıradan bir FastAPI `/stream` rotası bir MCP
uygulaması değildir ve burada kullanılmaz. Eski `welcome.html` şu tarafından sunulmaz
bu örnek.

Sunucu durumsuzdur: her istek kendi protokol bağlamını taşır. Sunucu
yalnızca loopback'e bağlanır (yerel makinede) ve kabul ettiği adresleri ve tarayıcı kaynaklarını sınırlamak için Host ve Origin
başlıklarını doğrular.
İstemci, modern keşif yöntemlerini ve istek başına meta verileri kullanır. Şunları göndermez:
`initialize`, oturum başlığı kullanmaz veya bağımsız bir GET akışı açmaz.
İlerleme akışına ihtiyacınız varsa `json_response=True` etkinleştirmeyin.
Kimlik doğrulaması olmayan bu yerel ders, internete açık bir dağıtım değildir; uç noktayı başka kullanıcılara açmadan önce
yetkilendirme dersine geçin.

Şuradan [paylaşılan Python testlerini](../../../tests/python/README.md) çalıştırın:
depo kökü. Bu testler gerçek HTTP ilerleme bildirimlerini, yönlendirme başlıklarını, sürüm
hatalarını ve reddedilen Host/Origin değerlerini doğrular.

Kaynak kalıpları: [SDK ilerlemesi](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
ve [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Sorun giderme

İstemci bağlanamıyorsa sunucunun ilk terminalde hâlâ çalıştığını ve
8000 numaralı bağlantı noktasının kullanımda olmadığını kontrol edin. İçe aktarma işlemleri başarısız olursa
gereksinimleri yüklediğiniz ortamı etkinleştirin.

## Anladıklarınızı kontrol edin

diskten dosya `process_files` okur mu? Hayır. İşi taklit eder ve verilen adlar için
ilerleme bildirir.

## Özet

İstemci, yerel HTTP sunucusu çalışırken istek kapsamlı ilerleme bildirimlerini alır.

## Sırada ne var?

Şununla devam edin: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->