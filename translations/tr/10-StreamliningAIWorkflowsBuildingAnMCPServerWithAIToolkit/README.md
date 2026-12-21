# Microsoft Foundry Toolkit ile MCP iş akışları oluşturun

Önceki yolculuk dersi: [Modül 07: İlk kullanımdan çıkarılan dersler](../07-LessonsfromEarlyAdoption/README.md).
MCP kavramlarını bir tarayıcı aracısına, hava durumu sunucusuna ve
yetkilendirilmiş Git/düzenleyici iş akışına uygulayın.
Bu ders şu hedefi temel alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu, **orta düzey** başlangıç yolunun devamıdır. Önce MCP istemcileri, sunucuları ve araçları hakkındaki
önceki dersleri tamamlayın. Her laboratuvar 45–90 dakika sürer;
**45–90 dakika**, yazılım kurulumu, indirmeler ve tüm bulut
kaynaklarının sağlanması hariçtir. Laboratuvarlar birbirinin üzerine kurulur; Inspector sayfası
2–4. laboratuvarlarda kullanılan isteğe bağlı bir başvuru kaynağıdır.

Bir **aracı,** bir görevi yerine getirmek için model ve araçları kullanan bir uygulamadır.
Görev **ana makinesi** aracıyı çalıştırır, MCP **istemcisi** onu bir
**sunucuya**, bağlar ve sunucu araçlar gibi yetenekler sunar. Araç bir
işlem gerçekleştirir; kaynak veri sağlar; istem ise yeniden kullanılabilir bir ileti
şablonu sunar. Bir **dağıtım,** sağlayıcınızın bir model örneğine verdiği addır.
Örneğin, tarayıcı laboratuvarının Python aracısı ana makinedir, `mcp.Client` ise
istemcidir ve tarayıcı bağdaştırıcısı sunucudur.
**stdio** yerel bir istemciyle sunucuyu standart girdi ve çıktı üzerinden bağlar.
Streamable HTTP bunun yerine HTTP isteklerini kullanır; `127.0.0.1` geçerli
bilgisayarın döngüsel geri besleme adresidir; genel ağ adresi değildir.

## Öğrenme yolu

| Laboratuvar | Öğrenecekleriniz | Çalıştırılabilir örnek |
| --- | --- | --- |
| [1: Modelleri ve aracıları keşfetme](lab1/README.md) | Dağıtımları karşılaştırma, istemler tasarlama ve ana makine/istemci/sunucu sınırını belirleme | Yalnızca arayüz kullanılan bu alıştırmada MCP sunucusu yoktur |
| [2: Tarayıcı aracısı bağlama](lab2/README.md) | Araçları keşfetme, Chromium'u otomatikleştirme ve araç çağrılarını model sağlayıcısına çevirme | [Tarayıcı bağdaştırıcısı ve aracı](lab2/code/README.md) |
| [3: Hava durumu sunucusu oluşturma](lab3/README.md) | Türlenmiş araçlar, kaynaklar ve istemler yayımlama; stdio ve HTTP'de hata ayıklama | [Hava durumu örneği](lab3/code/weather_mcp/README.md) |
| [4: Geliştirme iş akışını otomatikleştirme](lab4/README.md) | GitHub klonlama ve düzenleyici başlatma işlemlerine yetki verme; harici yazma işlemleri olmadan test etme | [Git/düzenleyici örneği](lab4/code/github_mcp_server/README.md) |

