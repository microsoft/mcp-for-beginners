# Temel Hesap Makinesi MCP Hizmeti

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) resmî C# SDK 2.4.1.

Bu hizmet, Model Context Protocol üzerinden temel hesap makinesi işlemleri sunar (MCP). MCP uygulamalarını öğrenen yeni başlayanlar için basit bir örnek olarak tasarlanmıştır.

Daha fazla bilgi için bkz. [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Öğrenecekleriniz

Bir ana bilgisayarı yerel hesap makinesine bağlayıp bir araç sonucunu inceleyin.

## Ön koşullar ve otomatik testler

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (çalışma zamanı 10.0.15). Tam bir depo kopyasından, şu adımları izleyin: [.NET test yönergeleri](../../tests/dotnet/README.md) örneği derlemek, aritmetik birim testlerini ve katı bir `2026-07-28` stdio duman testini çalıştırmak için.
Şu dersi inceleyin: [ilk sunucu dersi](../../01-first-server/README.md).

SDK; keşif, istek başına meta veriler ve sonuç zarflarını yönetir. Duman testi her aracı çağırır ve sıfıra bölmenin bir araç hatası döndürdüğünü doğrular.

## Özellikler

Bu hesap makinesi hizmeti aşağıdaki özellikleri sunar:

1. **Temel Aritmetik İşlemler**:
   - İki sayıyı toplama
   - Bir sayıyı diğerinden çıkarma
   - İki sayıyı çarpma
   - Bir sayıyı diğerine bölme (sıfıra bölme denetimiyle)

## Yapılandırma

Yeni bir Copilot oturumu için, aşağıdaki dersi izleyerek [VS Code dersi](../../04-vscode/README.md)
bir **Command (stdio)** sunucusu ekleyin. Şunu kullanın: `dotnet run --project` ardından
şuraya giden mutlak yolu `03-GettingStarted/samples/csharp/src/calculator.csproj`
deponuzda. Yol boşluk içeriyorsa tırnak içine alın.

Aşağıdaki düzenleyici tarafından yönetilen yapılandırma, kullanımdan kaldırılmış Local
test düzeneği içindir. Bu düzeneğin girdi istemi Copilot'a iletilemez. Yeniden kullanmadan önce
[yapılandırma başvurusuna](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bakın.

1. **Eski bir MCP sunucusunu yapılandırma**:
   - Çalışma alanınızı VS Code'da açın.
   - Bir `.vscode/mcp.json` dosyasını çalışma alanı klasörünüzde oluşturarak MCP sunucularını yapılandırın. Örnek yapılandırma:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - GitHub depo kökünü girmeniz istenecek; bu kök, şu komuttan alınabilir: `git rev-parse --show-toplevel`.

## Hizmeti Kullanma

Hizmet, MCP protokolü üzerinden aşağıdaki API uç noktalarını sunar:

- `add(numberA, numberB)`: İki sayıyı toplar
- `subtract(numberA, numberB)`: İkinci sayıyı birinciden çıkarır
- `multiply(numberA, numberB)`: İki sayıyı çarpar
- `divide(numberA, numberB)`: İlk sayıyı ikinci sayıya böler (sıfır denetimiyle)
- `is_prime(number)`: Bir sayının asal olup olmadığını denetler

## VS Code'da Github Copilot Chat ile test etme

1. MCP protokolünü kullanarak hizmete bir istek göndermeyi deneyin. Örneğin, şunları sorabilirsiniz:
   - "5 ile 3'ü topla"
   - "10'dan 4'ü çıkar"
   - "6 ile 7'yi çarp"
   - "8'i 2'ye böl"
   - "37854 asal mı?"
2. Copilot'ta yapılandırılmış hesap makinesi sunucusunun araçlarını seçin. Aracın çalıştığını doğrulamak için
   araç çağrısı ayrıntılarını ve sonucu inceleyin.


## Konteynerleştirilmiş Sürüm

Önceki çözüm, .NET SDK yüklüyse ve tüm bağımlılıklar hazırsa harikadır. Ancak çözümü paylaşmak veya farklı bir ortamda çalıştırmak istiyorsanız konteynerleştirilmiş sürümü kullanabilirsiniz.

1. Docker'ı başlatın ve çalıştığından emin olun.
1. Bir terminalden klasöre gidin `03-GettingStarted\samples\csharp\src` 
1. Hesap makinesi hizmeti için yerel bir Docker imajı oluşturmak üzere şunu çalıştırın:
   ```bash
   docker build -t mcp-calculator .
   ``` 

İmajı yayımlamak isteğe bağlıdır ve bir kayıt defteriyle uygun erişim gerektirir.
Yerel örnekte yükleme gerekmez.

## Eski yapılandırmayla Docker Sürümünü Kullanma

Aşağıdaki `servers` ve `envFile` örnek düzenleyici tarafından yönetilir ve yerel bir Copilot yapılandırması değildir. Yeni bir Copilot oturumu için, bunun yerine
komutunu ekleyin
`docker run --rm -i mcp-calculator` şunu kullanarak: **MCP: Add Server** .

1. Şu `.vscode/mcp.json` dosyasında sunucu yapılandırmasını aşağıdakiyle değiştirin:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Şu `--rm` bayrağı, kapsayıcı durduktan sonra kaldırır; `-i` ise
   MCP iletileri için standart girdiyi açık tutar. Son bağımsız değişken yerel imajdır.

## Docker Sürümünü Test Etme

Eski, düzenleyici tarafından yönetilen yapılandırmada sunucuyu şu
**Başlat** eylemini kullanarak başlatın. Bir Copilot oturumunda bunun yerine yapılandırılmış komutu kullanın.
Ardından hesap makinesinden bir işlem yapmasını isteyin ve araç sonucunu inceleyin.

## Sorun Giderme

Sunucu başlamazsa proje yolunu ve seçili .NET SDK'sını denetleyin.
Konteyner seçeneği için Docker'ın çalıştığını ve yerel imajın
başarıyla oluşturulduğunu doğrulayın.

## Anladıklarınızı kontrol edin

Docker komutu neden `-i`kullanıyor? Bu, MCP iletileri için standart girdiyi açık
tutar.

## Özet

Yerel hesap makinesi, stdio üzerinden aritmetik ve asal sayı denetimi araçları sunar.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->