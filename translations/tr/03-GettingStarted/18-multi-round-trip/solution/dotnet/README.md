# .NET ile çok turlu girdi

Bu ders şu hedefleri kapsar: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Öğrenin `InputRequiredException`, zaman sınırlı korumalı durum ve bir SDK
gerçek bir kullanıcı kararı isteyen elicitation işleyicisi. Şunları okuyun:
[kimlik ve yeniden oynatma sınırları](../../README.md#protect-continuation-state).

## Ön koşullar ve kurulum

Standart kitaplık test çalıştırıcısı için .NET SDK 10.0.404 ve Python 3.13.17 kullanın.
Bu dizinde:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ve `ModelContextProtocol.AspNetCore` sabitlenmiştir:
2.4.1, hedefi `net10.0`. SDK için destek tabanı 2.0.0'dır; bu örnek daha yeni depo hedefini kullanır.
Derleme sırasında uyarılar hata olarak değerlendirilir.

## Çalıştırın

```powershell
dotnet run --no-build -- --client
```

Şunu bekleyin: `input_required: original request has ended`. Yazın `brief` istendiğinde
ardından şunu bekleyin: `complete: brief note about MCP`ile tekrarlayın `decline`
veya `cancel`; not beklenmemelidir. SDK, durumu yankılar ve yalnızca
işleyici kullanıcının kararını döndürdükten sonra yeniden dener.

HTTP için bu sunucuyu çalışır durumda tutun:

```powershell
dotnet run --no-build -- --http
```

Başka bir terminalde:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Etkileşim aynıdır. Sunucuyu Ctrl+C ile durdurun.

## Doğrulayın

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Beş testin de geçtiğini ve aracı bekleyin. `preview_note` Testler kendi sunucularını başlatıp durdurur.
Inspector keşfi denetler; SDK istemci testleri
uçtan uca gidiş-dönüşü sınar. Şuraya bakın: [API kaynakları ve kanıtlar](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->