# Python'da çok turlu girdi

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yanıt döndürmeyi öğrenin `input_required`, durumu koruyun, kullanıcı kararı alın ve
durumun tam bir yansımasıyla yeniden deneyin. Dersin
[kimlik ve yeniden oynatma sınırlarını okuyun](../../README.md#protect-continuation-state).

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta ise şu komutla etkinleştirin: `source .venv/bin/activate` yerine.
Sabitlenen sürümler: MCP SDK 2.3.0, Uvicorn 0.54.0 ve httpx2 2.17.0.
SDK'nın desteklediği en düşük sürüm 2.0.0'dır; bu örnek daha yeni depo hedefini kullanır.

## Çalıştırın

```powershell
python -W error client.py
```

Şunu bekleyin: `input_required: original request has ended`. Şunu yazın: `brief` istendiğinde
ardından şunu bekleyin: `complete: brief note about MCP`. Şununla tekrarlayın: `decline`
veya `cancel`; not beklemeyin. İstemci hiçbir zaman izni otomatik olarak sağlamaz.

HTTP için bu sunucuyu çalışır durumda tutun:

```powershell
python -W error server.py --http
```

Aynı ortamı kullanan başka bir terminalde:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Etkileşim aynıdır. Sunucuyu Ctrl+C ile durdurun.

## URL modu laboratuvarını çalıştırın

`url_server.py` şunu sunar: `demo_forecast`, uydurma bir API anahtarını
kendine ait bir loopback sayfasında toplar. `url_client.py` tam URL'yi gösterir, tarayıcıyı açmadan önce sorar, URL'yi kendisi hiçbir zaman getirmez ve özgün çağrıyı
sonucu almak üzere yeniden dener. Önce
şunu okuyun:
[dersin adım adım açıklaması](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Şunu yazın: `open`, sayfada şu kimlikle oturum açın: `local-process`, şu örnekteki gibi bir anahtar girin:
`demo-key-12345`, ardından terminalde Enter tuşuna basın. Şunu bekleyin:
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Şunu yazın: `decline` yerine URL'yi görmek için:
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Tarayıcı açmak yerine URL'yi yazdırmak için `--no-browser` ekleyin.

HTTP için `python -W error url_server.py --http` çalışır durumda tutun, ardından şunu çalıştırın:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Sayfada şu kimlikle oturum açın: `local-alice`, bu istemcinin gönderdiği kimlik.

Her iki istemci de tanımadıkları bir `resultType` öğesini,
tamamlanmış saymak yerine reddeder; bkz.
[Harekete geçmeden önce resultType değerini kontrol edin](../../README.md#check-resulttype-before-you-act).

## Doğrulayın

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Beş protokol testinin geçtiğini, `Ran 27 tests` URL modu için `OK` ile
ve `resultType` testleri için ve `preview_note` aracını bekleyin.
Testler kendi sunucularını başlatıp durdurur ve başlamadan önce her HTTP sunucusunun yanıt vermesini bekler.
Inspector, keşfi denetler; SDK istemci testleri ise tüm gidiş-dönüşü sınar.
Şuraya bakın: [API kaynakları ve kanıtlar](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->