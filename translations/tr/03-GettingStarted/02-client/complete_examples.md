# Bağımsız MCP istemcisi örnekleri

Bu ders [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu bağımsız örnekler, [istemci öğreticisini](./README.md).
Bir istemcinin sunucuyu nasıl keşfettiğini ve araçlarını nasıl çağırdığını görmek için bir dil seçin.
Örneklerin tümü aynı işlemleri sunmaz.

## Öğrenecekleriniz

Aktarımı belirleyin, istemciyi başlatın ve araç sonuçlarını inceleyin.

## Ön koşullar

Şu dersleri tamamlayın: [ilk sunucu](../01-first-server/README.md) ve
[ilk istemci](./README.md) dersleri. Dil çalışma ortamını ve
seçtiğiniz örnek için listelenen bağımlılıkları yükleyin. Java, önceden
çalışan bir sunucuya bağlanır; diğer örnekler sunucularını standart girdi ve
çıktı (stdio).

## Kullanılabilir istemciler

### 1. Java İstemcisi (`client_example_java.java`)

- **Aktarım**: Akışlanabilir HTTP
- **Hedef sunucu**: `http://127.0.0.1:8080/mcp`
- **Özellikler**:
  - Modern keşif ve sunucu yetenekleri
  - Araç listeleme
  - Hesap makinesi işlemleri (toplama, çıkarma, çarpma, bölme, yardım)
  - Araç sonuçlarını yazdırır

**Çalıştırmak için:**

Dosyada `SDKClient` tanımlanır ve resmî modern Java SDK 2.2.0 kullanılır.
Önce Java ilk sunucusunu başlatın, ardından bu bağımsız kopyayı Java 25
ve Maven 3.9.16 kullanarak bu dizinden derleyin. Bu PowerShell örneği, çözümün kaynak dosyasının üzerine yazmadan geçici bir
çıktı dizini kullanır:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

İşiniz bittiğinde yalnızca bu geçici dizini silin.
Çıktıda kullanılabilir araçlar ile hesap makinesi
işlemlerinin ve yardım aracının sonuçları yer alır.

### 2. C# İstemcisi (`client_example_csharp.cs`)

- **Aktarım**: Stdio (Standart Girdi/Çıktı)
- **Hedef sunucu**: Şununla başlatılan, derlenmiş .NET ilk sunucusu: `dotnet`
- **Özellikler**:
  - stdio aktarımıyla otomatik sunucu başlatma
  - Araç listeleme
  - Şu `add` aracı (C# SDK'si yöntemi yayımlar `Add` olarak `add`)
  - için metin sonucu çıkarma `CallToolResult`

**Çalıştırmak için:** .NET SDK 10.0.404 kullanın. Bu dizinden sunucuyu derleyin,
ardından örneğin yanında bir konsol projesi oluşturun:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Araç listesi ve `Add 5 + 3 = Sum 8` çıktıda görünür.
Yeni bir `csharp-example` dizin seçin; böylece mevcut dosyaların üzerine yazmazsınız.

### 3. TypeScript İstemcisi (`client_example_typescript.ts`)

- **Aktarım**: Stdio (Standart Girdi/Çıktı)
- **Hedef sunucu**: Şuradaki TypeScript sunucusu: `01-first-server/solution/typescript`
- **Özellikler**:
  - Araç listeleme ve `add` aracı
  - Kaynak şablonlarını listeleme ve okuma `greeting://World`
  - İstemleri listeleme ve `review-code` istem
  - Sürecin sonlanması için bağlantıyı kapatır

**Çalıştırmak için:** Node.js 26.14.0 ile istemci sunucuyu şu komutla başlatır:
`node build/index.js`, bu nedenle komutu first-server TypeScript projesinden çalıştırın.
Şunu kopyalamadan önce `src/client_example_typescript.ts` mevcut olmadığını kontrol edin:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Çıktıda `Add 5 + 3 = 8`, bir selamlama kaynağı ve inceleme istemi yer alır.
Kopya, first-server projesinin `src` dizininde kalır.

### 4. Python İstemcisi (`client_example_python.py`)

- **Aktarım**: Stdio (Standart Girdi/Çıktı)  
- **Hedef sunucu**: Şuradaki Python sunucusu: `01-first-server/solution/python`
- **Özellikler**:
  - Asenkron/işlemler için await kalıbı
  - Araç keşfi ve `add` ile `subtract` araçları
  - Kaynak şablonlarını listeleme ve okuma `greeting://World`

**Çalıştırmak için:** CPython 3.13.17 ve sanal ortam kullanın
MCP Python SDK'sı yüklü olmalıdır. Şu kaynağa bakın:
[Python ilk sunucu kılavuzu](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Çıktıda araçlar, toplama ve çıkarma sonuçları ile bir selamlama listelenir.
Yapılandırılmış sonuçların tam gösterimi SDK'ya bağlıdır.

## Uygulamalar Arasındaki Temel Farklar

| Dil | Aktarım | Sunucunun başlatılması | Yürütme | SDK |
| --- | --- | --- | --- | --- |
| Java | Akışlanabilir HTTP | Harici | Senkron | Java MCP SDK |
| C# | Stdio | Otomatik | Asenkron/await | .NET MCP SDK |
| TypeScript | Stdio | Otomatik | Asenkron/await | Node MCP SDK |
| Python | Stdio | Otomatik | AsyncIO | Python MCP SDK |

## Anladıklarınızı kontrol edin

Hangi örnekte sunucunun ayrı olarak başlatılması gerekir? Java istemcisinde; stdio
istemcileri sunucularını başlatır.

## Özet

Bu istemciler, HTTP veya stdio kullanarak keşif ve araç çağrılarını gösterir.

## Sırada ne var?

Şu derse devam edin: [LLM istemcisi dersi](../03-llm-client/README.md).

## Sorun giderme

### Sık Karşılaşılan Sorunlar

1. **Bağlantı reddedildi**: Java için sunucuyu ve uç noktayı kontrol edin.
2. **Modül bulunamadı**: Diliniz için gerekli MCP SDK'sını yükleyin
3. **İzin reddedildi**: stdio aktarımı için dosya izinlerini kontrol edin
4. **Araç bulunamadı**: Sunucunun beklenen araçları uyguladığını doğrulayın

### Hata Ayıklama İpuçları

1. **Ayrıntılı günlük kaydını etkinleştirin** MCP SDK'nızda
2. **Sunucu günlüklerini kontrol edin** hata mesajları için
3. **Araç adlarının ve imzalarının** istemci ile sunucu arasında eşleştiğini doğrulayın
4. **MCP Inspector ile test edin** sunucu işlevselliğini doğrulamak için önce

## İlgili Belgeler

- [Ana İstemci Öğreticisi](./README.md)
- [MCP Sunucu Örnekleri](../01-first-server/README.md)
- [LLM Entegrasyonuyla MCP](../03-llm-client/README.md)
- [Resmî MCP Belgeleri](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->