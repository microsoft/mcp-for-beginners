# .NET ile durumsuz çekirdek

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gerçek keşfi, istek başına meta verileri, açık tanıtıcıları ve replikalar arası
yetkilendirmeyi öğrenin. HTTP kipini çalıştırmadan önce [dersi ve yalnızca yerel kimlik uyarısını](../../README.md)
okuyun.

## Ön koşullar ve kurulum

Standart kitaplık test çalıştırıcısı için .NET SDK 10.0.404 ve Python 3.13.17 kullanın.
Bu dizinde:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ve `ModelContextProtocol.AspNetCore` şu sürüme sabitlenmiştir:
2.4.1 sürümünü kullanır ve hedefi `net10.0`. SDK desteğinin alt sınırı 2.0.0'dır; bu örnek
daha yeni depo hedefini kullanır. Derleme, uyarıları hata olarak değerlendirir.

## Çalıştırın

```powershell
dotnet run --no-build -- --client
```

Şunları bekleyin: `Discovered 2026-07-28`ifadesini, her iki aracın adını ve şu içeriği barındıran bir sonucu `guide`.
İstemci revizyonu sabitler ve eski sürüme geri dönüş yapmadan gerçek keşif gerçekleştirir.

HTTP için bu sunucuyu çalışır durumda bırakın:

```powershell
dotnet run --no-build -- --http
```

Başka bir terminalde:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Şunu içeren bir JSON sonucu bekleyin: `guide`. Testler, oluşturma işleminin ve
devam işleminin farklı replikalarda gerçekleştiğini doğrular. Sunucuyu Ctrl+C ile durdurun.

## Doğrulayın

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Beş testin başarıyla geçtiğini ve iki aracın listelendiğini bekleyin. Testler kendi
sunucularını başlatıp durdurur. API kaynak bilgisi ve kanıt sınırlamaları [derste açıklanmıştır](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->