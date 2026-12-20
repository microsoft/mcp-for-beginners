# Python'daki ilk MCP sunucusu

Bu ders şu sürümü hedefler: [MCP 2026-07-28 belirtimi](https://modelcontextprotocol.io/specification/2026-07-28).

Aritmetik araçlar ve bir selamlama kaynağı sunan yerel bir sunucu oluşturun.
Sunucu, yapılandırılmış (stdio) mesajlarını bir istemciyle paylaşmak için standart giriş ve çıkışı
kullanır.

## Öğrenecekleriniz

Bir stdio sunucusu başlatın ve istemciyi sunucunun araçlarına ve kaynağına bağlayın.

## Önkoşullar

CPython **3.13.17** ve resmi Python SDK'sını **kullanın: mcp==2.3.0**.

## Kurulum ve çalıştırma

Bu dizinde bir sanal ortam oluşturup etkinleştirin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS veya Linux'ta bunun yerine `source .venv/bin/activate` ile etkinleştirin.
Sunucu, stdin üzerinden JSON-RPC mesajı bekler; terminalin boşta kalması normaldir.
Durdurmak için Ctrl+C tuşlarına basın. Örnek istemciyi denemek için ikinci bir terminal açın,
aynı sanal ortamı etkinleştirin ve bu dizinde şu komutu çalıştırın:

```sh
python ../../../02-client/client_example_python.py
```

İstemci kendi sunucusunu başlatır, sunucuyu keşfeder ve `add` ile `subtract`,
ve `greeting://World`okur. Çıktısında şu sonuçlar bulunur: `8` ve `6` ve
selamlama `Hello, World!`. Sunucu yolunu geçerli dizininizden bağımsız olarak çözümler
. İşiniz bittiğinde ilk sunucuyu ayrıca durdurun.

## Öğrendikleriniz

`MCPServer` araç şemalarını tür ipuçlarından türetir ve dinamik bir
kaynak şablonu kaydeder. Şema, bir aracın beklenen girdilerini tanımlar; kaynak
şablonu, örneğin `{name}` içinde `greeting://{name}`gibi bir değişken içerir. Bir tür
ipucu, örneğin `a: int`, beklenen Python değer türünü belirtir. SDK; keşfi,
istek üst verilerini (bir isteğe eşlik eden bilgileri)ve hataları yönetir.
Özel bir protokol akışı bağdaştırıcısı veya başlatma el sıkışması gerekmez.

Depo kök dizininden
[ortak Python test talimatlarını](../../../tests/python/README.md).
izleyin. Bu talimatlar gerçek stdio sunucusunu, her iki aracı, kaynak şablonunu,
geçersiz bağımsız değişkenleri, deterministik listeleri, önbellek ipuçlarını ve desteklenmeyen sürümleri sınar.

Kaynak örüntüsü: [resmi SDK ile ilk adımlar](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Sorun giderme

İstemci `mcp`modülünü içe aktaramıyorsa,
gereksinimleri yüklediğiniz ortamı etkinleştirin. Sunucu boşta görünüyorsa, bir istemci
stdio üzerinden istek gönderene kadar bu normaldir.

## Anlayıp anlamadığınızı sınayın

Örnek istemcinin, ilk terminalde başlattığınız sunucuya ihtiyacı var mı?
Hayır. İstemci kendi sunucu sürecini başlatır.

## Özet

Sunucu, stdio üzerinden aritmetik araçlar ve bir selamlama kaynağı sunar.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->