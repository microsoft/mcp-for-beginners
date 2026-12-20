# Popüler MCP Ana Bilgisayar İstemcilerini Ayarlama

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Başlangıç; isteğe bağlı. **Tahmini süre:** 45–90 dakika; hariç
kurulum. **Ön koşul:** [İlk sunucunuz](../01-first-server/README.md).

**İsteğe bağlı öğrenme yolu:** Şuradan başlayın: [ilk sunucunuz](../01-first-server/README.md);
ardından geri dönün [öğrenme yoluna](../README.md#your-learning-path).

> [!NOTE]
> Bu kılavuzdaki HTTP örnekleri **Streamable HTTP** taşıma yöntemini kullanır ve şu adreste sunulur:
> sunucunun `/mcp` uç noktası (örneğin `http://localhost:8080/mcp`).
> Daha eski HTTP+SSE taşıma yönteminin (`/sse` uç noktası) MCP spesifikasyonunda kullanımdan kaldırılmıştır
> `2025-03-26`; henüz geçiş yapmamış eski sunucular için kullanın.
> Bu `localhost` örnekler yalnızca yereldir. Uzak sunucular için HTTPS ve
> uygun kimlik doğrulama ve yetkilendirme gerekir.

Bu kılavuz, popüler yapay zekâ ana bilgisayarı uygulamalarında MCP sunucularının nasıl yapılandırılacağını ve kullanılacağını ele alır. Her ana bilgisayarın kendine özgü bir yapılandırma yaklaşımı vardır. Sunucunun protokol sürümü ve özellikleri için destek durumunu
belgelerinden kontrol edin.
Sunucunun protokol sürümü ve özellikleri için destek durumunu belgelerinden kontrol edin.

## Öğrenecekleriniz

Bir ana bilgisayarı ve MCP istemcilerini belirlemeyi, yerel veya HTTP bağlantısı seçmeyi ve
bağlanmadan önce bir sunucunun ihtiyaç duyduğu izinleri incelemeyi.

## MCP Ana Bilgisayarı Nedir?

Bir **MCP ana bilgisayarı** bağlandığı her sunucu için bir MCP istemcisi oluşturan yapay zekâ uygulamasıdır.
Ana bilgisayar kullandığınız arayüzdür; istemciler
araçlar ve veriler sağlayan sunucularla mesaj alışverişinde bulunur.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Ön Koşullar

- Bağlanılacak bir MCP sunucusu (bkz. [Modül 3.1 - İlk Sunucu](../01-first-server/README.md))
- Sisteminizde yüklü ana bilgisayar uygulaması
- JSON yapılandırma dosyalarına temel düzeyde aşinalık

---

## 1. Claude Desktop

**Claude Desktop** MCP'yi yerel olarak destekleyen Anthropic'in resmî masaüstü uygulamasıdır.

### Claude Desktop'ı Yükleme

1. Claude Desktop'ı şu adresten indirin: [claude.ai/download](https://claude.ai/download)
2. Yükleyin ve Anthropic hesabınızla oturum açın

### Claude Desktop'ı Yapılandırma

Claude Desktop, MCP sunucularını tanımlamak için bir JSON yapılandırma dosyası kullanır.
Aşağıdaki yollar ve örnek sunucu adları yer tutucudur; bunları yüklediğiniz sunuculara ait
komutlarla değiştirin. Her komutu çalıştırmadan önce inceleyin.

**Yapılandırma dosyasının konumu:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Örnek yapılandırma:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Yapılandırma Seçenekleri

| Alan | Açıklama | Örnek |
|-------|-------------|---------|
| `command` | Çalıştırılacak yürütülebilir dosya | `"python"`, `"node"`, `"npx"` |
| `args` | Komut satırı bağımsız değişkenleri | `["-m", "my_server"]` |
| `env` | Ortam değişkenleri | `{"API_KEY": "xxx"}` |
| `cwd` | Çalışma dizini | `"/path/to/server"` |

> **Uzak sunucular:** `claude_desktop_config.json` yerel (stdio)
> sunucularını başlatır. Claude Desktop'ı uzak bir Streamable HTTP sunucusuna bağlamak için
> **Ayarlar → Bağlayıcılar → Özel bağlayıcı ekle** bölümünü açın ve sunucunun
> `https://.../mcp` URL'sini girin. Bkz. [Uzak MCP sunucularına bağlanma](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Kurulumunuzu Test Etme

1. Yapılandırma dosyasını kaydedin
2. Claude Desktop'ı tamamen yeniden başlatın (uygulamadan çıkıp yeniden açın)
3. Yeni bir konuşma açın
4. Bağlı sunucuları gösteren 🔌 simgesini arayın
5. Claude'dan araçlarınızdan birini kullanmasını isteyin

### Claude Desktop Sorunlarını Giderme

**Sunucu görünmüyor:**
- JSON doğrulayıcıyla yapılandırma dosyasının sözdizimini kontrol edin
- Komut yolunun doğru olduğundan emin olun
- Claude Desktop günlüklerini kontrol edin: Yardım → Günlükleri Göster

**Sunucu başlangıçta çöküyor:**
- Önce sunucunuzu terminalde elle test edin
- Ortam değişkenlerinin doğru ayarlandığını kontrol edin
- Tüm bağımlılıkların yüklü olduğundan emin olun

---

## 2. GitHub Copilot ile VS Code

VS Code, GitHub Copilot Chat uzantıları aracılığıyla MCP'yi destekler.

### VS Code ön koşulları

1. VS Code 1.99 veya üzeri yüklü olmalı
2. GitHub Copilot uzantısı yüklü olmalı
3. GitHub Copilot Chat uzantısı yüklü olmalı

### VS Code'u Yapılandırma

Yeni bir Copilot oturumu için [VS Code dersini](../04-vscode/README.md)
izleyin ve yerel Copilot yapılandırmasını kullanın. Aşağıdaki örnekler, kullanımdan kaldırılmış Local harness için eski
düzenleyici tarafından yönetilen biçimi kullanır; uygun mevcut
girdiler Copilot'a aktarılabilir. Farklı biçimler ve sınırlamalar için [yapılandırma başvurusuna](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bakın.

**Eski çalışma alanı yapılandırması** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Şunu kullanın: `"type": "http"` Streamable HTTP taşıma yöntemini kullanan sunucular için; `"type": "sse"` yalnızca eski HTTP+SSE taşıma yöntemini hâlâ kullanan sunucular için.

**Eski kullanıcı yapılandırması:** düzenleyici tarafından yönetilen kullanıcı girdileri aynı
`servers` biçimi kullanır; örneğin:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Tüm seçenekler için bkz. [VS Code'da MCP sunucularını kullanma](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) .

### VS Code'da MCP Kullanımı

1. Bir sohbet oturumu açın ve **Copilot'ı** oturum hedefi olarak seçin.
2. Sohbet girişinde **Araçları Yapılandır'ı** seçerek MCP araçlarını görün ve etkinleştirin ya da devre dışı bırakın
3. Araçları doğal dille çağırın: "Hesap makinesini kullanarak 25 * 48'i hesapla"

### VS Code Sorunlarını Giderme

**MCP sunucuları yüklenmiyor:**
- Hata günlükleri için Çıktı paneli → "MCP" bölümünü kontrol edin
- Pencereyi yeniden yükleyin: Ctrl+Shift+P → "Developer: Reload Window"
- Önce sunucunun bağımsız olarak çalıştığını doğrulayın

---

## 3. Cursor

**Cursor** yerleşik MCP desteğine sahip, yapay zekâ odaklı bir kod düzenleyicisidir.

### Cursor'ı Yükleme

1. Cursor'ı şu adresten indirin: [cursor.com](https://cursor.com)
2. Yükleyin ve oturum açın

### Cursor'ı Yapılandırma

Cursor, Claude Desktop'a benzer bir yapılandırma biçimi kullanır.

**Yapılandırma dosyasının konumu:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Örnek yapılandırma:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Bu `github` girdi, GitHub'ın resmî uzak MCP sunucusunu kullanır: ([github/github-mcp-server](https://github.com/github/github-mcp-server)); eski `@modelcontextprotocol/server-github` npm paketi arşivlenmiş ve artık bakımı yapılmıyor. `${env:GITHUB_PAT}` GitHub kişisel erişim belirtecini ortamınızdan okur; böylece belirteç dosyada saklanmaz.

### Cursor'da MCP Kullanımı

1. Cursor'ın yapay zekâ sohbetini açın (Ctrl+L / Cmd+L)
2. MCP araçları önerilerde otomatik olarak görünür
3. Yapay zekâdan bağlı sunucuları kullanarak görevleri yerine getirmesini isteyin

---

## 4. Cline

**Cline** VS Code uzantısı, JetBrains eklentisi ve komut satırı aracı olarak çalışan açık kaynaklı bir kodlama aracısıdır. Hepsi aynı MCP desteğini paylaşır. Aşağıdaki bölümlerde CLI kullanılır.

### Cline'ı Yükleme

```bash
npm install -g cline
```

### Cline'ı Yapılandırma

Önce oturum açın veya bir model sağlayıcısı yapılandırın:

```bash
cline auth
```

Etkileşimli sihirbazı kullanarak MCP sunucuları ekleyin. stdio sunucusu için `--` sonrasındaki her şey komut ve bağımsız değişkenleridir; uzak sunucular için bir taşıma yöntemi ve URL gerekir:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Sihirbaz için etkileşimli bir terminal gerekir (TTY).

### Cline'ı Kullanma

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Bkz. `cline --help` ve [cline.bot](https://cline.bot) tüm seçenekler için.

---

## 5. Windsurf

**Windsurf** MCP desteğine sahip başka bir yapay zekâ destekli kod düzenleyicisidir.

### Windsurf'ü Yapılandırma

Windsurf artık Devin Desktop'ın bir parçasıdır ve MCP kurulumu değişmiştir. MCP sunucuları bir `mcp_config.json` dosyasında yapılandırılır; dosya bir proje için olabilir (ve depoya kaydedilebilir) ya da kullanıcınıza özel olabilir. Dosya konumları ve biçimi [MCP belgelerinde](https://docs.windsurf.com/windsurf/cascade/mcp)açıklanmıştır. stdio, Streamable HTTP ve SSE taşıma yöntemlerini destekler.

---

## Taşıma Türlerinin Karşılaştırması

Desteklenen taşıma yöntemleri ve protokol sürümleri için ana bilgisayarın güncel
belgelerini kontrol edin. MCP iki standart taşıma yöntemi tanımlar:

- **stdio** (standart girdi/çıktı) ana bilgisayarın başlattığı yerel bir sürece bağlanır.
- **Streamable HTTP** yerel veya uzak bir sunucuya bağlanabilir (uç noktası genellikle
  `/mcp`).

Eski HTTP+SSE (`/sse`) kullanımdan kaldırılmıştır. Bazı ana bilgisayarlar bunu eski
sunucular için hâlâ kabul eder; ancak yeni sunucular Streamable HTTP kullanmalıdır.

---

## Yaygın Sorunları Giderme

### Sunucu başlatılamıyor

1. **Önce sunucuyu elle test edin:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Komut yolunu kontrol edin:**
   - Mümkün olduğunda mutlak yollar kullanın
   - Yürütülebilir dosyanın PATH'inizde olduğundan emin olun

3. **Bağımlılıkları doğrulayın:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Sunucu bağlanıyor ancak araçlar çalışmıyor

1. **Sunucu günlüklerini kontrol edin** - Çoğu ana bilgisayarda günlük kaydı seçenekleri bulunur
2. **Araç kaydını doğrulayın** - Test etmek için MCP Inspector'ı kullanın
3. **İzinleri kontrol edin** - Bazı araçların dosya ve/ağ erişimine ihtiyacı vardır

### Ortam değişkenleri aktarılmıyor

- Bazı ana bilgisayarlar ortam değişkenlerini temizler
- Yapılandırma `env` alanını açıkça kullanın
- Yapılandırma dosyalarında hassas veriler bulundurmayın (gizli bilgi yönetimi kullanın)

---

## Güvenlik İçin En İyi Uygulamalar

1. **API anahtarlarını asla** yapılandırma dosyalarına kaydetmeyin
2. **Hassas veriler için** ortam değişkenlerini kullanın
3. **Sunucu izinlerini** yalnızca gerekenlerle sınırlayın
4. **Sisteminize erişim izni vermeden önce** sunucu kodunu inceleyin
5. **İzin listeleri kullanın** dosya sistemi ve ağ erişimi için

## Anlayıp Anlamadığınızı Kontrol Edin

Bir sunucuyu ana bilgisayara eklemeden önce neden incelemelisiniz? Sunucunun araçları,
makinenizde verilen izinleri kullanarak dosyalara veya ağlara erişebilir.

## Özet

Bir MCP ana bilgisayarı, her sunucuya bir istemci aracılığıyla bağlanır. Her iki tarafın da
desteklediği bir taşıma yöntemi seçin ve bağlanmadan önce sunucunun izinlerini inceleyin.

---

## Sırada Ne Var?

Geri dönün: [öğrenme yoluna](../README.md#your-learning-path). İlgili
materyaller için bkz. [MCP Inspector](../13-mcp-inspector/README.md),
[ilk sunucunuz](../01-first-server/README.md)veya
[ileri düzey konular](../../05-AdvancedTopics/README.md).

---

## Ek Kaynaklar

- [Claude Desktop MCP Belgeleri](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code'da MCP sunucularını kullanma](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Spesifikasyonu - Taşıma Yöntemleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP belgeleri](https://cursor.com/docs/context/mcp)
- [Resmî MCP Sunucuları Kaydı](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->