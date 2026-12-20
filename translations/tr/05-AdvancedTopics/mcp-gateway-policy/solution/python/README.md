# Python'da Ağ Geçidi Politikası

> Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir politika ağ geçidini, bir MCP sunucusunu ve bir sağlayıcı taklidini loopback üzerinde çalıştırın, ardından
bir ana makine istemcisinin başlıkları yansıttığını, kapsamları yükselttiğini, iz taşıdığını ve
kaybolan bir yazmayı güvenle yeniden denediğini izleyin. Önce [dersin genel bakışını](../../README.md) okuyun.

## Önkoşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta, şu komutla etkinleştirin `source .venv/bin/activate` yerine.
Tek sabitleme MCP SDK 2.3.0'dır. Laboratuvar ayrıca şu paketleri içe aktarır: `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, ve `opentelemetry-api`, bunları
söz konusu SDK sürümü yükler.

## Çalıştırma

```powershell
python -W error client.py
```

İstemci sağlayıcıyı, MCP sunucusunu ve ağ geçidini boş
loopback bağlantı noktalarında başlatır, bir tanıtımı çalıştırır ve beş JSON satırı yazdırır. Bunları
beklenen çıktıyla [karşılaştırın.](../../README.md#run-the-lab).

Kendi isteklerinizi gönderebilmek için yığının çalışır durumda kalmasını sağlamak üzere şunu çalıştırın
`python gateway.py --port 8765`. Ağ geçidi URL'sini ve laboratuvarın yetkilisini yazdırır,
ve Ctrl+C'ye basana kadar çalışır. Bu dizindeki başka bir terminalde,
ağ geçidi için bir laboratuvar belirteci oluşturun:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Bunu `Authorization: Bearer <token>` dersin açıkladığı yönlendirme başlıklarıyla gönderin.
Ağ geçidi, bir `Origin` başlığı
reddeder; bu nedenle `curl`.

## Dosyalar

| Dosya | İçeriği |
| --- | --- |
| `gateway.py` | Politika ağ geçidi, `running_stack()` yardımcı ve düşen yanıt hatası. |
| `server.py` | `MCPServer` ile `get_forecast` ve `book_slot`, idempotent `BookingStore`ve `ProviderStub`. |
| `client.py` | `HostClient`: başlık yansıtma, sınırlı kapsam yükseltme, iz bağlamı ve güvenli yeniden denemeler. |
| `tokens.py` | Laboratuvarın yetkilisi: HS256 belirteçleri, kapsam hiyerarşisi, onay ve `iss`. |
| `tracing.py` | W3C `traceparent` ayrıştırma, baggage filtreleme ve bellek içi span günlüğü. |
| `test_gateway.py` | kritere göre gruplandırılmış 44 test. |

## Doğrulama

```powershell
python -W error -m unittest -v test_gateway
```

44 testin geçmesini bekleyin. Testler çevrimdışıdır ve yalnızca `127.0.0.1` üzerinde
geçici bağlantı noktalarına bağlanır. `python -m pytest -q` aynı testleri çalıştırır.

| Test sınıfı | Kriter |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`ve protokol sürümü gövdeyle eşleşir; `tools/list` olmadan `Mcp-Name` başarılı olur. |
| `McpParamTests` | Geçerli bir `Region` açıklama, geçersiz açıklamalar ve başlık/gövde uyuşmazlıkları. |
| `AuthorizationTests` | Yetkilendiren, hedef kitle, süre sonu ve imza hataları (401) kapsam hatalarından ayrıdır (403); başlıklar hiçbir zaman yetki vermez. |
| `StepUpTests` | Meydan okuma, onay, kapsamların birleşimi, bir yeniden deneme, ret, sınırlı yeniden denemeler ve RFC 9207 `iss`. |
| `TraceTests` | Sağlayıcı boyunca aynı iz kimliği ve üst bağlantılar korunur `tracestate`, hassas baggage düşürülür. |
| `DroppedResponseTests` | Aynı işlem anahtarına sahip yeni bir istek kimliği tek bir rezervasyon oluşturur. |
| `DemoTests` | `client.py` derste belgelenen çıktıyı yazdırır. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->