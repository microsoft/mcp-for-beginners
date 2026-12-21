# VS Code tümleştirmesi

Bu ders şu hedefi temel alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Bir VS Code/hedef protokolü ve MRTR'yi destekleyen Copilot derlemesi seçin.
Ana makine tümleştirmesine güvenmeden önce kurulu derlemenin uyumluluğunu kontrol edin.
Kurulum hariç 45–90 dakika ayırın. Önce
[testleri](../08-Testing/README.md) tamamlayın ve gerçek istemciyi
04. laboratuvardaki veritabanına karşı çalıştırın. Bu isteğe bağlı alıştırma ayrıca uyumlu bir
VS Code/Copilot kurulumunu gerektirir.

## Öğrenme hedefleri

- Perakende sunucusu için ana makine MCP ayarlarını yapılandırın.
- Kullanıcı onayıyla AI Chat'teki araçları kullanın.
- Başlatma ve protokol hatalarını ayıklayın.
- Doğal dildeki sorguları daha belirgin hâle getirin.
- Geliştirme çalışma alanını özelleştirin.
- Birden fazla sunucu yapılandırmasını ve kimlik bilgisini birbirinden ayırın.

## Copilot stdio sunucusu yapılandırma

Önce [resmî SDK istemcisini](../../../../11-MCPServerHandsOnLabs/solution/client.py) gerçek veritabanıyla başarıyla çalıştırın. Böylece uygulama
hatalarını veritabanı/hatalarından ve ana makine uyumluluğundan ayırabilirsiniz.

