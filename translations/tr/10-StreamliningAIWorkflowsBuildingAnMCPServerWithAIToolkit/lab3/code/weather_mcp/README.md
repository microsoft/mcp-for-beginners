# Hava Durumu MCP sunucusu

Türlenmiş araçları, kaynakları ve istemleri öğrenin.
Bu ders şu hedefleri kullanır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython kullanın **3.13.17**, MCP SDK **2.3.0**, isteğe bağlı debugpy **1.8.22**,
ve isteğe bağlı Inspector **2.18.0**. Hava durumu verileri deterministik bir test verisidir,
gerçek zamanlı bir tahmin değildir; harici bir hava durumu hesabı gerekmez.

Bu, çalıştırılabilir eşlikçi örneğidir [Laboratuvar 3](../../README.md). Bir araç
hava durumu sorgusunu çalıştırır, bir kaynak test verisini açıklar ve bir istem modele
yeniden kullanılabilir bir istek sağlar.

## Yükleyin ve çalıştırın

Bu dizinde PowerShell'den:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Sunucuyu çalışır durumda bırakın. Uç noktası `http://127.0.0.1:3001/mcp`.
Bunun yerine stdio kullanmak için şunu çalıştırın `& $python .\src\__init__.py stdio` bir MCP
istemcisi aracılığıyla; stdout protokol mesajlarına ayrılmıştır. İşiniz bittiğinde HTTP sunucusunu şu tuşla durdurun:
İşiniz bittiğinde Ctrl+C tuşlarına basın.

uv için şunu ayarlayın `UV_PROJECT_ENVIRONMENT` örneğin kısa ve özel bir yol
`$env:TEMP\mcp10-weather-uv`. Commit edilmiş geçişli çözümlemeyi kullanmak için şunu çalıştırın
`uv sync --frozen --extra dev
--python 3.13.17`, ardından `uv run --frozen python src/__init__.py http`.
Modülün [kurulum ve platform notlarına bakın](../../../README.md#install-and-test-the-complete-module).

## Tüm özellikleri uygulayın

Şu yönergeleri izleyin: [paylaşılan Inspector kurulumunu](../../../inspector/README.md) yerine
eski Inspector 2.0 bağımlılık paketini yükleyin. Bu isteğe bağlıdır ve
sunucunun çalışma zamanı bağımlılıklarının parçası değildir.

| İşlem | Girdi | Beklenen sonuç |
| --- | --- | --- |
| `server/discover` | Argüman yok | Şunları içerir: `2026-07-28` ve sunucu kimliğini |
| `tools/list` | Argüman yok | `get_weather` girdi ve çıktı şemalarıyla |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, ve sentetik veri kaynağı |
| `resources/read` | `weather://guide` | Test verisini açıklar |
| `prompts/get` | `weather_report`, Seattle | Sentetik veri uyarısı |

Kaynakları ve istemleri okumadan önce listeleyin. Boş konumlar şu sonucu üretir:
şu değere sahip bir araç sonucu `isError: true`; eksik kaynaklar JSON-RPC hatası döndürür
`-32602`. SDK gerekli olanları sağlar: `resultType`, kimlik meta verileri ve
özel protokol serileştirmesi olmadan önbellek ipuçları.

Agent Builder için yerel Streamable HTTP uç noktasını elle ekleyin ve
kullanılabilir dağıtımlarınızdan birini seçin. Herhangi bir `.aitk` yapılandırma veya otomatik
bağlantı sağlanmaz. Bulutta barındırılan bir aracı loopback sunucunuza erişemez.

## Hata ayıklama ve test

Mevcut dinleyiciyi durdurun, VS Code'da bu ortamı seçin ve başlatın:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Python Debugger'ı şuna bağlayın: `127.0.0.1:5678`içinde bir kesme noktası belirleyin `get_weather`,
ve Inspector'ı ayrı olarak bağlayın. Önceden yapılandırılmış birleşik bir başlatma profili yoktur. Otomatik doğrulama için şunu yükleyin:
modül kökü test ortamı
[modül kökü test ortamı](../../../README.md#install-and-test-the-complete-module),
ardından modül dizininden çalıştırın:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testler, gerçek SDK üzerinden hava durumu aracını, kaynağı ve istemi kapsar.
Görsel hata ayıklama ve Agent Builder bağlantıları etkileşimli bir kontrol gerektirir.

## HTTP'yi güvenli yapılandırın

Şunu ayarlayın: `PORT` başlangıçtan önce başka bir bağlantı noktası seçmek için ve istemci URL'sini güncelleyin.
Sunucu yalnızca karşılık gelen loopback Host değerini/ve Origin değerini kabul eder. Sunucuda
kimlik doğrulaması yoktur: tünel üzerinden yayımlamayın veya herkese açık şekilde bağlamayın.
Üretim ortamında yetkilendirme, TLS, yalıtım ve kullanıcı başına izinler için bkz.
şu [dağıtım sınırı](../../../README.md#connect-and-deploy-safely).

## Sorun giderme

- 3001 numaralı bağlantı noktası kullanımda olduğundan dinleyici başlatılamıyorsa diğer
  sunucuyu durdurun veya şunu ayarlayın: `PORT` ve istemci URL'nizi güncelleyin.
- Inspector bağlanamıyorsa sunucunun çalıştığını ve
  loopback URL için HTTP'yi veya Python komutu için stdio'yu seçtiğinizi kontrol edin.
- Bir araç geçersiz konum bildirirse, en fazla
  120 karakterlik boş olmayan bir dize sağlayın. Eksik kaynak bir protokol hatasıdır, hava durumu verisi değildir.

Şuraya dönün: [Laboratuvar 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->