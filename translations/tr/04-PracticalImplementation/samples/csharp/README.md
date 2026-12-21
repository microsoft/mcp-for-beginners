# C# HTTP üzerinden hesap makinesi

Bu ders şunları hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) resmî C# SDK 2.4.1.

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) ve deponun tam bir klonunu. SDK, yazılım geliştirmek için kullanılan araç ve
kitaplıklardan oluşur. Otomatik test,
Modül 03 ile bir yardımcı işlevi paylaştığından yalnızca bu dizini kopyalamak yeterli değildir.

Bu, [uygulamalı uygulama dersindeki](../../README.md),
kurulum ve indirmeler hariç tahmini 60–120 dakikalık seçeneklerden biridir. Önce
[ilk sunucu](../../../03-GettingStarted/01-first-server/README.md) dersini
tamamlayın ve bir .NET projesini nasıl çalıştıracağınızı öğrenin.
Hesap makinesini HTTP üzerinden çalıştıracak, araçlarını çağıracak ve uzaktan erişim için gereken
ek denetimleri belirleyeceksiniz.

Standart giriş//çıkış üzerinden (`stdio`)başlatılan bir sunucudan farklı olarak bu örnek
yerel olarak HTTP üzerinden dinleme yapar. Bir ağ aktarımının kullanılması, sunucuyu uzaktan erişime
güvenli hâle getirmez.

Bu `src/Calculator` proje, önceki örneğin aritmetik araçlarını yeniden kullanır
ve şunları ekler `next_five_prime_numbers`. HTTP isteklerini işlemek için `ModelContextProtocol.AspNetCore`
kullanır. Asal sayı denetimi yardımcısı, araç olarak kullanıma
sunulmak yerine özeldir. Asal sayı aracı 1.000.000'a kadar başlangıç değerlerini kabul eder;
daha büyük değerler araç hatası döndürür. Negatif girdilerde aramaya 2'den başlanır.
Her istek en fazla 1.000 adayı denetler ve iptali destekler; böylece
aşırı büyük girdiler sınırsız bir aramaya yol açamaz.

