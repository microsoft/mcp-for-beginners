# MCP Inspector ile Hata Ayıklama

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Başlangıç. **Tahmini süre:** Kurulum hariç 30–45 dakika.
**Ön koşul:** [İlk sunucunuz](../01-first-server/README.md) ve
[Streamable HTTP](../06-http-streaming/README.md).

**İzlenecek yol:** [Önceki: Streamable HTTP](../06-http-streaming/README.md) |
[Sonraki: MCP güvenliği](../../02-Security/README.md).

> [!NOTE]
> Bu kılavuzdaki ağ örnekleri **Streamable HTTP** aktarımını
> (`--transport http`) ve sunucunun `/mcp` uç noktasını kullanır. Eski HTTP+SSE
> aktarımı (`/sse` uç noktası) MCP spesifikasyonunda kullanımdan kaldırılmıştır `2025-03-26`; bunu
> `--transport sse` yalnızca henüz geçiş yapmamış eski sunucuları test etmek için kullanın.

MCP Inspector **MCP Inspector** MCP sunucularınızı tam kapsamlı bir yapay zekâ ana makine uygulamasına ihtiyaç duymadan etkileşimli olarak test edip sorunlarını gidermenizi sağlayan vazgeçilmez bir hata ayıklama aracıdır. Onu "MCP için Postman" gibi düşünebilirsiniz: İstek göndermek, yanıtları görüntülemek ve sunucunuzun davranışını anlamak için görsel bir arayüz sunar.

## Öğrenecekleriniz

Inspector'ı bir sunucuya bağlamayı, araçlarını ve yanıtlarını incelemeyi, istek sorunlarını gidermek için hata
ayrıntılarını kullanmayı.

## MCP Inspector'ı neden kullanmalı?

MCP sunucuları oluştururken sık sık şu zorluklarla karşılaşabilirsiniz:

- **"Sunucum çalışıyor mu ki?"** - Inspector bağlantı durumunu gösterir
- **"Araçlarım doğru kaydedildi mi?"** - Inspector kullanılabilir tüm araçları listeler
- **"Yanıt biçimi ne?"** - Inspector tüm JSON yanıtlarını görüntüler
- **"Bu araç neden çalışmıyor?"** - Inspector ayrıntılı hata iletilerini gösterir

## Ön koşullar

- Node.js 26.14.0 LTS (komut satırı denetimleri için kullanılır)
- npm (Node.js ile birlikte gelir)
- Test edilecek bir MCP sunucusu (bkz. [Modül 3.1 - İlk Sunucu](../01-first-server/README.md))

## Kurulum

