# Hesap Makinesi LLM istemcisi

> [!NOTE]
> Bu ders şu hedefe yöneliktir: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> LangChain4j 1.24.1 ve Spring Boot 4.1.2 kullanır. İstemci açıkça şunu seçer:
> `2026-07-28`, bu nedenle eski bir el sıkışma yöntemine sessizce geri dönmez.
> Bölüm 1 sunucusunu Spring AI 2.1.0'ın `MODERN` aktarımıyla başlatın.

LangChain4j kullanarak bir MCP'ye nasıl bağlanılacağını gösteren bir Java uygulaması (Model Context Protocol) hizmetine MiniMax OpenAI uyumlu API'si üzerinden bağlanır.
LLM, büyük bir dil modelidir. Araç tanımı, modele hangi
işlemlerin kullanılabildiğini ve hangi argümanları kabul ettiklerini söyler.

## Öğrenecekleriniz

Bir modeli hesap makinesi sunucusuna bağlayın ve yanıtlarını inceleyin.

## Ön koşullar

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (veya projeyle birlikte verilen Maven sarmalayıcısını kullanın)
- MiniMax API anahtarı
- şu [hesap makinesi sunucusu](../../../01-first-server/solution/java/README.md)
  şurada çalışıyor: `http://127.0.0.1:8080/mcp`

Komutları bu dizinden çalıştırın. Sağlayıcıya yapılan istekler ücretlendirmeye neden olabilir.
Örnek istemler ve araç tanımları MiniMax'e gönderilir; bunları değiştirirseniz
hassas olmayan örnekler kullanın.

Modelin önerdiği her araç çağrısında, görüntülenen adı ve argümanları inceleyin.
Onaylamak için `y` tuşuna basın; başka bir yanıt verirseniz veya etkileşimli bir konsol olmadan çalıştırırsanız çağrı reddedilir. Onay vermek, aracın güvenli olduğunu kanıtlamaz.
konsol, çağrıyı reddeder. Onay vermek, aracın güvenli olduğunu kanıtlamaz.

## API anahtarı alın

Bu uygulama MiniMax OpenAI uyumlu API'sini kullanır. Anahtarınızı ve uç noktanızı almak için şu adımları izleyin:

### 1. Bir uç nokta seçin
1. Şunu kullanın: `https://api.minimax.io/v1` genel uç nokta için
2. Şunu kullanın: `https://api.minimaxi.com/v1` Çin uç noktası için

### 2. API anahtarı oluşturun
1. MiniMax hesabınızdan bir MiniMax API anahtarı oluşturun
2. Anahtarı güvenli bir yerde saklayın

### 3. Ortam değişkenlerini ayarlayın

#### Windows'ta (Komut İstemi):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windows'ta (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS'ta/Linux'ta:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Kurulum ve yükleme

1. **Projeyi klonlayın veya proje dizinine gidin**

2. **Bağımlılıkları yükleyin**:
   ```cmd
   mvnw clean install
   ```
   macOS'ta/Linux'ta:
   ```bash
   ./mvnw clean install
   ```
   Veya Maven sistem genelinde yüklüyse:
   ```cmd
   mvn clean install
   ```

3. **Ortam değişkenlerini ayarlayın** (yukarıdaki "API Anahtarını Alma" bölümüne bakın)

4. **MCP Hesap Makinesi Hizmetini Başlatın**:
   İstemciden önce bağlantılı hesap makinesi sunucusunu başlatın. Streamable HTTP
   uç noktası şudur: `http://127.0.0.1:8080/mcp`.

## Uygulamayı çalıştırın

Windows'ta:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS'ta/Linux'ta:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Uygulamanın yaptığı işler

Uygulama, hesap makinesi hizmetiyle gerçekleştirilen üç temel etkileşimi gösterir:

1. **Toplama**: 24.5 ile 17.3'ün toplamını hesaplar
2. **Karekök**: 144'ün karekökünü hesaplar
3. **Yardım**: Kullanılabilir hesap makinesi işlevlerini gösterir

## Beklenen çıktı

