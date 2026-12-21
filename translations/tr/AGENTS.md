# AGENTS.md

## Projeye Genel Bakış

**MCP for Beginners** Model Context Protocol'ü öğrenmeye yönelik açık kaynaklı bir eğitim müfredatıdır (MCP) - yapay zekâ modelleri ile istemci uygulamaları arasındaki etkileşimler için standartlaştırılmış bir çerçeve. Bu depo, birden fazla programlama dilinde uygulamalı kod örnekleri içeren kapsamlı öğrenme materyalleri sunar.

### Temel Teknolojiler

- **Programlama Dilleri**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Çerçeveler ve SDK'lar**: 
  - Modüler MCP SDK'sı (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, eski adıyla FastMCP) Python için
  - LangChain4j (Java)
- **Veritabanları**: pgvector uzantılı PostgreSQL
- **Bulut Platformları**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Derleme Araçları**: npm, Maven, pip, Cargo
- **Belgelendirme**: Otomatik çok dilli çeviri içeren Markdown (48'den fazla dil)

### Mimari

- **13 müfredat modülü (00-12)**: Temel bilgilerden ileri konulara uzanan sıralı öğrenme yolu
- **Uygulamalı Laboratuvarlar**: Birden fazla dilde eksiksiz çözüm kodu içeren pratik alıştırmalar
- **Örnek Projeler**: Çalışan MCP sunucusu ve istemcisi uygulamaları
- **Çeviri Sistemi**: Çok dilli destek için otomatik GitHub Actions iş akışı
- **Görsel Varlıklar**: Çevrilmiş sürümleri içeren merkezi görsel dizini

## Mevcut MCP sürümleri

Kontrol tarihi **2026-12-04 (UTC)** aşağıdaki resmî kaynaklara göre. Bunlar, her örneğin zaten taşındığı iddiası değil,
geçiş hedefleridir.
Şartname açılış sayfası ve yayımlanmış sürümlerin eksiksiz geçmişi
her ikisi de **2026-07-28** en son kararlı sürüm olduğunu belirtiyor. Bir
taslak sürümü veya sürüm adayını hedeflemeyin.

| Bileşen | Hedef sürüm | Protokol desteği veya çalışma zamanı ilkesi | Resmî kaynak |
|---|---|---|---|
| MCP şartnamesi | `2026-07-28` | Mevcut kararlı revizyon | [Şartname](https://modelcontextprotocol.io/specification/2026-07-28), [sürümleri](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK'sı (`mcp`) | `2.3.0` | Güncel `MCPServer` API'sini kullanın ve hedef protokolü doğrulayın | [Sürüm](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK'sı | `2.4.0` | Modüler istemci, sunucu ve çekirdek paketleri kullanın; yeni örneklerde eski bağdaştırıcıyı kullanmayın | [Sürüm](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node bağdaştırıcısı | `2.1.2` | Bağdaştırıcı sürümlerinin kendi sürüm dizileri vardır | [SDK paket sürümleri](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK'sı (`ModelContextProtocol`) | `2.4.1` | Yalnızca paket sürümünü değil, modern keşif ve istek başına anlaşmayı da doğrulayın; 2.4.1 (2026-12-04) açıklamalı içerik serileştirmesini düzeltir, kullanıcı tanımlı özellikleri null olarak yazar ve örneklemedeki çift base64 sorununu giderir; Tasks uzantısı ayrı bir `ModelContextProtocol.Extensions.Tasks` 2.4.1 paketidir (tam sürüm bağımlılığı) | [Sürüm](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK'sı | `2.2.0` | kullanın `io.modelcontextprotocol.modern`; eski API hedef değildir | [Sürüm](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Açıkça seçin `MODERN` ; eski bir varsayılan, uyumluluğu kanıtlamaz | [Sürüm](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK'sı (`rmcp`) | `3.12.1` | API'yi taşıdıktan sonra hedef protokol davranışını doğrulayın | [Sürüm](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go gerekirse Go SDK'sı | `1.9.0` | Hedef revizyonu destekler; derse özgü bir gerekçe olmadan başka bir dil eklemeyin | [Sürüm](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Daha eski bir paket yansısının varsayılanı yerine bu kararlı sürümü kullanın | [Sürüm](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Üst proje uyumluluk test paketi | `0.2.0-alpha.12` (işleme `c37eec888e1c6ff140af79987a40008548b7cc5f`) | sabitlenmiştir [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); beklenen başarısızlıklar temel çizgiye alınmıştır [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Ön sürüm etiketi: npm `latest` etiketi (`0.1.16`) öncesine aittir `2026-07-28` ve bu sürüm için gereksinim kümesi yoktur. Bunu kapsayan kararlı bir sürüm yayımlandığında yeniden sabitleyin `2026-07-28` | [Uyumluluk deposu](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Kontrol edilen en yeni LTS sürümü; örnek yönergelerinde ve CI'da aynı hedefi kullanın | [Sürüm dizini](https://nodejs.org/dist/index.json) |
| .NET SDK'sı / çalışma zamanı | `10.0.404` / `10.0.15` | Geçerli etkin LTS kanalı; hedef `net10.0` | [Sürüm meta verileri](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | En yeni LTS Java ailesi 25'tir | [LTS aileleri](https://api.adoptium.net/v3/info/available_releases), [sürümü](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Örneklerin tekrarlanabilir doğrulaması için seçilen desteklenen CPython sürümü; 3.13'ün en yeni ikincil sürüm olduğu iddiası değildir | [Windows sürümleri](https://www.python.org/downloads/windows/), [sürümü](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Kontrol edilen güncel kararlı derleyici | [Kararlı kanal bildirimi](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Her güncel ders ve örnek README'si şunu belirtmelidir:

> Bu dersin hedefi [MCP şartnamesi 2026-07-28'dir](https://modelcontextprotocol.io/specification/2026-07-28).

kullanın [revizyon değişiklik günlüğünü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
geçiş kontrol listesi olarak kullanın. Yalnızca SDK'yı yükseltmek yeterli değildir:
`server/discover`, istek meta verilerini, `resultType`, sürüm hatalarını ve örneğin sunduğu her
özelliği deneyin. Örnekleri yükseltin veya değiştirin;
eski protokol davranışını güncelmiş gibi sunmayın. Kaçınılmaz engelleri görünür tutun ve
yürütülmemiş kontrolleri **DOĞRULANMADI** olarak gerekçeleriyle işaretleyin.

MCP Inspector'da başarılı bir çağrı, başarılı bir paket geri yükleme ve başarılı bir
üst proje uyumluluk senaryosu üç farklı soruyu yanıtlar: "bu eş çağrıya yanıt
veriyor mu?", "bu paketler çözümleniyor mu?" ve "bu
uygulama bu senaryonun kontrollerini karşılıyor mu?". Birini diğerinin
kanıtı olarak sunmayın.

**Denetim geçmişi:** Önceki tarihli denetimler ve fark analizleri izlenebilirlik amacıyla geçmişte kalır. Daha yeni bir denetim veya bu tablo eski bir
kayıtla çeliştiğinde, daha yeni tarihli kaynak eski kaynağın yerini alır. Eski bir denetime atıfta bulunan bir
sayfayı güncellerken, önceki kaydı silmek yerine bunu açıkça belirtin.
sayfa.

## Kurulum Komutları

Bu, belgelendirme odaklı bir depodur. Kurulum işlemlerinin çoğu ayrı örnek projelerde ve laboratuvarlarda yapılır.

### Depo Kurulumu

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Örnek Projelerle Çalışma

Örnek projeler şu konumlarda bulunur:
- `03-GettingStarted/samples/` Dile özgü örnekler
- `03-GettingStarted/01-first-server/solution/` İlk sunucu uygulamaları
- `03-GettingStarted/02-client/solution/` İstemci uygulamaları
- `11-MCPServerHandsOnLabs/` Kapsamlı veritabanı entegrasyonu laboratuvarları

Her örnek projenin kendi kurulum yönergeleri vardır:

#### TypeScript/JavaScript Projeleri
```bash
cd <project-directory>
npm install
npm start
```

#### Python Projeleri
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java Projeleri
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Geliştirme İş Akışı

### MCP 7-28 Hazırlık Durumu

#### Depo hazırlık kontrol listesi

- [x] **Yeni katkıda bulunanlar için açıklık**: Bu dosya deponun amacını,
  yapısını, katkı kurallarını ve örnek kurulum yollarını tanımlar.
- [x] **Derleme/test/komutlarını tam bayraklarıyla birlikte lint etme**:
  - Depo belgeleri lint denetimi:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Depo belgelerindeki bağlantı kalıbı denetimi:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript örneği doğrulaması:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python örneği doğrulaması:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java örneği doğrulaması:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **MCP aracına dönüştürülebilecek gerçekçi bir iş akışı**:
  `validate_curriculum_change`
- [x] **Girdiler/ve çıktılar açıkça belirtilmiş** (aşağıdaki şartnameye bakın).
- [x] **İzinler ve hata durumları belgelenmiş** (aşağıdaki şartnameye bakın).
- [x] **CI'da test edilebilirlik açıkça belirtilmiş** (belirleyici komutlar, açıkça belirtilen
  çıkış kodları ve makinece okunabilir çıktılar).

#### Aday MCP aracı iş akışı: `validate_curriculum_change`

##### Amaç

Müfredat belgelerindeki değişiklikleri ve örnek kodların temsili
birleşme öncesi sağlık durumunu doğrulamak.

##### Girdiler

- `changed_paths: string[]` (gerekli) - PR'da değiştirilen göreli yollar.
- `run_docs_lint: boolean` (varsayılan `true`)
- `run_links_audit: boolean` (varsayılan `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (varsayılan tümü `false`)

##### Çıktılar

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### İzinler

- Çalışma alanındaki dosyaları okuma ve araç tarafından oluşturulan çıktıları yazma (ör. lint
  raporları, test günlükleri) yalnızca; şuralara yazma yoktur: `translations/` veya
  `translated_images/`.
- Yerel kabuk komutlarını yürütme.
- Yalnızca paket geri yükleme için isteğe bağlı ağ erişimi (`npm ci`,
  `python -m pip install`, `mvn` bağımlılık çözümleme).
- Şuraya gönderme, birleştirme veya değiştirme izni yoktur: `translations/` veya
  `translated_images/`.

##### Hata durumları

- `E_NO_INPUT_PATHS`: `changed_paths` boş.
- `E_INVALID_PATH`: girdi yolu depo kökünün dışına çıkar.
- `E_LINT_FAILED`: Markdown lint komutu sıfır olmayan çıkış koduyla sonlanır.
- `E_LINK_AUDIT_FAILED`: bağlantı denetimi komutu sıfır olmayan çıkış koduyla sonlanır.
- `E_SAMPLE_TEST_FAILED`: örnek testi/derlemesi sıfır olmayan çıkış koduyla sonlanır.
- `E_TIMEOUT`: komut, yapılandırılmış zaman aşımı süresini aştı.

##### Önerilen CI sözleşmesi

Doğrulamayı otomatikleştirmek için şu işlemleri yapan bir CI işi yapılandırın:

- Şunları etkileyen çekme isteklerinde tetiklenir: `*.md`, örnek kod veya bu dosya.
- Yukarıda listelenen tam komutları çalıştırır.
- Günlükleri yapıt olarak saklar.
- Sıfır olmayan her çıkış kodunda işi başarısız kılar.

#### Bu depodan bir MCP sunucusu yayımlıyorsanız

- [ ] En son MCP'yi okuyun `2026-07-28` değişiklik günlüğü:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Seçilen SDK sürümünün MCP'yi desteklediğini doğrulayın `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Oturum ve el sıkışma varsayımlarını kaldırın; her isteği kendi içinde
  bağımsız kabul edin:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Gönderin `Mcp-Method` ve `Mcp-Name` ham HTTP istekleri için üstbilgiler:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Eksik bir kaynak için Invalid Params döndürün (`-32602`) .
- [ ] Kullanımdan kaldırılan Roots, Sampling, Logging ve Dynamic Client Registration özelliklerini
  taşıyın:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Eski deneysel çekirdek API yerine Tasks uzantısını kullanın:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] OAuth ve OpenID Connect sağlamlaştırması için yetkilendirmeyi gözden geçirin:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Belgelendirme Yapısı

- **00-12 modülleri**: Sıralı temel müfredat içeriği (12. modül `12-tooling`)
- **çeviriler/**: Dile özgü sürümler (otomatik oluşturulur, doğrudan düzenlemeyin)
- **translated_images/**: Yerelleştirilmiş görsel sürümleri (otomatik oluşturulur)
- **görseller/**: Kaynak görseller ve diyagramlar

### Belgelendirme Değişiklikleri Yapma

1. Yalnızca kök modül dizinlerindeki İngilizce Markdown dosyalarını düzenleyin (00-12)
2. Gerekirse görselleri `images/` dizininde güncelleyin
3. co-op-translator GitHub Action çevirileri otomatik olarak oluşturur
4. Çeviriler main dalına gönderim yapıldığında yeniden oluşturulur

### Çevirilerle Çalışma

- **Otomatik Çeviri**: GitHub Actions iş akışı tüm çevirileri yönetir
- **Şunları elle düzenlemeyin:** dizinindeki `translations/` dosyaları
- Çeviri meta verileri, çevrilmiş her dosyaya eklenmiştir
- Desteklenen diller: Arapça, Çince, Fransızca, Almanca, Hintçe, Japonca, Korece, Portekizce, Rusça, İspanyolca ve daha pek çok dil dâhil 48'den fazla dil

## Test Yönergeleri

### Belgelendirme Doğrulaması

Bu depo öncelikle belgelendirme deposu olduğundan, testler şunlara odaklanır:

1. **Bağlantı Kalıbı Denetimi**: İnceleme için Markdown bağlantılarını listeleyin

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Kod Örneği Doğrulaması**: Kod örneklerinin derlendiğini test edin/çalıştırın

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown Lint Denetimi**: Biçimlendirme tutarlılığını kontrol edin

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Örnek Proje Testleri

Dile özgü her örnek kendi test yaklaşımını içerir:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Kod Stili İlkeleri

### Belgelendirme Stili

- Açık ve yeni başlayanlara uygun bir dil kullanın
- Uygun olduğunda birden fazla dilde kod örnekleri ekleyin
- Markdown en iyi uygulamalarına uyun:
  - ATX biçimli başlıklar kullanın (`#` sözdizimi)
  - Dil tanımlayıcılarıyla çevrelenmiş kod blokları kullanın
  - Görseller için açıklayıcı alternatif metin ekleyin
  - Satır uzunluklarını makul tutun (Kesin bir sınır yok, ancak makul olun)

### Kod Örneği Stili

#### TypeScript/JavaScript
- ES modüllerini kullanın (`import`/`export`)
- TypeScript katı mod kurallarına uyun
- Tür açıklamaları ekleyin
- ES2022'yi hedefleyin

#### Python
- PEP 8 stil yönergelerine uyun
- Uygun yerlerde tür ipuçları kullanın
- İşlevler ve sınıflar için dokümantasyon dizeleri ekleyin
- Modern Python özelliklerini kullanın (SDK tarafından desteklenen en düşük sürüm olan 3.10+ `mcp` SDK)

#### Java
- Spring Boot kurallarına uyun
- Java 21 özelliklerini kullanın
- Standart Maven proje yapısına uyun
- Javadoc yorumları ekleyin

### Dosya Düzeni

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Derleme ve Dağıtım

### Belgelendirme Dağıtımı

Depo, belgeleri barındırmak için GitHub Pages veya benzeri bir hizmet kullanır (uygunsa). Ana dalda yapılan değişiklikler şunları tetikler:

1. Çeviri iş akışı (`.github/workflows/co-op-translator.yml`)
2. İngilizce Markdown dosyalarının tümünün otomatik çevirisi
3. Gerektiğinde görsellerin yerelleştirilmesi

### Derleme İşlemi Gerekmez

Bu depo öncelikli olarak Markdown belgeleri içerir. Temel müfredat içeriği için derleme veya oluşturma adımı gerekmez.

### Örnek Projelerin Dağıtımı

Tek tek örnek projelerin dağıtım yönergeleri olabilir:
- Bkz. `03-GettingStarted/09-deployment/` MCP sunucusu dağıtım yönergeleri için
- Azure Container Apps dağıtım örnekleri için `11-MCPServerHandsOnLabs/`

## Katkıda Bulunma Yönergeleri

### Çekme İsteği Süreci

1. **Depoyu Çatallama ve Klonlama**: Depoyu çatallayın ve çatalladığınız kopyayı yerel olarak klonlayın
2. **Dal Oluşturma**: Açıklayıcı dal adları kullanın (ör. `fix/typo-module-3`, `add/python-example`)
3. **Değişiklik Yapma**: Yalnızca İngilizce Markdown dosyalarını düzenleyin (çevirileri değil)
4. **Yerel Olarak Test Etme**: Markdown'ın doğru görüntülendiğini doğrulayın
5. **Çekme İsteği Gönderme**: Açık ve açıklayıcı çekme isteği başlıkları ve açıklamaları kullanın
6. **CLA**: İstendiğinde Microsoft Katkıda Bulunan Lisans Sözleşmesi'ni imzalayın

### Çekme İsteği Başlığı Biçimi

Açık ve açıklayıcı başlıklar kullanın:
- `[Module XX] Brief description` modüle özgü değişiklikler için
- `[Samples] Description` örnek kod değişiklikleri için
- `[Docs] Description` genel belgelendirme güncellemeleri için

### Neler Katkıda Bulunabilirsiniz

- Belgelendirme veya kod örneklerindeki hataları düzeltme
- Ek dillerde yeni kod örnekleri
- Mevcut içeriğe açıklık kazandırma ve içeriği iyileştirme
- Yeni vaka çalışmaları veya uygulamalı örnekler
- Açık olmayan veya hatalı içerikle ilgili sorun bildirimleri

### Yapılmaması Gerekenler

- Dosyaları doğrudan düzenlemeyin: `translations/` dizini
- Düzenlemeyin: `translated_images/` dizini
- Görüşmeden büyük ikili dosyalar eklemeyin
- Koordinasyon sağlamadan çeviri iş akışı dosyalarını değiştirmeyin

## Ek Notlar

### Depo Bakımı

- **Değişiklik Günlüğü**: Önemli değişikliklerin tümü burada belgelenir: `changelog.md`
- **Çalışma Kılavuzu**: Kullanın `study_guide.md` müfredatta gezinmeye genel bakış için
- **Sorun Şablonları**: Hata bildirimleri ve özellik istekleri için GitHub sorun şablonlarını kullanın
- **Davranış Kuralları**: Tüm katkıda bulunanlar Microsoft Açık Kaynak Davranış Kuralları'na uymalıdır

### Öğrenme Yolu

Modülleri sırasıyla takip edin (00-12) en verimli öğrenme için:
1. **00-02**: Temel Bilgiler (Giriş, Temel Kavramlar, Güvenlik)
2. **03**: Uygulamalı uygulamayla Başlarken
3. **04-05**: Uygulamalı uygulama ve ileri düzey konular
4. **06-10**: Topluluk, en iyi uygulamalar ve gerçek dünya uygulamaları
5. **11**: Kapsamlı veritabanı entegrasyonu laboratuvarları (Ardışık 13 laboratuvar)
6. **12**: MCP geliştirme araçları

### Destek Kaynakları

- **Belgelendirme**: https://modelcontextprotocol.io/
- **Belirtim**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Topluluk ve tartışma**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **İlgili Kurslar**: Diğer Microsoft öğrenme yolları için README.md dosyasına bakın

### Yaygın Sorun Giderme

**S: Çekme isteğim çeviri denetiminde başarısız oluyor**
C: Çevrilmiş sürümleri değil, yalnızca kök modül dizinlerindeki İngilizce Markdown dosyalarını düzenlediğinizden emin olun.

**S: Yeni bir dili nasıl ekleyebilirim?**
C: Dil desteği co-op-translator iş akışı aracılığıyla yönetilir. Yeni diller eklenmesini görüşmek için bir sorun açın.

**S: Kod örnekleri çalışmıyor**
C: Örneğe özgü README dosyasındaki kurulum yönergelerini izlediğinizden emin olun. Bağımlılıkların doğru sürümlerinin yüklü olduğunu kontrol edin.

**S: Görseller görüntülenmiyor**
C: Görsel yollarının göreli olduğunu ve eğik çizgi kullandığını doğrulayın. Görseller şu dizinde olmalıdır: `images/` dizininde veya `translated_images/` yerelleştirilmiş sürümler için.

### Performansla İlgili Hususlar

- Çeviri iş akışının tamamlanması birkaç dakika sürebilir
- Büyük görseller, gönderilmeden önce iyileştirilmelidir
- Tek tek Markdown dosyalarını kapsamlı ve makul boyutta tutun
- Taşınabilirliği artırmak için göreli bağlantılar kullanın

### Proje Yönetimi

Bu proje, Microsoft'un açık kaynak uygulamalarını izler:
- Kod ve belgelendirme için MIT Lisansı
- Microsoft Açık Kaynak Davranış Kuralları
- Katkılar için CLA gereklidir
- Güvenlik sorunları: SECURITY.md yönergelerini izleyin
- Destek: Yardım kaynakları için SUPPORT.md dosyasına bakın

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->