Inspector 2.17.0, bir [yukarı akış güvenlik duyurusundan](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
etkilenmiştir. Bunun yerine yamalı 2.18.0 sürümünü kullanın.

Bu komutların çalışması için Inspector 2.18.0 sürümünün npm kayıt defterinizde bulunması gerekir.
Kayıt defteri bu sürümü bulamazsa, eski bir sürüm kullanmak yerine
[kaynak koddan derleme yönergelerini](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
yalnızca CLI alternatifi olarak kullanın.

### Seçenek 1: npx ile çalıştırma (Hızlı test için önerilir)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Seçenek 2: Genel olarak yükleme

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Seçenek 3: Projenize ekleme

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Şuraya ekleyin: `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Sunucunuza bağlanma

Protokol dönemini seçin **modern** kullanıcı arayüzünde. CLI komutlarına
`--protocol-era modern`eklenmelidir; geçici bir hedef için varsayılan eski olabilir.
Yukarıdaki kaynak koddan derleme alternatifi CLI içindir, web kullanıcı arayüzü için değil.

Eksiksiz bir yerel örnek için
[TypeScript ile ilk sunucu kılavuzunu](../01-first-server/solution/typescript/README.md):
izleyip derleyin, ardından araçları listelemek için Inspector CLI komutunu kullanın: `add`
Aşağıdaki komutlarda yer tutucu sunucu yolları kullanılmıştır; bunları kendi sunucunuzun
yollarıyla değiştirin.

### stdio sunucuları (Yerel işlem)

Standart girdi ve/çıktı üzerinden iletişim kuran sunucular için:

Inspector sunucuyu asgari bir ortamla başlatır; bu nedenle kabuk değişkenleri
otomatik olarak aktarılmaz. Yalnızca hassas olmayan değerler için `-e` kullanın.
Kimlik bilgileri gerektiren sunucular için, sırları bağımsız değişkenlere koymak yerine
ortamınıza uygun güvenli bir kimlik bilgisi mekanizması kullanın.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Komut bağımsız değişkenleri işlem listelerinde ve kabuk geçmişinde görünebilir. Gerçek
kimlik bilgilerini komut satırına koymayın.

### Streamable HTTP sunucuları (Ağ)

HTTP hizmetleri olarak çalışan sunucular için:

1. Önce sunucunuzu başlatın:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector'ı başlatıp bağlanın:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector arayüzüne genel bakış

Aşağıdaki kavramsal diyagram bir Inspector oturumunu gösterir; mevcut kullanıcı arayüzünün
birebir ekran görüntüsü değildir:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Araçları test etme

### Kullanılabilir araçları listeleme

Girdi şeması, bir aracın kabul ettiği parametreleri tanımlar.

1. sekmesine **Araçlar** tıklayın
2. Inspector otomatik olarak çağırır: `tools/list`
3. Kayıtlı tüm araçları şu bilgilerle birlikte görürsünüz:
   - Araç adı
   - Açıklama
   - Girdi şeması (parametreler)

### Bir aracı çağırma

1. Listeden bir araç seçin
2. Formda gerekli parametreleri doldurun
3. Şuna **Aracı çalıştır**
4. tıklayın

**Sonuçlar panelinde yanıtı görüntüleyin**

Örnek: Hesap makinesi aracını test etme

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Bu örnek niteliğinde bir sonuçtur; tam metin sunucuya bağlıdır.

Araç hatalarını ayıklama

Bir araç başarısız olduğunda Inspector şunları gösterir:
Aşağıdaki örnek, örnek niteliğinde bir protokol hatasıdır. Bazı araç hataları bunun yerine `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

şunu içeren bir araç sonucu döndürür:
| Yaygın hata kodları: | Kod |
|------|---------|
| -32700 | Anlamı (Ayrıştırma hatası) |
| -32600 | geçersiz JSON |
| -32601 | Geçersiz istek |
| -32602 | Yöntem bulunamadı |
| -32603 | Geçersiz parametreler |

---

## İç hata

### Kaynakları test etme

URI bir kaynağı tanımlar; MIME türü ise kaynağın döndürdüğü içeriğin türünü
tanımlar; örneğin `application/json`.

1. sekmesine **Kaynaklar** tıklayın
2. Inspector şunu çağırır: `resources/list`
3. Şunları görürsünüz:
   - Kaynak URI'leri
   - Adlar ve açıklamalar
   - MIME türleri

### Bir kaynağı okuma

1. Bir kaynak seçin
2. Şuna **Kaynağı oku**
3. tıklayın

**Döndürülen içeriği görüntüleyin:** Örnek çıktı

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Sunucunuzun kaynağı ve içeriği farklı olacaktır.

### İstemleri test etme

1. İstemleri listeleme **sekmesine** İstemler
2. tıklayın `prompts/list`
3. Inspector şunu çağırır:

### Kullanılabilir istem şablonlarını görüntüleyin

1. İstem alma
2. Bir istem seçin
3. Gerekli bağımsız değişkenleri doldurun **Şuna**
4. İstemi al

---

## tıklayın

Oluşturulan istem iletilerini görüntüleyin `2026-07-28` İleti günlüğü analizi
`initialize` İleti günlüğü MCP protokol iletilerini gösterir.
için `server/discover`el sıkışma gerekmez ve önce bir istek gönderilmesi zorunlu değildir. Her sunucu
uygulamalıdır
; istemci bu yöntemi çağırabilir veya her istek kendi sürümünü ve yeteneklerini taşıdığından normal bir `_meta`.

isteği önce gönderebilir. **Aşağıdaki iki döküm**, iki geçerli sıralama örneğidir
; bunlar
Inspector'ın ya da başka herhangi bir istemcinin izlediği bir kural değildir. Okunabilirlik için zorunlu istek üst verileri ve içerikleri çıkarılmış, kısaltılmış örneklerdir. Tam istekler için
[ham HTTP örneğini](../08-testing/README.md#manual-testing) kullanın.

**Örnek A: Bu istemci önce keşif yapar.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Örnek B: Bu istemci keşfi atlar.** `tools/list` Örnek A: Bu istemci keşfi atlar
ilk modern

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

isteğidir ve başarılı olur: `first-request-without-discovery` Örnek B: Bu istemci keşfi atlar
[Ortak](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) adımı
gerçek bir sunucuya karşı denetler. Şununla çalıştırın:
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Dikkat edilmesi gerekenler

- **İstek/Yanıt çiftleri**: Her `→` için eşleşen bir `←`
- **Hata iletileri**: Yanıtlarda `"error"` öğesini arayın
- **Zamanlama**: Uzun aralıklar performans sorunlarına işaret edebilir
- **Protokol sürümü**: Her isteğin `_meta` alanı, sunucunun desteklediği sürümü belirtir `supportedVersions`; desteklenmeyen bir sürüm hata döndürür `-32022`

---

## VS Code entegrasyonu

Inspector'ı doğrudan VS Code'dan çalıştırabilirsiniz:

### launch.json kullanımı

Derlenmiş [TypeScript ile ilk sunucu örneğini](../01-first-server/solution/typescript/README.md)
VS Code çalışma alanı olarak açın. Aşağıdaki yapılandırmalar onun
`build/index.js`dosyasını kullanır; önce örneği derleyin.

Önce ortamda yeni ve rastgele bir `MCP_INSPECTOR_API_TOKEN` değer oluşturun
ve VS Code'u bu ortamdan başlatın. Örneğin, Node.js kullanılabilir durumdayken bir kabukta:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

VS Code'u bu ortamdan başlatın; böylece görevleri ve başlatma yapılandırması
aynı değeri devralır. Belirteci paylaşmayın.

Şuraya ekleyin: `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Görevleri kullanma

Şuraya ekleyin: `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Görev ve tarayıcı, ortamdan sağlanan aynı belirteci kullanır. Görev, Inspector'ın kendi tarayıcı penceresini
kapatır; onun `endsPattern` web hizmetinin hazır iletisini bekler. Belirteci ve yerel URL'yi gizli tutun.
Yaygın hata ayıklama senaryoları

---

## Senaryo 1: Sunucu bağlanmıyor

### Belirtiler

**Inspector "Bağlantı kesildi" gösteriyor veya "Bağlanıyor..." durumunda takılı kalıyor:** Denetim listesi

**✅ Sunucu komutu doğru mu?:**
1. ✅ Tüm bağımlılıklar yüklü mü?
2. ✅ Sunucu yolu mutlak mı, yoksa geçerli dizine göreli mi?
3. ✅ Gerekli ortam değişkenleri ayarlı mı?
4. Hata ayıklama adımları

**Senaryo 2: Araçlar görünmüyor:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Belirtiler

**Araçlar sekmesinde boş liste görünüyor:** Olası nedenler

**Sunucu başlatılırken araçlar kaydedilmemiş:**
1. Sunucu başlatıldıktan sonra çökmüş
2. boş dizi döndüren işleyici
3. `tools/list` Hata ayıklama adımları

**İleti günlüğünü kontrol edip:**
1. yanıtını arayın `tools/list` Araç kaydetme kodunuza günlük kaydı ekleyin
2. şunun
3. dekoratörlerinin bulunduğunu doğrulayın `@mcp.tool()` Python (Senaryo 3: Araç hata döndürüyor)

### Belirtiler

**Araç çağrısı hata yanıtı döndürüyor:** Hata ayıklama yaklaşımı

**Hata iletisini dikkatlice okuyun:**
1. Parametre türlerinin şemayla eşleştiğini denetleyin
2. try
3. catch ekleyip ayrıntılı hata iletileri verin/Yığın izleri için sunucu günlüklerini denetleyin
4. Geliştirilmiş hata işleme örneği

**Senaryo 4: Kaynak içeriği boş:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Belirtiler

**Kaynak döndürülüyor ancak içerik boş veya null:** Denetim listesi

**✅ Dosya yolu veya URI doğru:**
1. ✅ Sunucunun kaynağı okuma izni var
2. ✅ Kaynak içeriği doğru şekilde döndürülüyor
3. Inspector'ın gelişmiş özellikleri

---

## Özel üstbilgiler

### HTTP ve SSE (Bu komutlarda yer tutucu bir belirteç kullanılır. Gerçek kimlik bilgilerini komut)

satırına geçirmeyin; başka işlemler veya kabuk geçmişi bunları açığa çıkarabilir.
Inspector hataları için yığın izleri

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### veya

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (Inspector başarısız olduğunda tam yığın izlerini yazdırmasını sağlar. Sunucunuzun ne yaptığını görmek için Inspector'ın web kullanıcı arayüzünde gösterdiği stderr çıktısına ve geçmiş panelindeki iletilere bakın. `DEBUG`) Oturumları kaydetme

### Inspector, daha sonra analiz etmek üzere ileti günlüklerini dışa aktarabilir:

İleti panelinde
1. Günlüğü dışa aktar **seçeneğine tıklayın** JSON dosyasını kaydedin
2. Paylaşmadan önce kimlik bilgilerini, belirteçleri, kişisel verileri ve diğer
3. hassas bilgileri günlükten kaldırın.
   En iyi uygulamalar

---

## Erken ve sık test edin

1. **- Inspector'ı yalnızca sorun çıktığında değil, geliştirme sırasında da kullanın** Basit başlayın
2. **- Karmaşık araç çağrılarından önce temel bağlantıyı test edin** Şemayı denetleyin
3. **- Hataların çoğu, parametre türlerinin uyuşmamasından kaynaklanır** Hata iletilerini okuyun
4. **- MCP hataları genellikle açıklayıcıdır** Inspector'ı açık tutun
5. **- Geliştirme sırasında sorunları yakalamanıza yardımcı olur** Özet

---

## Inspector, sunucu özelliklerini keşfedip çağırmanıza ve

yanıtları incelemenize yardımcı olur. Bu dersteki örnekler için modern protokol modunu kullanın.
Anladıklarınızı kontrol edin

## Araçları listelediğinizde Inspector ne gösterir?

1. Başarılı bir yerel araç çağrısı, uzak bir dağıtımın güvenli olduğunu kanıtlar mı?
2. Araç listesi sunucudaki kullanılabilir araçları açıklar. Başarılı bir çağrı,

davranışı denetlemeye yardımcı olur ancak uzak bir dağıtımın güvenli olduğunu kanıtlamaz.
Sırada ne var?

## Şununla devam edin:

MCP güvenliği [. Ardından](../../02-Security/README.md)basit kimlik doğrulama
[ve](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)üzerinde çalışın; sonra
[Microsoft Entra güvenliği](../../05-AdvancedTopics/mcp-security-entra/README.md).
konusunu inceleyin. Ardından [test](../08-testing/README.md) ve
[dağıtım](../09-deployment/README.md).

---

## konusuna geri dönün.

- [Ek kaynaklar](https://github.com/modelcontextprotocol/inspector)
- [MCP Inspector GitHub deposu](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Specification - Protocol Messages](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->