Bu [Aspire](https://aspire.dev/get-started/what-is-aspire/) projeleri
yerel sunucuyu düzenler ve bir pano sağlar. Hesap makinesini doğrudan çalıştırmak için Aspire
gerekli değildir.

Keşif, istemcinin sunucunun hangi özellikleri desteklediğini öğrenmesini sağlar. SDK,
keşfi ve birbirinden bağımsız istekleri yönetir: her istek protokol ayrıntılarını ve gerekli HTTP
üstbilgilerini `Mcp-Method`/`Mcp-Name` taşır. Üstbilgi, bir HTTP isteğine
eklenen bilgidir. Geçerli protokol, bağlantı düzeyinde bir
oturum oluşturmaz.

## Azure olmadan derleyin ve test edin

Depo kök dizininden:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testler aritmetiği denetler ve makinenizde kalan döngüsel HTTP üzerinden resmî bir SDK istemcisi
kullanır. Sunucuyu keşfeder, tüm araçları listeler ve çağırır, hataları ve HTTP üstbilgilerini
denetler. Ayrıca istemcinin bir sonucu yeniden kullanıp kullanamayacağını açıklayan önbellek alanlarını
da denetler. Sunucu, kaynakları veya istemleri kullanıma
sunmaz.

Test paketi doğrudan `Calculator` başlatır, ardından Aspire AppHost'u başlatır ve
denetimleri ona atanmış HTTP adresi üzerinden tekrarlar.

Taşınabilir bir SDK kullanıyorsanız, `DOTNET_HOST_PATH` değerini yürütülebilir dosyasına, `DOTNET_ROOT` değerini kurulum dizinine ayarlayın ve bu dizini geçerli işlemin `PATH`değişkeninin başına ekleyin. Aspire'ın alt işlemleri `dotnet`; `DOTNET_ROOT` tek başına SDK yürütülebilir dosyasını seçmez. Makine genelindeki ayarı değiştirmeyin. `PATH`.

Beklenen özet:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Hesap makinesini Aspire olmadan çalıştırmak için bu dizinden şu komutu kullanın:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Varsayılan adres `http://127.0.0.1:5058/mcp`. Sunucu yalnızca
yapılandırılmış yerel Host adlarını ve adreslerini kabul eder. Bir `Origin` üstbilgisi, tarayıcı isteğini başlatan sayfanın
şemasını, ana bilgisayarını ve bağlantı noktasını tanımlar. Bir istek
üstbilgisini içermeyebilir; `Origin`içeriyorsa isteğin şeması ve
adresiyle eşleşmelidir. Bu, kimlik doğrulaması olmayan yerel bir demodur. Uzaktan dağıtımdan önce
yetkilendirme ve
uygun bir kaynak ilkesi ekleyin. Şunu `AllowedHosts` dağıtım ana bilgisayar adınıza
ayarlayın; `*`.

sunucuyu durdurmak için test sırasında terminali açık tutun ve Ctrl+C tuşlarına basın. Bağlantı noktası
kullanımdaysa diğer işlemi durdurun veya farklı bir döngüsel bağlantı noktası yapılandırın; ardından
istemcinizde de aynı bağlantı noktasını kullanın. Derleme bir SDK hatası verirse
gerekli SDK'yı `dotnet --list-sdks` kontrol edin.

## Sunucuyu yerel olarak başlatın

1. Bir terminalde `04-PracticalImplementation/samples/csharp` dizinine gidin.
1. Sunucuyu başlatmak için şu komutu çalıştırın:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Bu `http` profili HTTPS sertifikası gerektirmez. Bunun yerine varsayılan `https` profili kullanmak için önce .NET geliştirme sertifikasına şu komutla güvenin: `dotnet dev-certs https --trust`.

1. Terminalde yazdırılan oturum açma bağlantısını kullanarak Aspire panosunu açın.
   « **Kaynaklar** » listesinde, `calc-mcp`öğesinin uç nokta URL'sini not edin. Bağlantı noktası
   tek başına çalışan sunucunun bağlantı noktasından farklı olabilir.

   ![Çalışan hesap makinesini ve uç noktasını gösteren Aspire panosunun ekran görüntüsü.](../../../../../translated_images/tr/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## MCP Inspector ile Streamable HTTP'yi test edin

Şunu kullanın: [Node.js 26.14.0](https://nodejs.org/) ve
[kaynak kodundan derlenmiş Inspector CLI'ı](../../README.md#inspector-cli-setup).
Tek başına çalışan hesap makinesi çalışırken ikinci bir PowerShell terminali açın,
`INSPECTOR_CLI` kurulumda açıklandığı şekilde ayarlayın ve şu komutu çalıştırın:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Listelemede beş araç bulunur; asal sayı çağrısı şu sonucu döndürür: `[11,13,17,19,23]`.
Gerçek pano uç noktasını kullanın ve sonuna `/mcp` Aspire'ı test ediyorsanız
ekleyin. Bağlantı başarısız olursa sunucunun çalıştığını ve
bağlantı noktasının eşleştiğini doğrulayın.

## VS Code'da GitHub Copilot Chat ile test edin

Tek başına çalışan sunucu açıkken VS Code'da Copilot çalışma ortamını seçin.
Şunu çalıştırın: **Sohbet: Özelleştirmeleri Aç**, seçeneğini seçin, **MCP Sunucuları'nı**, ve ardından **Sunucu Ekle'yi**.
seçin. Bir HTTP sunucusu seçip şu adresi girin: `http://127.0.0.1:5058/mcp`. Sunulduğunda
çalışma alanı kökü `.mcp.json` hedefini veya **Genel** >
**Copilot Genel** hedefini kişisel yapılandırmanız için seçin.

Alternatif olarak bu girdiyi çalışma alanı kökündeki `mcpServers` nesneye
`.mcp.json` veya Copilot kullanıcı yapılandırmanıza ekleyin. Mevcut girdileri koruyun;
dosya konumları ve kurulum için [yapılandırma başvuru belgesine](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bakın:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Daha eski `.vscode/mcp.json` düzenleyici tarafından yönetilen `servers` biçimini
yerel uyumluluk için kullanır; uygun tanımlar Copilot'a iletilebilir, ancak
Copilot çalışma ortamı bu dosyayı doğrudan okumaz.

Sohbette "6780'den sonraki 3 asal sayı" diye sorun ve istenirse araç çağrısını
onaylayın. Döndürülen değerleri kontrol edin: araç beş asal sayı döndürür, bu nedenle
asistan ilk üçünü seçmelidir. Araç kullanılamıyorsa sunucunun çalıştığını doğrulayın ve
sunucunun durumunu **MCP Sunucuları'nda**.
inceleyin. Yalnızca bir yapılandırma eklemek, araç çağrısının çalıştığını doğrulamaz.
Ayrıca 111'den sonraki yedi asal sayıyı sorabilir veya 24 şekerin üç çocuk arasında
eşit olarak nasıl paylaştırılacağını sorup asistanın hangi araçları kullandığını inceleyebilirsiniz.

## Azure'a dağıtımı değerlendirin

Yerel testler Azure'a dağıtım yapmaz veya canlı bulut çağrılarını denemez. Dağıtım
ücretlere neden olabilir. Bu demoyu herkese açık hâle getirmeden önce yetkilendirmeyi yapılandırın
ve bulut davranışını ayrıca doğrulayın.

Dahil edilen `azure.yaml` dosya, Azure Container Apps dağıtımını açıklar; ancak
yerel örnek uzaktan kimlik doğrulama veya yetkilendirme sağlamaz.
Örneği olduğu gibi yayımlamayın veya örnek bir dağıtım URL'sini kendinizinkiymiş gibi kullanmayın. Şu yönergeleri izleyin:
uzak dağıtım [kontrol listesi;](../../README.md#secure-a-remote-deployment),
erişim denetimlerini yapılandırıp doğrulayın ve kaynakları sağlamadan önce
temizleme işlemlerini planlayın.

## Sırada ne var?

**Kontrol edin::** Bir HTTP adresi, bir arayanın bu araçları kullanmasına izin verir mi? Hayır.
HTTP istekleri taşır; uzaktan erişilebilen bir sunucunun ayrıca arayanların kimliğini doğrulaması ve
işlemlerine yetki vermesi gerekir.

HTTP sunucusu aritmetik araçlarını yerel olarak kullanıma sunar; HTTP tek başına bunları uzaktaki kullanıcılar için güvenli hâle getirmez.
Şuraya dönün: [ders alıştırması](../../README.md#exercise)
veya şu bölüme geçin: [en iyi uygulamalar](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->