Başarıyla çalıştığında aşağıdakine benzer bir çıktı görürsünüz:
Modelin kullandığı ifade ve araç seçimleri değişiklik gösterebilir.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Sorun giderme

### Yaygın sorunlar

1. **"OPENAI_API_KEY ortam değişkeni ayarlanmamış"**
   - Uygulamayı çalıştırdığınız terminalde `OPENAI_API_KEY` değerini ayarlayın.
   - Yeni bir terminal açarsanız uygulamayı çalıştırmadan önce değişkeni yeniden ayarlayın.

2. **Şu adrese bağlantı reddedildi: `127.0.0.1:8080`**
   - MCP hesap makinesi hizmetinin 8080 numaralı bağlantı noktasında çalıştığından emin olun
   - 8080 numaralı bağlantı noktasını başka bir hizmetin kullanıp kullanmadığını kontrol edin

3. **"Kimlik doğrulama başarısız oldu"**
   - API anahtarınızın geçerli olduğunu doğrulayın
   - Şunun `OPENAI_BASE_URL` kullanmak istediğiniz uç noktayla eşleştiğini kontrol edin

4. **Maven derleme hataları**
   - Java 25 LTS kullandığınızdan emin olun: `java -version`
   - Derlemeyi temizlemeyi deneyin: `mvnw clean`

### Hata ayıklama

Hata ayıklama günlüklerini etkinleştirmek için çalıştırırken aşağıdaki JVM bağımsız değişkenini ekleyin:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Günlükler istek verilerini içerebilir; hassas olmayan örnekler kullanın ve paylaşmadan
önce günlükleri inceleyin.

## Yapılandırma

Uygulama şu şekilde yapılandırılmıştır:

- Varsayılan olarak `MiniMax-M3.1-Flash` kullanın; `MINIMAX_MODEL_ID=MiniMax-M3` ayarlayarak
  diğer güncel modeli seçin
- Açıkça yapılandırılmış eski veya özel `MINIMAX_MODEL_ID` değerleri koruyun;
  kullanılabilirlik uç noktanıza bağlıdır
- Ayarlanmışsa `OPENAI_BASE_URL` adresine bağlanın; aksi takdirde `https://api.minimaxi.com/v1` olduğunda `MINIMAX_REGION=cn_zh`, aksi halde `https://api.minimax.io/v1` varsayılan olarak kullanın
- MCP hizmetine şu adresten bağlanın: `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- İstekler için 60 saniyelik zaman aşımı kullanın

## Bağımlılıklar

Bu projede kullanılan temel bağımlılıklar:
- **LangChain4j**: Yapay zekâ entegrasyonu ve araç yönetimi için
- **LangChain4j MCP**: Model Context Protocol desteği için
- **LangChain4j OpenAI official**: MiniMax OpenAI uyumlu API entegrasyonu için
- **Spring Boot**: Uygulama çatısı ve bağımlılık enjeksiyonu için

## Bulut kimlik bilgileri olmadan test etme

Model istek testlerini yerel taklitler kullanarak çalıştırmak için `mvn clean verify` komutunu çalıştırın;
buna ek olarak üretim istemcisi fabrikasını kullanan, güncel protokole yönelik bir MCP fikstür testi de çalışır.
MiniMax'e veya Azure'a istek gönderilmez. Canlı model çağrıları için kendi kimlik bilgileriniz gerekir ve çevrimdışı test paketi bunları doğrulamaz.
kendi kimlik bilgileriniz gerekir ve çevrimdışı test paketi bunları doğrulamaz.

## Lisans

Ayrıntılar için depodaki [lisansa](../../../../../../LICENSE) bakın.

## Anladıklarınızı kontrol edin

Çevrimdışı test, sağlayıcı kimlik bilgilerinizin çalıştığını kanıtlar mı? Hayır. Canlı çağrılar
kendi kimlik bilgilerinizi ve kullanılabilir bir dağıtımı gerektirir.

## Özet

İstemci, modeli MCP sunucusunun sunduğu hesap makinesi araçlarına bağlar.

## Sırada ne var?

Şu konuya devam edin: [VS Code'da bir sunucu kullanma](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->