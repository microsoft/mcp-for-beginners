# .NET örneklerini yerel olarak test edin

Bu ders şunları hedefler [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Resmî C# SDK 2.4.1.

## Öğrenecekleriniz

Bu isteğe bağlı, orta düzey başvuru kaynağını şu içerikle birlikte kullanın
[Test etme ve hata ayıklama](../../08-testing/README.md).
Bu, kurulum süresi hariç, söz konusu dersin 45–90 dakikalık tahminine dahildir.
Örnekleri derleyecek, beş sunucuda tek bir yerel denetim çalıştıracak ve bir
araç sonucunu canlı model testinden ayırt edeceksiniz.

## Ön koşullar

Şunu tamamlayın: [.NET ile ilk sunucu](../../01-first-server/solution/dotnet/README.md).
İstemciler, araçlar ve aktarımlar hakkında bilgilerinizi tazelemek için bkz.
[Temel kavramlar](../../../01-CoreConcepts/README.md).
Tam bir depo klonu, PowerShell 7 ve
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(çalışma zamanı 10.0.15). Yalnızca çalışma zamanı örnekleri derleyemez.

SDK yüklü değilse `PATH`değerini `DOTNET_HOST_PATH` çalıştırılabilir dosyasına, `dotnet`
değerini de `DOTNET_ROOT` kurulum dizinine ayarlayın.

## Denetim nasıl çalışır?

Bir *hızlı test* birkaç temel işlemi uçtan uca denetler. Bu test
derlenmiş Debug derlemelerini (DLL dosyalarını)başlatır, her sunucunun özelliklerini keşfeder ve
araçlarını çağırır. Yerel bir taklit, model isteğine yanıt verir; bulut
kimlik bilgileri gerekmez.

## Derleme ve çalıştırma

### 1. adım: Örnekleri derleyin

Depo kök dizininden şu PowerShell bloğunu çalıştırın:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### 2. adım: Hızlı testi çalıştırın

Aynı terminalde şunu çalıştırın:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Başarılı bir çalıştırmanın son iki satırı şöyledir:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell bir SDK bulamazsa `& $dotnet --list-sdks` komutunu çalıştırın ve
`10.0.404`öğesini arayın. Bir DLL eksikse 1. adımı depo kök dizininden yeniden çalıştırın:
çalıştırıcı `bin/Debug/net10.0`Release derlemesini değil, dosyasını arar.

## Testlerin kapsamı

İstemci şu sürümü ister: `2026-07-28` daha eski bir sürüme geri dönmez.
Her sunucunun neleri desteklediğini öğrenmek için `server/discover` kullanır, `tools/list`
araçlarını listelemek için, `tools/call` her birini çağırmak için. Testler ayrıca şunları da denetler:
sonuç türleri, önbellek bilgileri, yinelenebilir sıralama ve desteklenmeyen
sürüm hatası (`-32022`). HTTP istekleri kendi yönlendirme bilgilerini taşır;
eski bir başlatma el sıkışmasına veya oturum başlığına ihtiyaç duymazlar.

Aritmetik birim testleri, asal sayılar ve sıfıra bölme dahil olmak üzere hesap makinesini doğrudan denetler. Temel istemci şunu yazdırmalıdır:
ve sıfıra bölme. Temel istemci `Result: Sum 4`yazdırmalıdır. Şu
model istemcisi için taklit, `add`çağrısı yapılmasını ister; etkileşimli onay olmadan
istemci, çağrıyı MCP sunucusuna göndermeden önce reddeder.

Çalıştırıcı ayrıca gerçek `02-client/client_example_csharp.cs`
öğesini geçici bir projede derler ve gerçek stdio sunucusuna karşı çalıştırır.

Üç sözleşme denetimi, SDK'da sürüm yükseltmesiyle değişebilecek davranışları sabitler.
Her biri işlem içi bir sunucu ve istemci çalıştırır ve aktarım üzerindeki JSON'u okur:

- **Protokol sabitlemesi.** şu değere `McpClientOptions.ProtocolVersion` ayarlanmış bir istemci
  `2026-07-28` bu sürümü her istekteki `_meta`alanında gönderir. Yalnızca
  sürümünü destekleyen `2025-11-25`bir sunucuya karşı çalıştırıldığında geri dönüş yapmak yerine başarısız olur.
  `initialize`.
- **Boş değer alabilen yapılandırılmış çıktı.** Bir `null` üyesi, araç çıktısının
  şemasında zorunlu kılınmışsa `null`olarak yazılır ve skaler bir `null` sonuç
  kabul edilir. Buna izin vermeyen bir şema `null` bunu reddeder.
- **Açıklamalı içerik.** İçerik `annotations` (hedef kitlesi ve önceliği) ile
  kaynak bağlantısı `icons` gidiş dönüşte korunur. Bilinmeyen bir hedef kitle rolü reddedilir.

Boş değer alabilen ve açıklamalı içerik denetimleri C# SDK 2.4.0'da başarısız olur; bu sürüm
zorunlu `null` üyeleri düşürmüş ve açıklamalı içerik için `-32603` döndürmüştür. 2.4.1 sürümü
her iki sorunu da giderdi.

Bu sunucular araçları duyurur; kaynakları veya istemleri duyurmaz. Test paketi
canlı bulut çağrılarını, Docker'ı, dağıtımı, etkileşimli düzenleyicileri veya yerel
önceden derlemeyi (bağımsız bir yürütülebilir dosya derlemeyi).
denetlemez. Kimlik bilgileri veya ücretli hizmetler gerekmez.

## Inspector CLI denetimleri

Tek tek bir sonucu kendiniz incelemek için Node.js 26.14.0 LTS ve
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
kullanın. Bu isteğe bağlı adım, SDK testlerinden ayrıdır.

Şunu iletin: `--protocol-era modern` bu dersin protokolünü test etmek için. Bir
derlenmiş DLL'yi başlatın; `dotnet run` böylece derleme çıktısı bağlantıda görünmez.
Kayıt defterinizde sabitlenmiş Inspector sürümü yoksa daha eski bir sürüm yerine eşleşen kaynak sürümünü kullanın.
Kayıt defterinizde sabitlenmiş Inspector sürümü yoksa daha eski bir sürüm yerine eşleşen kaynak sürümünü kullanın.

Şunu izleyin: [Inspector kaynak kodundan derleme kılavuzu](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
sürüm denetimine kadar. Bu PowerShell oturumunda, `$inspector` şu değişkende
derlenmiş CLI dosyasının mutlak yolu tutulur. Bu deponun kök dizinine dönün,
ardından ilk sunucunun araçlarını listeleyip `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

çağrısını yapın. Liste şunları içerir: `add`; çağrı metin `Sum 6`döndürür. HTTP için önce HTTP örneğini başlatın ve çalıştırılabilir dosya ile DLL bağımsız değişkenlerini
ile değiştirin.
`http://127.0.0.1:3001/mcp --transport http`Araç adı `add_numbers`;
; sonuç metni `6`olur. CLI'nin JSON çıktısı araç verilerini şu öğe içinde sarar: `result`.
Bu komutlar etkileşimli Inspector kullanıcı arayüzünü denetlemez.

## Yerel bağımlılık taraması

Projeleri ve bağımlı oldukları paketleri denetlemek için aynı
PowerShell oturumunu 1. adımda olduğu gibi kullanın:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Tarayıcı çıktısını çıkış koduyla birlikte okuyun. Başarılı bir komut yine de
güvenlik açığı bulunan paketler bildirebilir; erişilemeyen bir uyarı kaynağı
temiz tarama anlamına gelmez.

## Anladıklarınızı kontrol edin

Taklit edilmiş model çağrısı aracı neden çalıştırmıyor? Test, etkileşimli onay olmadan
çalışır; bu nedenle istemci önerilen çağrıyı reddeder.

## Özet ve sonraki adım

Yerel denetimler, canlı bir modeli çağırmadan gerçek bir istemciyi örneklere bağlar.
Şuraya dönün: [Test etme ve hata ayıklama](../../08-testing/README.md) kendi sunucunuz için
bir denetim seçin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->