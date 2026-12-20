# Modül 07 doğrulama kanıtları

**Kontrol tarihi:** 2026-12-03. **Kapsam:** İngilizce kaynak ve yalnızca yeni yerel Python
örneği `07-LessonsfromEarlyAdoption` ile. Bu kayıt
diğer modülleri, çevrilmiş kopyaları, harici sunucuları veya üretim dağıtımlarını belgelendirmez.

## Sonuç

Değiştirilen Python sunucusu ve istemcisi, resmî
`mcp==2.3.0` paketine karşı çalışır. **Dokuz entegrasyon testi geçti** aşağıdakiler
sabitlenmiş doğrudan bağımlılıklar yeni bir ortama geri yüklendikten sonra. Testler taklit edilmiş bir SDK'yı değil, gerçek
stdio alt süreçlerini ve ham modern istekleri kullanır.

Üç iş senaryosu örnek niteliğindedir. Daha önce öne sürülen müşteri
sonuçları ve uyumluluk güvenceleri,
makalelerde kanıtlarla desteklenmiyordu ve kaldırıldı. Gerçek müşteri sonuçları **DOĞRULANMAMIŞTIR**.

## Bulgu ve değişikliklere ilişkin kanıtlar

Aşağıdaki özgün kaynak bağlantıları, incelenen temel sürüme
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`değil, sabitlenmiştir.

| Bulgu | Özgün kanıt | Çözüm ve kanıt |
| --- | --- | --- |
| 07-01: Kaynağı gösterilmemiş kullanıcılar ve sayısal sonuçlar | [Destek sonucu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) %30 maliyet azalması ve %45 tutarlılık artışı olduğunu öne sürüyor; [finans sonucu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) dağıtımların %40 daha hızlı olduğunu öne sürüyor. Bu rakamlara herhangi bir çalışma, müşteri atfı, veri kümesi veya ölçüm yöntemi eşlik etmiyor. | **DOĞRULANMAMIŞTIR**, ölçülmüş sonuçlar değildir. [README.md](README.md) artık uydurma senaryoları açıkça belirtiyor, bunların alana ilişkin derslerini koruyor ve sonuçların nasıl ölçülebileceğini açıklıyor. Yerine başka performans rakamları ileri sürülmüyor. |
| 07-02: Python parçacığı, resmî SDK ile çalıştırılabilir bir örnek değil | [Özgün içe aktarmalar ve işleyiciler](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) kullanıyor `modelcontextprotocol.create_server`, `ServerConfig`, ayrıca tanımsız uygulama işleyicileri içeriyor. Temiz resmî SDK ortamında, `find_spec("modelcontextprotocol")` başarıyla içe aktarıldı. `None`; `mcp.server.mcpserver.MCPServer` Başarıyla içe aktarıldı. | Yerine şunlar kondu: [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ve [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), şu kaynak temel alınarak [resmî kayıt örneği](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), ayrıca gerçek stdio testleri. |
| 07-03: Sağlık hizmetleri parçacığı ve uyumluluk güvencesinin çalıştırılabilir bir temeli yok | [Özgün C# parçacığı](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) kullanıyor `MCPHostClient`, `EncryptionLevel.Medical`, ve `HIPAACompliantAuthProvider` paket/proje uygulaması olmadan, ardından da HIPAA ile tam uyumluluk iddiasında bulunuyor. | Yerine, çalıştırılmış sentetik bir sağlık hizmetleri referans aracı kondu. Klinik yararlılık ve uyumluluk **DOĞRULANMAMIŞTIR**; herhangi bir klinik veya hukuki değerlendirme yapılmadı. Kaldırılan parçacığın derlendiği iddia edilmiyor. |
| 07-04: Finans parçacığının çalıştırılabilir bir uygulaması yok | [Özgün Java parçacığı](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) başvuruyor `org.mcp`, `SOCCompliantAccessControl`kaynak kodu veya derleme bildirimi bulunmayan uygulamaya özgü sağlayıcılara. | Yerine MCP üzerinden sınırlandırılmış ondalık aritmetik kondu. Testler bilinen bir sonucu, sıfır/tam olasılıkları ve geri kazanımı, azami riski, yarım sent yuvarlamasını ve geçersiz girdiyi kapsıyor. Eski parçacığın Java derlemesi **DOĞRULANMAMIŞTIR**; bu modülde eksiksiz bir Java projesi yoktu. |
| 07-05: Yeniden oluşturulmuş Playwright ve Azure örnekleri, yayıncıların çalıştırılabilir uygulamaları değil | [Özgün tarayıcı kodu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) kullanıyor `createServer` şuradan `modelcontextprotocol`; [Azure bölümü](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) yönetilen barındırmayı ve bir `mcp.microsoft.com/v1` özel kaynağı, uygulaması olmadan sunuyor. | Yerine yayıncı kaynaklarına bağlantılar ve somut deney sınırları kondu. [Playwright kaynağı](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) kendi gerçek paketini belirtiyor. Kaynak [Azure kaynağı](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) hizmet araçlarıyla uzak barındırma arasındaki farkı açıklıyor. Harici uygulamaların hiçbiri çalıştırılmadı. |
| 07-06: Kurulum talimatlarında uyuşmayan paketler ve güncelliğini yitirmiş ana makine yönergeleri var | [Özgün satıcı kılavuzu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code yapılandırmasını şuraya yönlendiriyor `settings.json`; 278, 319 ve 338. satırlarda eski MarkItDown, Playwright ve Dev Box paket adları yer alıyor. | [Gözden geçirilmiş kılavuz](microsoft-mcp-servers.md) güncel ana makine yönergelerine ve sabitlenmiş yayıncı kanıtlarına bağlantı veriyor. Belgelenen doğru adlar Python `markitdown-mcp`, npm `@playwright/mcp`ve dizinde listelenen `@microsoft/devbox-mcp`şeklindedir. Kurulum **DOĞRULANMAMIŞTIR**; sabitlenmemiş tek tıklamalı komutlar, sessizce başka komutlarla değiştirilmek yerine kaldırıldı. |
| 07-07: Eski Foundry komutu, mevcut hizmet yönergelerini yansıtmıyor | [Özgün Foundry kurulumu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) deneysel Git tabanlı uygulamayı kuruyor. | Yayıncının [duyurusu](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) bu bilgilerin güncelliğini yitirdiğini açıkça belirtiyor ve okuyucuları uzak önizlemeye yönlendiriyor. Kılavuz artık bu ayrımı koruyor. Önizlemenin kullanılabilirliği ve protokol desteği **DOĞRULANMAMIŞTIR**. |
| 07-08: Harici sunucu açıklamaları uyumluluk ve sonuçları abartıyor | [Özgün genel bakış](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) ölçümler olmadan gerçek dünyada etki iddiasında bulunuyor; [tarayıcı anekdotu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) çalıştırılabilir bir yapıt olmadan, oluşturulan bir testin ilk çalıştırmada geçtiğini öne sürüyor. | Her harici entegrasyon için artık açıkça belirtilen bir **DOĞRULANMAMIŞTIR** protokol/çalıştırma sınırı var. Kaynak açıklamaları; keşif sonuçları, güvenlik sertifikaları veya ölçülmüş üretkenlik kanıtları değildir. Erişilemeyen SQL blogu atfı ve desteklenmeyen anekdotlar kaldırıldı. |

Bunlar belgelere ve örneklerin yeniden üretilebilirliğine ilişkin bulgulardır. Bu kayıt
özel güvenlik açığı bilgilerini yayımlamaz ve kapsamlı bir
güvenlik değerlendirmesi yaptığını iddia etmez.

## Kaynaklar ve sürüm kontrolleri

En son [özellik belirtimi URL'si](https://modelcontextprotocol.io/specification/latest)
bu inceleme sırasında şu adrese yönlendirildi: `2026-07-28.md` sürüm kontrollü
[değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
testlerde kullanılan durum bilgisi tutmayan istekleri, keşfi, sonuç meta verilerini, önbellek alanlarını ve
hata kodu değişikliklerini tanımlar.

Resmî Python SDK etiketi `v2.3.0` GitHub'ın Git referans API'si üzerinden
şu işleme çözümlendi: `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Yüklü paket şu sürümü bildirdi: `2.3.0`. Kayıt, istem
keşif ve benimseme kaynak bağlantıları [örnek README dosyasında yer alıyor](samples/python/README.md).
Alan fikstürleri ve formül, özgün öğretim kodudur.

