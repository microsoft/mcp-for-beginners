# Atölye sunucularını inceleyin

Bu dersin hedefi [MCP 2026-07-28 belirtimidir](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector, bir sunucunun
yeteneklerini listelemek ve çağırmak için kullanılan isteğe bağlı bir istemcidir. Şunlarla kullanın [Laboratuvar 2–4'ü](../README.md#learning-path) ...den sonra
modülün Python ortamını kurduktan sonra. Inspector için **2.18.0**,
Node.js **26.14.0 LTS**, Git ve kaynak deposuna ve npm'e erişim gerekir.
Inspector'ı Python sunucularının çalışma zamanı bağımlılıklarından ayrı tutun.
Bu prosedürde, değişmez bir revizyondaki resmi kaynak kullanılır
`20660ba5501e9a2637f46301782fdb4c595cad7e`, şu etiketle `2.18.0`.

Bu kaynak derlemesi, eşleşen Inspector paketinin kayıt defterinde bulunmasına bağlı kalmayı önler. Bir bağımlılık incelemesi veya yükleme başarısız olursa, daha eski bir Inspector kullanmak yerine devam etmeden önce sorunu çözün.
sorunu çözün; bunun yerine daha eski bir Inspector kullanmayın.
Bir bağımlılık incelemesi veya yüklemesi başarısız olursa, devam etmeden önce sorunu çözün; daha eski bir Inspector kullanmayın.

## Resmi CLI'yi derleyin

PowerShell'de Module 10 dizininden çalıştırın. Windows çalışma kopyanız
maksimum yol uzunluğu sınırına yaklaşıyorsa, bunun yerine kısa bir çalışma kopyası yolu kullanın:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Şunu bekleyin `2.18.0`. Kaynak revizyonu sabit kalır. Açık yerel bağımlılık
geçersiz kılmaları, atölyenin değişmez resmi cross-spawn
7.1.1 kaynak sabitlemesini ve shell-quote sabitlemesini korur, ayrıca minimatch'i günceller. Dar kapsamlı
kilit güncellemesi, bunların yapıt bütünlüğünü şu işlemden önce kaydeder: `npm ci`; ortaya çıkan
yerel kilit dosyasını koruyun. Yüklemeler, yaşam döngüsü betikleri devre dışı bırakılarak yapılır; derleme
açıkça incelenmiş bir adımdır. Şunu çalıştırmayın: `npm audit fix` veya kurulumun tamamlanması için bütünlük denetimlerini gevşetmeyin
Kurulumun geçmesi için. Başarısız veya kullanılamayan bir denetim, başarılı olduğunu iddia etmek yerine inceleme gerektirir.
Resmi kayıt defterine erişilemiyorsa onaylı bir npm kayıt defteri kullanın
.

## Üç laboratuvarın tümünü stdio üzerinden çalıştırın

Şunu ayarlayın: `$python` değerini [modül doğrulama ortamına](../README.md#install-and-test-the-complete-module).
Bu belge dizininden değil, Module 10 dizininden çalıştırın: `inspector` komutunu:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Modern sürümde `server/discover`kullanılır; `initialize`kullanılmaz. Tarayıcı
sonucunun şunları içermesini bekleyin: `MCP browser lesson`; hava durumu sonucu ise şunu belirtmelidir:
Seattle için sentetik hava durumu. Inspector, CLI sonuçlarını normalleştirir ve tel zarfındaki
`resultType: "complete"`alanı atlayabilir; gerçek SDK testleri bu ham alanı doğrular. Örnek
Git/düzenleyicisi
yan etkileri etkinleştirmeden araçları bilerek listeler. Bu aracın
[yalıtılmış testleri](../lab4/code/github_mcp_server/README.md#debug-and-test)
geçici bir fikstürü gerçekten klonlamayı ve düzenleyicinin başlatılmasını kaydetmeyi doğrular.

## Streamable HTTP'yi deneyin

Belgelenen komutunu kullanarak aynı anda tek bir sunucu başlatın: `http` komutunu. Başka bir
terminalde Module 10 dizinine dönün ve şunları ayarlayın: `$inspector` ve `$modern` yeniden, ardından
çalıştırın:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Tarayıcı, hava durumu ve Git/düzenleyici sunucuları için tekrarlayın. Her dinleyiciyi,
bağlantı noktasını yeniden kullanmadan önce durdurun. Yönlendirme başlıklarını ve meta verileri şu yerde inceleyin:
[gerçek SDK HTTP testleri](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); tek başına bir HTTP 200 yanıtı
protokole uygunluğu kanıtlamaz.

## İsteğe bağlı web arayüzü ve görsel hata ayıklama

Yukarıdaki yalnızca CLI derlemesine web arayüzü veya başlatıcı dahil değildir. Bunları
aynı doğrulanmış kaynaktan derlemek için alt projelerini yükleyin ve yukarı akıştaki
derleme betiklerini çalıştırın:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Inspector'ın yazdırdığı, varsa belirteci de içeren tam yerel URL'yi açın. Belirteci
ve proxy'yi gizli tutun, loopback uç noktasına bağlanın, yetenekleri listeleyin ve fikstür aracını çağırın. Inspector kimlik doğrulamasını devre dışı bırakmayın
veya proxy'yi herkese açık hâle getirmeyin.
Yetkilendirmeyi kapatmayın veya proxy'yi herkese açık hâle getirmeyin.

Web geçersiz kılmaları, npm bu dizini ayrı bir proje olarak değerlendirdiği için
kök dizindeki geçersiz kılmalardan bağımsızdır. İsteğe bağlı arayüz kullanılamıyorsa,
yukarıdaki CLI komutlarını kullanın. İşiniz bittiğinde başlatıcıyı ve sunucuyu durdurun.

## Sorun giderme

- Kaynak revizyonu farklıysa durun ve etiketi ve ağ kaynağını kontrol edin.
- Bir yükleme veya denetim başarısız olursa, bildirilen bağımlılık ya da kayıt defteri
  hatasını inceleyin; denetimleri atlatmayın.
- İstemci HTTP üzerinden bağlanamıyorsa sunucunun belirtilen
  URL'de çalıştığını ve bağlantı noktasını başka bir işlemin kullanmadığını doğrulayın.

Şuraya dönün: [Laboratuvar 2](../lab2/README.md), [Laboratuvar 3](../lab3/README.md)veya
[Laboratuvar 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->