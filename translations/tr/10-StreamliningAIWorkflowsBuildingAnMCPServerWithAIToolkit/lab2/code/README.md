# Tarayıcı aracısı örneği

CPython kullanın **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, ve isteğe bağlı debugpy **1.8.22**.
Bu ders şu sürümleri hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sunucu, sürümü sabitlenmemiş harici bir sunucuyu başlatmak yerine Playwright'ı doğrudan sarmalar
MCP sunucusu.

Bu, şu içeriğin çalıştırılabilir eşlikçisidir: [Lab 2](../README.md). Bir MCP
sunucusunu paketlenmiş bir sayfa için, istemciyi ise tek salt okunur aracını çağırmak için başlatır.
Aşağıdaki komutları çalıştırmadan önce Python 3.13.17'yi yükleyin.

## Yükleme ve çalıştırma

PowerShell'de bu dizinden:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Kimlik bilgisi gerektirmeyen varsayılan yapılandırma stdio kullanır. Sunucuyu açıkça keşfeder,
protokolü yazdırır `2026-07-28`ve sayfa başlığı
`MCP browser lesson` ile üç başlığın özetini döndürür. Chromium gezinir
`https://lesson.invalid/`ancak Playwright bu isteği şu kaynaktan karşılar:
`lesson.html`; diğer tüm ağ istekleri iptal edilir.

uv için `UV_PROJECT_ENVIRONMENT` eşitlemeden önce kısa, özel yola ayarlayın. Şu komutları çalıştırın:
`$env:TEMP\mcp10-browser-uv` eşitlemeden önce kısa, özel yola ayarlayın. Şu komutları çalıştırın:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Modülün kurulum ve platform notlarına
[bakın.](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP kullanın

Bir terminalde bu örnek dizinine dönün ve `$python` oluşturduğunuz ortamın yorumlayıcısına
ayarlayın. pip için:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv için proje ortamını, `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

için kullandığınız yolun aynısına ayarlayın:

```powershell
& $python .\browser_server.py http
```

İkinci bir terminalde bu örnek dizinine dönün ve `$python` oluşturduğunuz ortamın
yorumlayıcısına ayarlayın. pip için:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv için proje ortamını, `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

için kullandığınız yolun aynısına ayarlayın:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` Ardından istemciyi iki ortamdan biriyle başlatın:/dinleyici ve Host
Origin izin listesini birlikte değiştirir. İstemci URL'sini de güncelleyin. Sunucu yalnızca döngüsel arayüzde dinler; bu
kimlik doğrulaması olmayan eğitim sunucusunu herkese açık hâle getirmeyin. İşiniz bittiğinde Ctrl+C ile durdurun.

## İsteğe bağlı Microsoft Foundry çıkarımı

Araç kullanabilen mevcut bir dağıtımı kullanın. Uç nokta, HTTPS
kaynak temel URL'si olmalıdır; proje URL'si veya sonu `/openai/v1/`.
ile biten bir URL olmamalıdır. Kimlik bilgilerini kaynak denetimine değil, terminalinize veya onaylı bir gizli bilgi yöneticisine ayarlayın. Örneğin:
ile biten bir URL olmamalıdır. Kimlik bilgilerini kaynak denetimine değil, terminalinize veya onaylı bir gizli bilgi yöneticisine ayarlayın. Örneğin:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Bu, ücretli çıkarımı etkinleştirir. İstemci
[v1 chat-completions API'sini](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
dağıtım adınızla, eşzamansız çağrılarla, otomatik çıkarım yeniden denemeleri olmadan ve sınırlandırılmış bir araç döngüsüyle çağırır.
MCP Sampling'i veya kullanımdan kaldırılmış bir GitHub Models uç noktasını kullanmaz. Eksik kimlik bilgilerini ya da kullanılamayan dağıtımları sabit kodlanmış bir modelle değiştirmek yerine sağlayıcı hatalarını bildirin.
MCP Sampling'i veya kullanımdan kaldırılmış bir GitHub Models uç noktasını kullanmaz. Eksik kimlik bilgilerini ya da kullanılamayan dağıtımları sabit kodlanmış bir modelle değiştirmek yerine sağlayıcı hatalarını bildirin.
MCP Sampling'i veya kullanımdan kaldırılmış bir GitHub Models uç noktasını kullanmaz. Eksik kimlik bilgilerini ya da kullanılamayan dağıtımları sabit kodlanmış bir modelle değiştirmek yerine sağlayıcı hatalarını bildirin.

## İnceleme, hata ayıklama ve test

Şu [paylaşılan Inspector yönergelerini](../../inspector/README.md) kullanarak
`browser_server.py stdio` veya HTTP uç noktasıyla. Şunu çağırın: `inspect_lesson_page`
ile `{}`. Chromium yoksa araç hatası oluşur: sistem tarayıcısının uyumlu olduğunu varsaymak yerine tarayıcı yükleme komutunu çalıştırın.
. Chromium yoksa araç hatası oluşur: sistem tarayıcısının uyumlu olduğunu varsaymak yerine tarayıcı yükleme komutunu çalıştırın.

Python kesme noktaları için VS Code'da bu sanal ortamı seçin ve
betiği Python Debugger üzerinden başlatın ya da şunu çalıştırın:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Hata ayıklayıcıyı 5678 numaralı bağlantı noktasına bağlayın ve istemciyi ayrıca bağlayın.
Önceden yapılandırılmış bir Toolkit hata ayıklama profili eklenmemiştir.

Tüm testler için [modül kökünde bir doğrulama ortamı oluşturun](../../README.md#install-and-test-the-complete-module),
ve ardından modül dizininden şunu çalıştırın:

```powershell
& $python -m pytest -q tests
```

Bu, gerçek tarayıcı yürütmesini, modern stdio/ve HTTP keşfini ve tel üzerindeki
meta verileri, türlenmiş sağlayıcı araç mesajlarını ve geçersiz sağlayıcı çağrılarını kapsar. Canlı
Foundry çıkarımı ve görsel ana makineler ayrıca etkileşimli doğrulama gerektirir.

## Sorun giderme

- Tarayıcı aracı Chromium'un eksik olduğunu bildirirse şunu çalıştırın:
  `& $python -m playwright install chromium` aynı ortamda.
- HTTP bağlantısı kurulamıyorsa önce sunucuyu başlatın, URL'yi ve bağlantı noktasını denetleyin
  ve bu bağlantı noktasını kullanan diğer sunucuları durdurun.
- Eğer `server/discover` zaman aşımına uğrarsa seçili Python sürümünü ve
  ortamını denetleyin; sunucu hatalarını kontrol edin. Zaman aşımı, keşfin tamamlanmadığı anlamına gelir; bunu başarılı bir çalıştırma olarak değerlendirmeyin veya sessizce daha eski bir
  protokol kullanmayın. stdio kullanılamamaya devam ederse yerel
  protokol kullanmayın. stdio kullanılamamaya devam ederse yerel
  [Streamable HTTP adımlarını](#use-streamable-http) deneyin.
- Eğer `--model` eksik ortam değişkenleri bildirirse yukarıda açıklanan üç
  `AZURE_OPENAI_...` değeri ayarlayın. Dağıtım erişimini ve
  sağlayıcı hata ayrıntılarını denetleyin; kimlik bilgilerini kaynak dosyalarına koymayın.

Şuraya dön: [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->