# Python'da durum bilgisi tutmayan çekirdek

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Keşfi, çağrı başına meta verileri, açık tanıtıcıları ve replikalar arası
yetkilendirmeyi öğrenin. [dersi ve yalnızca yerel kimlik uyarısını](../../README.md)
HTTP kipini çalıştırmadan önce okuyun.

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde bir sanal ortam oluşturup etkinleştirin,
ardından sabitlenmiş tam sürümleri yükleyin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta, şu komutla etkinleştirin: `source .venv/bin/activate` yerine.
Sabitlenen sürümler MCP SDK 2.3.0, Uvicorn 0.54.0 ve httpx2 2.17.0'dır.
SDK'nın destek tabanı 2.0.0'dır; depo hedefi 2.3.0'dır.

## Çalıştırın

```powershell
python -W error client.py
```

Şunun keşfedilmesini bekleyin: `2026-07-28`, kasıtlı olarak desteklenmeyen
sürümün reddedilmesini (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`ve
`Documents: guide`. Her iki STDIO çağrısı da replikayı bildirir `stdio`.

HTTP için bu sunucuyu çalışır durumda bırakın:

```powershell
python -W error server.py --http
```

Aynı ortamı kullandığınız başka bir terminalde:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Oluşturma ve devam ettirme işlemlerinde farklı replikalar görmeyi ve `Documents: guide`.
Sunucuyu Ctrl+C ile durdurun.

Ağ geçidi, abonelik
onayları da dahil olmak üzere yanıt parçalarını anında iletir. Yalnızca `subscriptions/listen` için okuma zaman aşımı yoktur; sıradan
çağrılar beş saniyelik bir üst akış zaman aşımını korur. Ağ geçidi, aşağı akış yanıtı akışı sona erdiğinde üst akış yanıtını kapatır. Bkz.
değişiklik olayları ve yeniden dinlemeye ilişkin [3.19. ders](../../../19-subscriptions/README.md)
; bu sepetin kataloğu değişmez.
Açık sunucu sürümü, önerilen yanıt kimliği
meta verilerini sağlar. Bu kimlik, eğitim amaçlı kimlik bilgisinin yerini hiçbir zaman almaz.

## Doğrulayın

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Beş testin geçmesini ve iki aracın listelenmesini bekleyin. Testler kendi
sunucularını başlatıp durdurur. API köken bilgisi ve kanıt sınırları [derste yer alır](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->