Harici yetenek açıklamaları şu yayıncı kaynaklarıyla karşılaştırıldı:

| Yayıncı deposu | İncelenen revizyon | Kaynak |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Dizin](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ve [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Kullanımdan kaldırma bildirimi](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL ve Microsoft 365 Agents Toolkit açıklamaları
uygulamalarının incelenmesine değil, Microsoft dizinine atfedilmiştir.
On harici entegrasyondan herhangi birinin çalıştırıldığı iddia edilmemektedir.

## Yerel kontrolleri yeniden üretme

PowerShell'de depo kök dizininden:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Kaydedilen çalıştırmada sanal ortam, depoya eklenmek yerine
oturumun yapıt depolama alanına yerleştirildi. Komutlarda bu ortamın
mutlak Python yürütülebilir dosyası kullanıldı; yukarıdaki göreli yol sürümü,
katkıda bulunanlar için eşdeğer iş akışıdır.

| Kontrol | Gözlemlenen sonuç |
| --- | --- |
| Çalışma zamanı | Windows x64, CPython `3.13.17` |
| Bağımlılıkların temiz kurulumu | Çıkış 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Çıkış 0; `No broken requirements found.` |
| Python derlemesi | Çıkış 0 |
| Pytest | Çıkış 0; `9 passed` |
| Belgelenen istemci | Çıkış 0; aşağıdaki alanlar gözlemlendi |
| Markdown lint | Çıkış 0; CLI `0.24.2`, altyapı `0.42.2` |

Gözlemlenen istemci alanları (tam çıktı değil, alıntı):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Şu [entegrasyon testleri](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) şunları doğrular:

- Önbellekleme devre dışıyken sunucudan gerçek keşif; ardından türü
  belirtilmiş yetenek kontrolleri, araçlar, kaynaklar ve istemler.
- Her iki destek konusu ve insan incelemesi işaretleri, sabit sağlık hizmetleri fikstürü
  ve `"12.00"` beklenen kayıp sonucu.
- Sıfır/tam kayıp sınırları, azami risk
  ve yarım sentte en yakına yuvarlama davranışı dahil beş finansal sınır durumu.
- Bilinmeyen öğeler için açık hatalar/eksik fikstür bağımsız değişkenleri ve geçersiz on dört
  sonlu olmayan, negatif, aralık dışı,
  aşırı duyarlıklı, yanlış türde, bilimsel gösterimli ve sondaki yeni satır dahil finansal değer.
- Eksik kaynak JSON-RPC `-32602`.
- Ayrı bir süreç olarak eksiksiz belgelenmiş istemci.
- Başlatma gerektirmeyen ham stdio keşfi ve listelemeleri **başlatma**, gereken sonuç
  ve önbellek alanları, sunucu kimlik meta verileri ve desteklenmeyen sürüm `-32022`.

Ham istekler, üst düzey istemcinin serileştirmesinden bağımsızdır.
Bu, kapsamlı bir protokol uyumluluk testi değildir.

## Bağımsız Inspector CLI kontrolü

2026-12-03 tarihinde resmî Inspector CLI şu sürümü bildirdi: `2.17.0` ve
yeni sunucunun araçlarını başarıyla listeleyip çağırdı; **modern** modda.
Salt okunur kaynak ödeme alınmış şu işlemde doğrulandı:
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js şu sürümü bildirdi: `v26.14.0`. Bu, **kaynak koddan derlenmiş CLI**,
için kanıttır; yayımlanmış npm paketi, tarayıcı arayüzü veya Inspector ağacının denetimi için değil.

Her iki çağrı da sıfır çıkış koduyla tamamlandı. `tools/list` üç araç döndürdü:
`lookup_support_article`, `get_training_case`, ve `estimate_demo_expected_loss`.
Çağırma işlemi `estimate_demo_expected_loss` şunu döndürdü: `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ve `formula_version="demo-el-v1"`.

Aşağıdaki komutlar yukarıdaki Python ortamını kullanır. Şunu ayarlayın: `$node` şuna
Node yürütülebilir dosyası, `$inspector` kaynak derlemesinin
`clients\cli\build\index.js`öğesine ve `$artifacts` mevcut bir özel geçici
dizine; bu dizin `inspector-client.json` içermelidir: `{}`. Yapılandırma ve durum
başka bir kullanıcının Inspector yapılandırmasında değil, bu geçici dizinde tutulur.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` ondalık girdileri,
anahtar/değer dönüşümüne güvenmek yerine dizeler olarak korur. Her komut kendi stdio sunucu sürecini başlatır.
Kaydedilen çalıştırmada eksiksiz sonuç JSON dosyaları ve bunlara karşılık gelen
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ve
`module07-inspector-loss.stderr.log` oturum yapıt depolama alanında saklandı. Ayrıştırılan
sonuçlar, tam olarak üç araç bulunduğu ve sentetik
beklenen kayıp sonucunun başarılı olduğu doğrulanacak şekilde kontrol edildi: `"12.00"`.

Bu, yalnızca yerel sunucu için istemciler arası kanıt sağlar. Harici
entegrasyonları, HTTP'yi, arayüz iş akışlarını veya tam protokol uyumluluğunu doğrulamaz.

## Sınırlamalar ve devam eden doğrulama

**DOĞRULANMAMIŞTIR:** HTTP aktarımı ve üstbilgiler, uzak OAuth/yetkilendirmesi, bulut
dağıtımı, tarayıcı iş akışları, EHR/veritabanı entegrasyonları, sağlayıcı çağrıları,
klinik etkililik, risk modeli geçerliliği, uyumluluk, harici sunucu
revizyonları, Windows dışındaki çalıştırmalar ve CPython dışındaki
`3.13.17`çalışma zamanı sürümleri. Yerel fikstür testleri bunların hiçbirini gerektirmedi veya sınamadı.

Bağımlılıklar, tam bir geçişli kilit dosyası değil, doğrudan sürüm sabitlemeleridir.
Paketlerin gelecekte kullanılabilirliği ve gelecekteki temiz kurulumlar için yeni kanıt gerekir.
Bu kontrollerden geçmek, gelecekte güncellik veya güvenliği kanıtlamaz.

Doğrulama sözleşmesi şunlardan oluşur: `requirements-test.txt`, yukarıdaki pytest
komutu ve belgelenen istemci komutu. Bu sözleşme,
eşgüdümü sağlayan kök CI sorumlusuna iletildi; yalnızca bu modülü değiştiren değişiklik, kök iş akışlarını düzenlemez
ve bu iş akışlarının çalıştırıldığını iddia etmez.

Normal otomatik yeniden çeviri gerektiren İngilizce değişiklikler:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ve
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
altındaki hiçbir dosya `translations/` ya da `translated_images/` değiştirilmedi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->