Özgün [atölye videosu](https://youtu.be/r34Csn3rkeQ) ve ekran görüntüleri
bu geçişten öncesine aittir. Eski Toolkit şablon dosyalarını yeniden
oluşturmaya çalışmak yerine depodaki kodu ve komutları kullanın.

## Sürümler ve önkoşullar

Yeniden üretilebilir temel sürüm CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, ve isteğe bağlı Inspector **2.18.0** ile Node.js **26.14.0 LTS**.
Model sağlayıcısı ve tarayıcı kitaplığı sabitlemeleri, test edilmiş ve kullanılabilir sürümlerdir;
yayımlanmış en yeni paketler oldukları iddiasını taşımazlar.

Önce Python ve Git'i yükleyin. Görsel alıştırmalar için VS Code'u,
Python ve Python Debugger uzantılarını ve
[Microsoft Foundry Toolkit'i](https://github.com/microsoft/foundry-dev-tools).
yükleyin. GitHub Copilot isteğe bağlıdır. Varsayılan tarayıcı ve
hava durumu/akışları veya otomatik testler için Azure kaynağına ya da kimlik bilgisine gerek yoktur.

**Microsoft Foundry** güncel ürün adıdır. Toolkit kullanıcı arayüzü etiketleri ve
sağlayıcı kullanılabilirliği, uzantı sürümüne ve hesaba bağlıdır. Model
dağıtım adı kaynağınıza aittir; eski bir ekran görüntüsündeki model adını
kullanmayın. İsteğe bağlı aracı şu uç noktayı kullanır:
[Microsoft Foundry Models'taki Azure OpenAI v1 API'si](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
uç noktasında `/openai/v1/`; kullanımdan kaldırılmış GitHub Models uç noktasını veya tarihi geçmiş bir önizleme API'sini kullanmaz.

## Modülün tamamını yükleyin ve test edin

Bu PowerShell komutlarını bu dizinden çalıştırın. Kısa bir sanal ortam
yolu, Windows'un eski maksimum yol uzunluğu sınırını `pywin32` bağımlılıkta aşmayı önler.
Başka bir projenin yorumlayıcısını yeniden kullanmak yerine yeni bir ortam oluşturun.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Testlerin sıfırdan farklı sayıda çalışmasını ve hiçbirinin başarısız olmamasını bekleyin. Aracının varsayılan çalıştırması
Chromium'u başlatır, paketlenmiş bir sayfaya gider ve şunu yazdırır: `resultType: "complete"` değeri
`structuredContent.title` olarak `MCP browser lesson`belirtilmiştir. Model çağrısı yapmaz.
macOS/ve Linux'ta `python3`kullanın; `/tmp/mcp10-env`gibi kısa bir yol ve bu
ortamın `bin/python`dosyasını kullanın. Playwright'ın Linux sistem önkoşulları için şu gerekebilir:
`python -m playwright install --with-deps chromium`.

Depoya eklenen kilit dosyaları, bağımlılıkların tam sürümlerini ve özetlerini kaydeder. pip'e
alternatif olarak uv'yi yükleyin **0.13.10** ve şu komutu çalıştırın:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Bunlar, yüklenmiş Python dağıtımları değil, kaynak kod üzerinden çalıştırılan derslerdir. Bir
paket barındırıcısı kullanılamıyorsa onaylanmış bir yansıyı kullanın veya TLS
sorununu çözün; sertifika doğrulamasını devre dışı bırakmayın. Bkz.
[Inspector kurulumu](inspector/README.md) isteğe bağlı kaynak koddan derleme yolu için.

### Bağımlılıkları değiştirme

Şunları `pyproject.toml`, `uv.lock`ve `requirements.lock` eşzamanlı tutun. Bağımlılıkta
bilinçli bir değişiklik yaptıktan sonra, bu dizinden her iki kilit dosyasını yeniden oluşturmak için
belgelenen uv sürümünü kullanın:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Gerektiğinde yukarıdaki sürüm temelini güncelleyin. Sample doğrulama iş akışı,
manifestin `uv.lock` ile eşleştiğini ve özetleri doğrulanmış
gereksinimlerin dondurulmuş bir dışa aktarımla eşleştiğini denetler. Ardından belgelenen her iki yükleme yolunu, ayrı ve temiz ortamlarda test eder;
yerel HTTP istemci/sunucu
testleri ve tarayıcı aracısının varsayılan yerel sayfa akışı da buna dahildir. Bu denetimler
isteğe bağlı canlı model erişimini, Azure'da oturum açmayı veya harici GitHub yazma işlemlerini doğrulamaz.

## Bağlantıyı anlama

Bu örneklerde keşif, istemcinin sunucunun kimliğini, desteklenen sürümleri ve yeteneklerini öğrenmesini sağlar.
İstemci şu komutu kullanır:
`Client(..., mode="2026-07-28")` ardından
`client.session.send_discover("2026-07-28")`gelir; türlenmiş yanıtı doğrular
ve kullanmaya başlar. Bu, açıkça belirlenmiş sürüm kipinin doldurduğu yapay keşif önbelleğini atlar.
Duyurulan sürümü denetler ve hiçbir zaman
kipine `initialize`geri dönmez. SDK 2.3.0, istek başına sürümü, istemci yeteneğini
ve kimlik üst verilerini, HTTP `Mcp-Method`/`Mcp-Name` başlıklarını ve sunucu kimliğini
önbellek ipuçlarını ve `resultType`yönetir. Her HTTP isteği kendi başına yeterlidir;
örnekler `Mcp-Session-Id`kullanmaz; devam ettirilebilir SSE veya örtük bağlantı durumu da kullanmaz.

Testler, araçlar, kaynaklar ve istemler için SDK yollarını çalıştırır. Bunlarda
yapay hava durumu verileri, geçici bir yerel Git deposu, yakalanmış bir düzenleyici
çağrısı ve benzetilmiş sağlayıcı yanıtları kullanılır. GitHub deposu oluşturmaz,
düzenleyici açmaz, Azure'a dağıtım yapmaz veya model maliyetine yol açmazlar.

## Güvenli biçimde bağlanın ve dağıtım yapın

Masaüstü araçları için stdio'yu tercih edin. HTTP yalnızca şu adrese bağlanır: `127.0.0.1`; Host/Origin
izin verilenler listesi etkindir. Bulutta barındırılan bir aracı, yerel döngüsel geri besleme
adresinize erişemez. Laboratuvarlardaki HTTP sunucularının kimlik doğrulaması yoktur ve bunlar üretim
hizmetleri değildir. Bunları genel tüneller üzerinden kullanıma açmayın veya bağlanma adresini
olarak `0.0.0.0` değiştirip kestirme yol izlemeyin.

Üretim için TLS'yi, hedef kitleye bağlı belirteçlerle MCP yetkilendirmesini,
kullanıcı başına araç izinlerini, açık bir kaynak izin verilenler listesini, kotaları, zaman aşımlarını
ve yalıtılmış çalışanları uygulayın. Sağlayıcı kimlik bilgilerini MCP sunucularına
iletmeyin veya sunucu/sayfası metnini değişiklik yapma yetkisi olarak kabul etmeyin. Dağıtımdan önce
[MCP güvenlik en iyi uygulamalarını](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
inceleyin.

## Sorun giderme

- Eğer `python --version` 3.13.17 değilse, bu sürümü yükleyin ve kilit dosyasını yüklemeden önce
  ortamı yeniden oluşturun.
- Chromium yüklü değilse, `playwright install chromium` komutunu
  aracıyı çalıştırmak için kullandığınız `$python` yorumlayıcıyla yeniden çalıştırın.
- 3001 numaralı bağlantı noktası zaten kullanımdaysa, sıradaki sunucuyu başlatmadan önce diğer sunucuyu durdurun
  ya da `PORT` değerini ayarlayıp istemci URL'sini güncelleyin.
- Eğer `server/discover` zaman aşımına uğrarsa Python sürümünü, ortamı ve
  sunucu hatalarını kontrol edin. Keşif tamamlanana kadar çalıştırma başarılı sayılmaz.
- Bir fikstür kullanan test, canlı bir sağlayıcının, GitHub klonlamanın
  veya masaüstü ana makinesinin çalıştığını kanıtlamaz. Her laboratuvarın isteğe bağlı canlı adımlarını ayrıca izleyin.

## Sonraki adımlar

Şununla [1. Laboratuvar](lab1/README.md)başlayın. 4. Laboratuvar'dan sonra şu derse geçin:
[Modül 11: MCP sunucusu uygulamalı laboratuvarları](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->