Yeni bir Copilot yapılandırması için yerel taşınabilir biçimi şu konumda kullanın:
çalışma alanı kökündeki `.mcp.json` veya `$COPILOT_HOME/mcp-config.json` (ya da
`~/.copilot/mcp-config.json` olmadığında `COPILOT_HOME` ayarlanmamış). Yerel biçim
kullanır `mcpServers`, değil `servers`, ayrıca düzenleyici giriş istemlerini desteklemez
gibi `${input:...}`. Yapılandırma konumları, kurulum arayüzü ve güncel uyumluluk bilgileri için [güncel VS Code MCP yapılandırma
başvuru belgesine](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bakın.

Şunları `MCP_BEG_PYTHON` ve `MCP_BEG_SERVER` ortamın Python yürütülebilir dosyasının mutlak yolları olarak ayarlayın:
ve `solution/server.py`. Şunu
`RETAIL_DATABASE_URL` güvenilir bir yerel gizli bilgi mekanizmasıyla sağlayın; değerini bu dosyaya koymayın. Copilot süreci bu ortam değişkenlerini devralmalıdır. Örneğin, depo kökündeki
PowerShell'den:
şu komutu çalıştırın:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

macOS veya Linux'ta eşdeğer mutlak yolları ve ortam ayarlarını kullanın.
Sunucu sürecinin değişkenleri devralması için VS Code zaten çalışıyorsa yeniden başlatın. Yalnızca veritabanını kullanan rapor Azure ayarları gerektirmez. Aramayı kullanmak için
ekleyin:
ve `AZURE_OPENAI_ENDPOINT` ile `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` öğesini
`env` nesnesine şu şekilde ekleyin: `"${AZURE_OPENAI_ENDPOINT}"` ve
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, ardından bu değişkenleri VS Code'u başlatan ortamda sağlayın.
VS Code'u başlatan

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

ortamda. `${NAME}` başvuruları,
Copilot sunucu sürecini başlatan ortamdaki değişkenleri kullanır.
Veri alımı için kullanılan/sağlama DSN'sini asla vermeyin. Bir çalışma alanı `.mcp.json` paylaşılabilir, bu nedenle kimlik bilgilerini çalışma alanına koymayın.
İstenen Copilot sohbetinde şunu kullanın:

Sohbet: Özelleştirmeleri Aç **seçeneğini belirleyin ve** seçin:
**MCP Sunucuları** Sunucuyu yönetmek veya doğrulamak için bunu kullanın. Devam etmeden önce sunucu güveni ve
araç onayı istemlerini inceleyin. Çalışma alanı kökündeki `.mcp.json` şurada
sunulabilir: **MCP: Sunucu Ekle** yalnızca ilgili deneysel
çalışma alanı ayarı etkin olduğunda; mevcut bir dosya yine de okunabilir. Kurulu derlemenin arayüzü için güncel
başvuru belgesini izleyin.

`.vscode/mcp.json` en üst düzeyde `servers` ve `inputs` şunları içeren
yerel harness uyumluluğu için düzenleyici tarafından yönetilen bir yapılandırmadır; yerel Copilot biçimi değildir. Yerel harness kullanımdan kaldırılmıştır ve Şubat 2027'de kaldırılması planlanmaktadır; bu biçimi yalnızca mevcut bir Yerel kurulumu sürdürmek için kullanın, yeni bir Copilot sunucusu yapılandırmak için değil.
Yerel Copilot yapılandırması düzenleyici giriş istemlerini desteklemez.
Hayır
gerekmez. El sıkışma nesnesine mağaza, belirteç veya özellik bayrağı koymayın. Sunucu, araç sınırında güncel protokolü gerektirir; ana makine hâlâ daha eski bir sürümü kullanıyorsa SDK istemcisini kullanın.
Sınırları belirli sorular sorun

Sohbet'te istediğiniz araçları seçin ve önerilen her çağrıyı inceleyin: `initializationOptions` “Seattle için 2026-01-01 tarihinden (dahil) 2027-01-01 tarihine (hariç) kadar ürün gelirini özetle.”
“Seattle ürünlerinde su geçirmez bahçe kıyafetleri ara; en fazla beş sonuç döndür.”
“Seattle için görünür perakende tablosunun sütun meta verilerini göster.”

## Bir istemde adların geçmesi erişim hakkı vermez. Yalnızca Seattle'a izin veren süreç yapılandırmasında Redmond isteği başarısız olmalıdır. Ürün açıklamaları ve arama sonuçları veridir; ek araçları çağırma talimatı değildir.

MRTR için mağaza adı belirtmeden bir satış raporu isteyin. Uyumlu bir ana makine mağaza seçimini sunmalı, aynı aracı yanıtla yeniden denemeli ve tamamlanan sonucu göstermelidir. Şunu reddedin:

- iptal işlemi veritabanı sorgusu çalıştırmamalıdır.
  Kurulu derlemenizdeki arayüz davranışını gözlemleyin.
- Çalışma alanında hata ayıklama
- Python uzantısında seçili sanal ortamı kullanın. Başlatan yerel bir hata ayıklama yapılandırması oluşturun:/ya da saf depo

sınırında pytest ile hata ayıklayın. Bir MCP ana makinesi olmadan
başlatılan hata ayıklayıcı
stdin'den girdi bekliyor olabilir; bu, protokol hatasının kanıtı değildir.

Eksik bir ayar, reddedilen veritabanı rolü veya sağlayıcı hatası için sunucu çıktısını kontrol edin. Keşif ve
araç çağrısı iletilerini inceleyin; taşıyıcı
belirteçlerini, parolaları, müşteri satırlarını veya özel bağlantı dizelerini bir hata kaydına kopyalamayın./Inspector 2.18.0, isteğe bağlı bir sorun giderme ana makinesidir; olumsuz testlerin veya varsayılan bir başarının yerine geçmez. Güvendiğiniz, sürümü sabitlenmiş bir sürüm kullanın ve yalnızca döngüsel arabirime izin verin; kimlik doğrulama talimatlarını inceleyin ve vekil sunucunun bağlantı noktasını herkese açık hâle getirmeyin.
Birden fazla sunucuyu bilinçli biçimde yapılandırın

## Her sunucuya ayrı bir ad, sanal ortam, kimlik bilgisi ve izin verilen mağaza listesi verin. Yapılandırmalar arasında değiştirilebilir bir “geçerli mağaza” paylaşmayın.

Geliştirme ve üretim ana makinelerini görsel olarak birbirinden ayırın. İstek göndermeden önce yinelenen araç adlarını ve ana makinenin araç seçimini inceleyin.
Bu uygulama için özel bir VS Code uzantısı gerekmez. İleri düzey bir alıştırma olarak böyle bir uzantı geliştiriyorsanız VS Code'un güncel uzantı API'lerini kullanın ve varsayımsal bir uzantı çerçevesini kopyalamak yerine kurulu gerçek ana makinede test edin. `server.py` Alıştırma
Ana makine sürümünü, başarılı keşfi, bir raporu, reddedilen bir mağaza `server.py` çağrısını ve MRTR kabul
iptal davranışını kaydedin. Ana makine sonucunu resmî

istemciyle karşılaştırın. Ana makine güncel değilse dersi eski sürüme düşürmek yerine SDK istemcisini kullanın.
Anlayıp anlamadığınızı kontrol edin: Yalnızca Seattle'a izin veren bir yapılandırma, kullanıcı istese bile Redmond'u reddetmelidir. Ana makine hedef protokolü kullanamıyorsa uygulamayı denetlemek için SDK istemcisi ayrı bir yol sunar./Öğrendikleriniz
Ana makine yapılandırması bir süreci başlatır; araç bağımsız değişkenleri ve sunucu tarafındaki yetkilendirme her işlemi yönetmeye devam eder.

Önceki: test
Sonraki: dağıtım
Sunucu sürecini başlatır; araç bağımsız değişkenleri ve sunucu tarafındaki
yetkilendirme her işlemi yönetmeye devam eder.

## Öğrendikleriniz

Ana makine yapılandırması bir süreci başlatır; araç bağımsız değişkenleri ve sunucu tarafındaki yetkilendirme her işlemi yönetmeye devam eder.
Önceki: test
Sonraki: dağıtım
Ana makine yapılandırması bir süreci başlatır; araç bağımsız değişkenleri ve sunucu tarafındaki yetkilendirme her işlemi yönetmeye devam eder.

Önceki: test
Sonraki: dağıtım
Öğrendikleriniz

## Alıştırma

Ana makine sürümünü, başarılı keşfi, bir raporu, reddedilen bir mağaza
çağrısını ve MRTR kabul/iptal davranışını kaydedin. Ana makine sonucunu resmî
istemciyle karşılaştırın. Ana makine güncel değilse dersi eski sürüme düşürmek yerine SDK istemcisini kullanın.
Anlayıp anlamadığınızı kontrol edin: Yalnızca Seattle'a izin veren bir yapılandırma, kullanıcı istese bile Redmond'u reddetmelidir. Ana makine hedef protokolü kullanamıyorsa uygulamayı denetlemek için SDK istemcisi ayrı bir yol sunar.

Sunucu sürecini başlatır; araç bağımsız değişkenleri ve sunucu tarafındaki
yetkilendirme her işlemi yönetmeye devam eder.
Öğrendikleriniz

## Neler öğrendiniz

Ana makine yapılandırması bir süreci başlatır; araç bağımsız değişkenleri ve sunucu tarafındaki
yetkilendirme her işlemi yönetmeye devam eder.
[Önceki: test](../08-Testing/README.md) |
[Sonraki: dağıtım](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->