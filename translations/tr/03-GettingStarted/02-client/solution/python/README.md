# Python MCP istemcisi

Bu ders şu sürümü hedefler [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yerel bir MCP sunucusunu başlatan ve onunla iletişim kuran bir istemci çalıştırın.

## Öğrenecekleriniz

Sunucu özelliklerini keşfedin, bir kaynağı okuyun ve bir araç çağırın.

## Ön koşullar

CPython kullanın **3.13.17** ve **mcp==2.3.0**.

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS veya Linux'ta şu komutla etkinleştirin `source .venv/bin/activate`.
İstemci başlatır `server.py` stdio üzerinden, şu komutla `sys.executable`sunucuyu keşfeder,
araçları ve kaynakları listeler, okur `greeting://World`ve çağırır
`add(1, 7)`. Araç sonucu `{"result": 8}`.
Stdio, süreçlerin standart girdi ve çıktı üzerinden ileti alışverişinde bulunması demektir;
`sys.executable` istemciyi çalıştıran Python yorumlayıcısını belirtir.

## Öğrendikleriniz

`Client(..., mode="2026-07-28")` otomatik olarak eski bir
el sıkışmasını kullanmaya geri dönmeyi engeller (başlangıçtaki protokol anlaşması). Sabitlenmiş mod, önbelleğe alınmış bir
sentetik keşif sonucu döndürür: sunucudan alınmak yerine yerel olarak oluşturulan bir değer
yerel olarak oluşturulan bir değer
`session.discover()` sunucuyla iletişim kurmadan döndürebilir. İstemci
açıkça kullanır `send_discover("2026-07-28")`doğrular `DiscoverResult`ve
döndürülen sonucu sonraki isteklerde kullanır.
Türlenmiş sonuç nesneleri şunları sunar `.tools`, `.resources`ve `.resource_templates`;
bunlar yalın listeler değildir.

Depo kökünden şu komutu çalıştırın
[ortak Python testlerini](../../../tests/python/README.md).
Ayrıca istemciyi farklı bir çalışma dizininden de çalıştırırlar.

İsteğe bağlı bir yerel kod arama alıştırması için bkz.
[stdio üzerinden kod arama](./code-lookup/README.md). Aradaki farkı inceler
klasör seçimi, işlem izinleri ve model verilerinin açığa çıkması.

Kaynak örüntüsü: [resmî SDK istemci taşıma katmanları](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Sorun giderme

İstemci içe aktaramıyorsa `mcp`gereksinimleri yüklediğiniz ortamı etkinleştirin. Keşif başarısız olursa hata çıktısını kontrol edin ve
istemci ile sunucu dosyalarının
bu çözüm dizininde bulunduğunu doğrulayın.

## Anlayıp anlamadığınızı kontrol edin

Bu istemci neden açık bir keşif isteği gönderir? Tek başına sabitlenmiş mod, önbelleğe alınmış sentetik bir sonuç döndürebilir
sunucuyla iletişim kurmak yerine.

## Özet

İstemci bir sunucuyu başlatır, özelliklerini keşfeder ve bir araç çağırır.

## Sırada ne var

Şu dersle devam edin: [LLM istemcisi dersi](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->