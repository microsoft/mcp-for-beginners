# Python araçlarını şemalarla kaydetme

Bu ders şu sürümü hedefler: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir aracın bağımsız değişkenlerini tanımlayan ve doğrulayan düşük seviyeli bir Python sunucusu çalıştırın.
Şema, beklenen bağımsız değişken adlarını ve türlerini tanımlar.

## Öğrenecekleriniz

Bir aracı şemayla kaydedin ve bir MCP istemcisinden çağırın.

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
İstemci, düşük seviyeli stdio sunucusunu başlatır ve şunu çağırır: `add(5, 3)`.
Çıktı şunları listeler: `add` aracını; sonuç içeriği ise şunu içerir: `8.0`.

## Öğrendikleriniz

`tools/schema.py` Pydantic kullanarak giriş modelini tanımlar; Pydantic, bir Python veri
doğrulama kitaplığıdır;
`tools/add.py` şemayı ilgili işleyiciyle eşleştirir. Sunucu,
tam şemayı `model_json_schema()` elle, bilgi kaybına yol açacak şekilde yeniden oluşturmadan sunar.
SDK `on_*` işleyicilerini kaydeder ve geçersiz girdiler için araç hataları döndürür.

Şuradan çalıştırın: [paylaşılan Python testlerini](../../../tests/python/README.md) şuradan
depo kök dizininde. Bu testler keşfi, geçerli ve geçersiz çağrıları, liste
kararlılığını ve istemcinin bu dizin dışından çalıştırılmasını doğrular.

Kaynak örüntüsü: [resmî düşük seviyeli sunucu kılavuzu](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Sorun giderme

Python şunu içe aktaramıyorsa: `mcp` veya `pydantic`, sanal ortamı etkinleştirin ve
yeniden çalıştırın `python -m pip install -r requirements.txt` bu dizinden.

## Anladıklarınızı sınayın

Eksiksiz bir giriş şeması neden sağlanmalı? Bu, istemcilere aracın hangi bağımsız değişkenleri
kabul ettiğini bildirir ve doğrulamayı destekler.

## Özet

Sunucu, araç bağımsız değişkenlerini bir şemaya göre doğrular ve her çağrıyı işler.

## Sırada ne var

Şuraya dönün: [ileri düzey sunucu dersi](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->