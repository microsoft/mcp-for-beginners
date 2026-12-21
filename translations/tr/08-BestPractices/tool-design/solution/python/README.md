# Python'da araç tasarımı

> Bu ders şu hedef sürümünü temel alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Araçları arasında bir modelin seçim yapabildiği ve bir istemcinin
onlara güvenmeden önce doğrulayabildiği bir sipariş masası oluşturun. Önce [dersin genel bakışını](../../README.md) okuyun.

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'te/Linux'ta bunun yerine `source .venv/bin/activate` ile etkinleştirin.
`requirements.txt` MCP SDK 2.3.0'ı, ayrıca Pydantic'i ve `jsonschema`
onun çözümlendiği sürümleri sabitler; böylece oluşturulan şemalar ve
`tool_pins.json` içindeki karmalar sabit kalır.

## Çalıştırın

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demo, `server.py` ve `untrusted_server.py` ile aynı süreç içinde bağlantı kurar ve
bir JSON raporu yazdırır. Bunu [beklenen çıktıyla](../../README.md#run-the-lab).
Sürüm sabitleme denetimi `All 4 tool definitions match their pins.` yazdırır ve
0 koduyla çıkar. Herhangi bir araç tanımı veya araç sırası değiştiyse 1 koduyla çıkar.

Sipariş masasını stdio üzerinden, örneğin MCP Inspector ile çalıştırmak için şunu kullanın:

```powershell
python server.py
```

Bir aracın adını, başlığını, açıklamasını, şemalarını veya ek açıklamalarını bilerek
değiştirirseniz, yeni tanımı gözden geçirin ve ardından `python pin_tools.py` yeniden yazmak için
`tool_pins.json`.

## Doğrulayın

```powershell
python -W error -m unittest -v test_tool_design
```

37 testin başarılı olmasını bekleyin. Çoğu doğrudan süreç içi bir sunucuya bağlanır. Bir test
başlatılır: `server.py` araç listesinin
yeniden başlatmanın ardından aynı olup olmadığını denetlemek için stdio alt süreci olarak iki kez çalıştırılır. Ağ testi DNS aramalarını, loopback olmayan
soket bağlantılarını ve URL getirmelerini engellerken uzak `$ref` değerlerini denetler.

Eğer `pytest` yüklüyse aynı test paketini çalıştırır:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->