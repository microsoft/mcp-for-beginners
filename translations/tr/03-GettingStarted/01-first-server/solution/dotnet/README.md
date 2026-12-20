# .NET ile ilk sunucu

Bu ders, [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) resmî C# SDK 2.4.1 sürümünü hedefler.

Bir toplama aracı sunan yerel bir .NET sunucusu çalıştırın.

## Öğrenecekleriniz

Sunucuyu stdio üzerinden başlatıp aracını inceleyin.

## Ön koşullar

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (çalışma zamanı 10.0.15). Inspector 2.18.0 için [Node.js 26.14.0 LTS](https://nodejs.org/).
Aşağıdaki komutları bu dizinden çalıştırın.
Şu konuyu gözden geçirin: [ilk sunucu dersi](../../README.md).

SDK; `server/discover`, istek başına sürüm ve özellik meta verilerini ve `resultType` alanlarını yönetir. Otomatik test, protokol sürümünü sabitler; böylece sessizce daha eski bir el sıkışma sürümüne dönemez.

## -1- Bağımlılıkları yükleyin

```bash
dotnet restore
```

## -2- Örneği çalıştırın

```bash
dotnet run
```

Sunucu stdio aktarımını kullanır: stdin üzerinden bir istemci bekler ve günlük iletilerini stderr'e yazar. Durdurmak için `Ctrl+C` tuşuna basın.

## -3- Örneği test edin

Inspector sunucunun kendi kopyasını başlatır; bu nedenle 2. adımdakini çalışır durumda tutmanız gerekmez. Aşağıdaki komutu çalıştırın:

Önce derleyin, ardından protokole paket geri yükleme veya derleme çıktısının karışmaması için derlenmiş sunucuyu başlatın:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Bu işlem, örneği test etmenize olanak tanıyan görsel bir arayüze sahip web sunucusunu başlatmalıdır.

Sunucu bağlandıktan sonra araçları listelemeyi deneyin ve `add`argümanları 2 ve 4 olan `Sum 6` komutunu çalıştırın; sonuçta

### CLI modunda test

Aşağıdaki komutu çalıştırarak doğrudan CLI modunda başlatabilirsiniz:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Liste şunları içermelidir: `add` ve onun tamsayı argümanları `a` ve `b`. Tam
yanıtlar, `resultType`, `ttlMs`gibi protokol alanlarını ve
`cacheScope`alanını içerir. Sunucu günlükleri stderr'de de görünebilir.

> [!NOTE]
> C# yöntemi çağrılır `Add`, ancak MCP C# SDK'si araç adlarını snake_caseolarak yayımlar; bu nedenle araç `add`.

Bir aracı çağırmak için şunu yazın:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Araç sonucu şunu içermelidir: `Sum 3`.

> [!TIP]
> Şununla ilgili daha fazla bilgi edinin: [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Otomatik protokol testi

Depoyu tümüyle klonladıktan sonra şu adımları izleyin: [.NET test yönergeleri](../../../tests/dotnet/README.md). Bu yönergeler sunucuyu derler ve keşfi, araç listelemeyi, `add`ve desteklenmeyen bir protokol sürümünün reddedilmesini denetler.

npm kayıt defterinizde sabitlenmiş Inspector sürümü yoksa bağlantı verilen
test yönergelerinde, kaynak koddan nasıl derleneceği açıklanır. Şunu kullanmaya devam edin:
`--protocol-era modern` CLI'nin eski varsayılanına dönmesini önlemek için

## Sorun giderme

Inspector sunucuyu başlatamıyorsa şunları denetleyin: `dotnet build` tamamlandı mı ve
derlenmiş DLL yukarıda gösterilen yolda mevcut mu.

## Anladıklarınızı sınayın

Inspector'ı başlatmadan önce neden derleme yapmalısınız? Derlenmiş sunucuyu başlatmak,
derleme çıktısının stdio protokol akışına karışmasını önler.

## Özet

Inspector sunucuyu başlatır ve stdio üzerinden toplama aracını çağırır.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->