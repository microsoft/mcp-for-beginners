# Düşük seviyeli Python stdio sunucusu

Bu dersin hedeflediği [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Standart giriş ve çıkış üzerinden MCP araç isteklerini işleyen bir sunucuyu keşfedin.
Ana bilgisayar sunucuyu bir alt süreç olarak başlatır ve JSON-RPC mesajlarını
(yapılandırılmış istek ve yanıtları) bu akışlar üzerinden alıp verir.

## Öğrenecekleriniz

Araçları listelemek ve çağrıları doğrulamak için düşük seviyeli işleyicileri kullanın.

## Ön koşullar

CPython **3.13.17** ve **mcp==2.3.0**.

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS veya Linux'ta şu komutla etkinleştirin `source .venv/bin/activate`.
Sunucu stdin'de bekler. Bu ortamın
Python yürütülebilir dosyasını ve `server.py`.
mutlak yolunu kullanarak modern bir MCP ana bilgisayarı bağlayın. Tanılama çıktısını stderr'de tutun: stdout yalnızca JSON-RPC taşır.
Sunucu, sağlanan adları ve sayıları stderr'ye kaydeder. Hassas olmayan
örnek değerler kullanın ve günlükleri paylaşmadan önce gözden geçirin.

## Öğrendikleriniz

Düşük seviyeli `Server` şunları alır: `on_list_tools` ve `on_call_tool` işleyicileri;
eski dekoratörleri değil. Şunları sunar: `add`, `multiply`, `get_greeting`, ve
`get_server_info`. Bunun aksine `MCPServer`ise düşük seviyeli işleyicinin doğrulaması gereken
argümanlar; bu örnek her çağrıyı, duyurulan JSON Schema'ya göre doğrular.
Şema, beklenen argüman adlarını ve türlerini açıklar.
Geçersiz argümanlar ve bilinmeyen araçlar açık hata sonuçları üretir.
Örneğin, `add` şu argümanla çağrıldığında `{"a": 5, "b": 3}` metin döndürür `8`.

Şunu çalıştırın: [paylaşılan Python testlerini](../../../tests/python/README.md) deposunun
kök dizininden. Testler gerçek alt süreci başlatır, her aracı çağırır ve
modern sonuç meta verilerini ve desteklenmeyen sürüm hatalarını denetler.

Kaynak örüntüsü: [resmî düşük seviyeli sunucu kılavuzu](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Sunucuyu deneyin

Paylaşılan test gereksinimlerini yükledikten sonra bunu depo
kök dizininde, aynı Python ortamında çalıştırın:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Seçilen testler başarılı olmalıdır. Testler kendi sunucu alt süreçlerini başlatır; bu nedenle
işiniz bittiğinde ilk terminaldeki sunucuyu durdurun.

## Sorun giderme

İçe aktarma işlemleri başarısız olursa, örneği ve paylaşılan
test gereksinimlerini içeren ortamı etkinleştirin. Windows'ta keşif zaman aşımına uğrarsa, komutu yeniden çalıştırmadan önce
`PYTHONUNBUFFERED=1` test terminalinde ayarlamayı deneyin.
PowerShell'de bunu şu komutla ayarlayın: `$env:PYTHONUNBUFFERED = "1"`.

## Anladıklarınızı kontrol edin

Bu düşük seviyeli işleyici, araç argümanlarıyla ne yapmalıdır? Bunları çalıştırmadan önce
duyurulan şemaya göre doğrulamalıdır.

## Özet

Sunucu, araç girdilerini doğrular ve stdio üzerinden MCP mesajları alıp verir.

## Sırada ne var?

Şununla devam edin: [Akış Yapılabilir HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->