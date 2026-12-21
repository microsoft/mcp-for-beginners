# Python hesap makinesi MCP örneği

Bu dersin hedeflediği sürüm: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython kullanın **3.13.17** ve **mcp==2.3.0**.

Bu isteğe bağlı örnek, şu derse eşlik eder: [ilk sunucunuz](../../01-first-server/README.md).
Yerel bir stdio bağlantısı üzerinden dört aritmetik araç sunar; bir AI hizmeti veya API anahtarı
gerektirmez.

## Neler öğreneceksiniz

Yerel bir hesap makinesini çalıştırın ve geçersiz bir bölme işlemini nasıl bildirdiğini öğrenin.

## Ön koşullar

Yukarıdaki ilk sunucu dersini gözden geçirin ve MCP
Python SDK'sı ile CPython 3.13.17 kullanın.

## Kurulum ve çalıştırma

Bu dizinden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS veya Linux'ta şu komutla etkinleştirin `source .venv/bin/activate`.
Sunucu, stdin üzerinde JSON-RPC isteği bekler. Modern bir MCP ana makinesini
bu ortamın Python yürütülebilir dosyasını ve betiğin mutlak yolunu kullanacak şekilde yapılandırın.
Sürecin bir web sayfası göstermek yerine istemci beklemesi normaldir.
Durdurmak için Ctrl+C tuşlarına basın.

## Öğrenecekleriniz ve doğrulayacaklarınız

SDK şu öğeler için şemalar oluşturur: `add`, `subtract`, `multiply`, ve `divide`.
Her şema, aracın beklediği girdileri açıklar. Stdio, istemcinin ve
sunucunun standart girdi ve çıktı üzerinden iletişim kurması demektir.
Sıfıra bölme işlemi `isError: true`üretir; bu, başarı yanıtı gibi görünen bir dize değildir.
Örnek, sürümleri ekleyen veya hata yanıtlarını yeniden yazan özel akış sarmalayıcıları yerine
SDK'nin yerel keşif ve meta veri özelliklerini kullanır.

Depo kök dizininden:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Protokol iletişimi kapsamı için [ortak test matrisine](../../tests/python/README.md) bakın
ve sınırlamalarına. `test_calculator.py` da pytest ile bağımsız olarak çalışır.

## Sorun giderme

Python `mcp`, sanal ortamı etkinleştirin ve yükleyin
`requirements.txt` öğesini bu örnek dizininden. Eğer `pytest` eksikse, yükleyin
yukarıda belirtilen test gereksinimlerini. Bir ana makine, sunucuyu HTTP bağlantı noktası yerine stdio alt süreci olarak başlatmalıdır.
HTTP bağlantı noktasına bağlanmak yerine.

Kaynak örüntüsü: [resmî SDK araçları](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Anladığınızı kontrol edin

Bölen sıfır olduğunda ne olur? Araç bir hata sonucu döndürür.

## Özet

Yerel sunucu dört aritmetik araç sunar ve sıfıra bölme işlemini reddeder.

## Sırada ne var

Şununla devam edin: [ilk istemciniz](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->