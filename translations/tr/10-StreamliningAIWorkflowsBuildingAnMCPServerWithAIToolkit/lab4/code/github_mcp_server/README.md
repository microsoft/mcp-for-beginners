# GitHub iş akışı MCP sunucusu

Git klonlama ve düzenleyici başlatma için açık yetkilendirmeyi öğrenin.
Bu ders şu hedefleri kapsar: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython kullanın **3.13.17**, MCP SDK **2.3.0**, isteğe bağlı debugpy **1.8.22**,
ve isteğe bağlı Inspector **2.18.0**. Bu yerel eğitim araçları
kimliği doğrulanmış bir üretim hizmeti değildir.

Bu, şu kaynağa eşlik eden çalıştırılabilir örnektir: [Lab 4](../../README.md). Sunucu şunları sunar:
iki araç, ancak operatör yan etkilerine açıkça izin vermelidir.
İzin listesi, operatörün izin verdiği depo URL'leri kümesidir.

## Yükleme ve çalıştırma

PowerShell'de bu dizinden:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Uç nokta şudur: `http://127.0.0.1:3001/mcp`. stdio istemcileri için aynı
yorumlayıcıyı şu seçenekle kullanın: `src\__init__.py stdio`. Her iki araç da hemen listelenir,
ancak operatör izinleri yapılandırana kadar yan etkilere izin verilmez.
İşiniz bittiğinde HTTP sunucusunu Ctrl+C ile durdurun.

uv için şu değeri ayarlayın: `UV_PROJECT_ENVIRONMENT` örneğin kısa ve bu işe ayrılmış bir yol
`$env:TEMP\mcp10-github-uv`. Sabitlenen geçişli bağımlılık çözümlemesi için şunu çalıştırın:
`uv sync --frozen --extra dev
--python 3.13.17`, ardından `uv run --frozen python src/__init__.py http`.
Kurulum ve platform notları için [modülün notlarına bakın](../../../README.md#install-and-test-the-complete-module).

## Belirli bir iş akışını yetkilendirme

Ortamını değiştirmeden önce dinleyiciyi durdurun. Kendi terminalinizde,
müfredat deposunun dışında bulunan, bu iş için ayrılmış mevcut bir çalışma alanı seçin.
Okuma yetkinizin olduğu bir HTTPS GitHub deposu kullanın:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Önce `C:\mcp-workshop` kendiniz oluşturun; sunucu sizin yerinize bir çalışma alanı seçmez
macOS'ta/Linux'ta kabuk sarmalayıcısı değil, yerel VS Code yürütülebilir dosyasının mutlak yolunu kullanın.
Insiders sürümü şunu kullanır: `MCP_VSCODE_INSIDERS_EXE` ve
`use_insiders: true` araç bağımsız değişkeni.

| Araç | Bağımsız değişkenler | Başarılı yapılandırılmış sonuç |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Klasör ve URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Klasör ve düzenleyici |

Klonlama için izin listesindeki URL'nin aynısını ve yeni bir göreli hedef klasör kullanın.
Düzenleyiciyi başlatmak için mevcut bir göreli klasör ve isteğe bağlı bir `use_insiders`.
Birden fazla onaylı depo URL'si virgülle ayrılarak girilebilir. Joker karakterler,
URL'lerde kimlik bilgileri, yerel Git URL'leri veya rastgele ana bilgisayarlar kabul edilmez.
Alt modüller özyinelemeli olarak klonlanmaz. Klasör bağımsız değişkenleri kesin olarak
çalışma alanının içinde çözümlenmelidir. Güvenilmeyen yerel kullanıcılara bu çalışma alanına yazma erişimi vermeyin:
yol denetimleri, eşzamanlı dosya sistemi değişikliklerine karşı bir koruma alanı değildir.

Önce araçların bulunmasını ve ret davranışını şu yöntemle sınayın:
[paylaşılan Inspector yönergeleri](../../../inspector/README.md). Gerçek bir klonlama
operatör onayı ve ağ erişimi gerektirir. Düzenleyicinin başlatıldığını doğrulayan bir araç sonucu, düzenleyicinin
grafik arayüzünün görüntülendiğini veya projenin güvenilir olduğunu kanıtlamaz.
Uzantıları, görevleri
veya proje betiklerini etkinleştirmeden önce klonlanan kodu inceleyin ve VS Code Çalışma Alanı Güveni'ni kullanın.

## Hata ayıklama ve test

Dinleyiciyi durdurun ve debugpy altında başlatın:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Code'da ortamı seçin ve 5678 numaralı bağlantı noktasına Python Debugger ile bağlanın.
MCP istemcisini ayrı olarak bağlayın; otomatik bir Toolkit başlatma profili yoktur.

Araçları harici GitHub veya masaüstü işlemleri olmadan kullanmayı denemek için
[modül kökündeki doğrulama ortamını kullanın](../../../README.md#install-and-test-the-complete-module).
Modül dizininden:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testlerde geçici bir Git deposu, yakalanan bir düzenleyici işlemi ve gerçek MCP
araç yönlendirmesi kullanılır. Testler GitHub'dan klonlama yapmaz, müfredat deposunu değiştirmez
ve gerçek bir düzenleyici başlatmaz.

## Dağıtım sınırı

HTTP, tam bir Host ile loopback adresine bağlanır/Origin izin listesi. Değiştirmek için `PORT` şunu ayarlayın:
ve tüm istemci URL'lerini güncelleyin. Kimlik doğrulaması olmayan dinleyiciyi yayımlamayın.
Masaüstü uygulamaları için stdio'yu tercih edin. Üretim kullanımı, modül genel bakışında açıklanan
[yetkilendirme ve yalıtım denetimlerini](../../../README.md#connect-and-deploy-safely)
gerektirir.

## Sorun giderme

- Klonlama reddedilirse URL'nin şu listedeki bir kayıtla tamamen eşleştiğini kontrol edin:
  `MCP_ALLOWED_REPOSITORIES`, ayrıca `MCP_WORKSPACE` mevcut olmalıdır. Ortam değişkenlerini değiştirdikten sonra sunucuyu
  yeniden başlatın.
- Hedef zaten varsa başka bir göreli klasör seçin. Bir zaman aşımından sonra
  yeniden denemeden önce kısmi hedefi inceleyin.
- Düzenleyicinin başlatılması reddedilirse onayınızı, `MCP_ALLOW_EDITOR`,
  yerel yürütülebilir dosyanın yolunu ve klasörün mevcut olduğunu doğrulayın. Başlatma girişimi,
  bir düzenleyici penceresinin açıldığını kanıtlamaz.
- 3001 numaralı bağlantı noktası meşgulse diğer dinleyiciyi durdurun veya `PORT` şunu ayarlayın ve
  istemci URL'sini güncelleyin.

Şuraya dön: [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->