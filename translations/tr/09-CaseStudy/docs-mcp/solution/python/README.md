# MCP ile dokümantasyon arama ve çalışma planları

Dokümantasyonda arama yapmak ve
haftalık bir çalışma planı oluşturmak için resmi MCP Python SDK'sını kullanın. Her iki komut satırı senaryosu da varsayılan olarak gerçek bir yerel
MCP sunucusunda çalışır ve kurulumdan sonra kimlik bilgisi veya ağ erişimi gerektirmez.
Aynı istemciler uzak Streamable HTTP uç noktalarını da destekler.

Bu dersin hedeflediği sürüm [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu çözüm, [dokümantasyon senaryosunu](../../README.md)destekler; bu,
kurulum hariç 45–90 dakika sürmesi beklenen orta düzey bir alıştırmadır. Önce
şu bölümü tamamlayın: [istemciye giriş](../../../../03-GettingStarted/02-client/README.md)
İstemci bir arama ister; yerel sunucu ise özenle seçilmiş küçük bir
kaynak kümesi sunar. Aşağıdaki adımlar yerel sunucuya
Streamable HTTP üzerinden şu seçenekle bağlanır: `--server`. Bu seçenek kullanılmazsa `--server` (veya şu seçenek kullanılırsa:
`--server demo`), istemci yerel sunucuyu başlatır ve bunun yerine
standart giriş ve çıkış (stdio) üzerinden iletişim kurar.

## Ön koşullar ve kurulum

Python 3.10 veya sonraki bir sürümünü kullanın. Bu örnek Python 3.13.17 ve
`mcp==2.3.0`ile denenmiştir. Bu dizinden:

```shell
python -m venv .venv
```

Ortamı etkinleştirin:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Azure OpenAI modeli, Azure kimlik bilgileri veya ücretli bir dağıtım gerekmez.

## Çevrimdışı sunucuyu başlatın

Bu dizinden, etkinleştirilmiş bir terminalde demoyu geri döngü arayüzünde başlatın:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Alıştırmalar boyunca sunucuyu çalışır durumda bırakın ve aşağıdaki istemci komutlarını
aynı dizindeki ikinci bir etkinleştirilmiş terminalde çalıştırın. İşiniz bitince sunucuyu Ctrl+C
ile durdurun. Geri döngü arayüzü yalnızca kendi makinenizden gelen bağlantıları kabul eder; bu demo
kimlik doğrulama içermez ve üretim dağıtımı değildir.

## Senaryo 1: Dokümantasyonda arama

Etkileşimli bir arama çalıştırın:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Şunlardan birini girin: `Azure Functions`, `Key Vault`veya `MCP`; durdurmak için `exit` ya da `quit` girin.
Yeniden üretilebilir tek bir sorgu için:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Şu sunucu: `demo_server.py` , şu aracı `microsoft_docs_search` şunu kullanarak sunar:
`MCPServer`. Özenle seçilmiş küçük bir kaynak kümesinde arama yapar ve
her yanıtı şu şekilde etiketler: `OFFLINE DEMO`; canlı Learn içeriği getiriyormuş gibi davranmaz.
Eşleşmeyen bir konu, açık bir "No local references match" mesajı üretir.
Tek sorgulu komut için şu ifadeyi `MCP 2026-07-28: server discovery verified.`
ve Azure Functions'a genel bakış URL'sini içeren bir `OFFLINE DEMO` sonucu bekleyin.

## Senaryo 2: Çalışma planı oluşturma

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Konuyu ve süreyi etkileşimli olarak girmek için argümanları kullanmayın. Uzak isteklere sınır koymak için süre
1–12 hafta ile sınırlıdır. İstemci 1. haftada
temel bilgileri, ara haftalarda öğreticileri ve son haftada proje/gözden geçirmesini
arar. Bir haftalık plan temel bilgilerle başlar.

Çıktı, her hafta için bir bölüm ve aracın dokümantasyon içeriğini,
varsa kaynak URL'leriyle birlikte içerir. Bu, aramaya dayalı deterministik bir plandır; **değildir**
bir LLM tarafından üretilmiş yanıt veya doğrulanmış bir sertifika müfredatı. Sonuçlar
haftalar arasında örtüşebilir; çevrimdışı demoda bilerek yalnızca birkaç kaynak bulunur.
Kaynakları inceleyin ve alıştırmaları öğrenme hedeflerinize uyarlayın.
Yukarıdaki komut için şunu `# Study plan: Azure Functions` ve şu bölümden
`## Week 1` şu bölüme kadar olan bölümleri kontrol edin: `## Week 4`. Sıfır haftalık değer, bağlantı kurulmadan önce reddedilir.

## Sorun giderme

- **`No module named mcp`:** Sanal ortamı etkinleştirin ve yukarıdaki
  kurulum komutlarını aynı `python` çalıştırılabilir dosyasını kullanarak yeniden çalıştırın.
- **PowerShell'de etkinleştirme engelleniyor:** Sanal ortamın
  yorumlayıcısını, kurulum ve yukarıdaki sunucu `-m pip` ve istemci komutları için doğrudan şu şekilde çalıştırın:
  Bu komutlarda şunu: `python` şununla değiştirin: `.\.venv\Scripts\python.exe`.
- **No local references match:** Şunları deneyin: `Azure Functions`, `Key Vault`veya `MCP`.
  Çevrimdışı demo rastgele konularda arama yapmaz.
- **Uzak keşif başarısız oluyor:** URL'yi ve sağlayıcının desteklediği revizyonu kontrol edin.
  Şunu yalnızca `--legacy-server` eski bir uç nokta için bilinçli olarak kullanın; bu,
  güncel protokolün desteklendiğini kanıtlamaz.
- **Arama aracı eksik:** Seçilen sunucunun şu aracı sunduğunu doğrulayın:
  `microsoft_docs_search`; her MCP sunucusu bu aracı sağlamaz.
- **Yerel stdio keşfi zaman aşımına uğruyor:** Windows'ta Python 3.13.14 ve
  `mcp==2.3.0`ile varsayılan demo, bir `server/discover` ortamda şu işlem sırasında
  zaman aşımına uğradı: PowerShell'de şu ayarın yapılması: `$env:PYTHONUNBUFFERED = "1"` , o ortamda
  bazı stdio çağrılarının başarılı olmasını sağladı ancak tüm
  zaman aşımlarını ortadan kaldırmadı. Bir çağrı hâlâ başarısız oluyorsa bunun yerine [geri döngü HTTP sunucusunu](#start-the-offline-server) kullanın.
  Sonuçlar diğer yapılandırmalarda farklılık gösterebilir.

## Modern uzak sunucular

Kendi modern uç noktanızı şu seçenekle belirleyin: `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Yukarıdaki [çevrimdışı sunucu](#start-the-offline-server) bir örnektir. Kimlik doğrulaması olmadığından
yalnızca geri döngü arayüzüne bağlı tutun.

İstemci açıkça **MCP 2026-07-28** kullanır. Şunu iletir: `server/discover`,
sunucunun şu yanıtını doğrular: `supportedVersions`, bu sonucu benimser, araçları listeler ve
ardından şunu çağırır: `microsoft_docs_search`. SDK'nın tarih modu tek başına keşfi
yerel olarak başlatabilir; bu nedenle açıkça belirtilen şu değer `send_discover` bir sunucuyu kontrol ederken önemlidir.
Modern bir `initialize` el sıkışması yoktur. SDK, istek başına meta verileri
ve araç çağrıları için `Mcp-Method` ve `Mcp-Name` dahil HTTP yönlendirme üst bilgilerini sağlar.

Reddedilen bir keşif, işlemin sıfır olmayan bir kodla sonlanmasına yol açar. İstemci
hiçbir zaman otomatik olarak eski sürüme geçmez. Metin içeriğinin JSON olduğu varsayılmaz; yalnızca yapılandırılmış
sonuçlar serileştirilir ve araç hataları, boş sonuçlar ve desteklenmeyen metin dışı
içerikler başarılı bir çalışma planına dönüştürülmek yerine açıkça başarısız olur.

## Microsoft Learn: Açık eski sürüm birlikte çalışabilirliği

Şu tarihte: **3 Aralık 2026**, şu adrese yapılan gerçek bir SDK isteği:
`https://learn.microsoft.com/api/mcp` şu sonucu döndürdü:
`Method 'server/discover' is not available.` Canlı arama ve iki haftalık plan
yalnızca açık eski sürüm birlikte çalışabilirliği ile başarılı oldu ve şu sürüm üzerinde anlaşıldı: **2025-06-18**.
Bu, harici hizmetin MCP 2026-07-28'i desteklediğine dair kanıt değildir.

Şu belge: [5 Aralık ağ trafiği gözlemleri](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
modern keşif hatasını ve ayrı bir eski sürüm el sıkışması/katalog
listesini korur. Herhangi bir araç çağırmadan yine 2025-06-18 sürümünü gözlemlediler. Tarihli bu
kayıtlar, 3 Aralık gözleminin yerini almak yerine onu tamamlar.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Bunlar salt okunur ağ çağrılarıdır. `--legacy-server` Gerçekte üzerinde anlaşılan
revizyonu stderr'e yazdırır ve açıkça seçilmiş bir uç nokta gerektirir. Bunu modern desteği doğrulamak için değil,
yalnızca eski bir harici sunucuyu denemek istediğinizde kullanın.
Sağlayıcı yükseltme yaptığında bayrağı kaldırın ve katı keşif kontrolünü yeniden çalıştırın.
Bu Learn sorguları için API anahtarı veya Azure hesabı gerekmez.

## Yeniden üretilebilir çevrimdışı doğrulama

Bu örneğin gereksinimlerini yükledikten sonra depo kökünden:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testler gerçek `MCPServer` örneklerini başlatır, yüklü olan `Client`bileşenini kullanır ve
yalnızca dokümantasyon sağlayıcısı çıktısını enjekte eder. HTTP testleri, geri döngü üzerinden gerçekten
gönderilen istekleri inceler: keşif, araç listeleme/çağırma, sürüm meta verileri,
`Mcp-Method`, `Mcp-Name`ve başlatma el sıkışmasının ya da oturum
üst bilgisinin bulunmaması. Ayrıca CLI alt süreçlerini, varsayılan stdio kullanımını, haftalık
içeriği, girdi sınırlarını ve hata yayılımını da sınarlar. Bulut hizmetlerine bağlanmazlar.

Çevrimdışı testler, VS Code'un, kimlik doğrulamalı sağlayıcıların veya
üçüncü taraf bulut dağıtımlarının hedef revizyonu desteklediğini kanıtlamaz.

## Senaryo 3: Editör içi dokümantasyon

Yerel Copilot kurulumu için şu örneğe bakın: `mcpServers` ilgili rehberdeki
[editör içi uygulama rehberi](../scenario3/README.md). Beraberindeki
[yapılandırma dosyası](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) editör tarafından yönetilen şu biçimi kullanır: `servers`
Bu yalnızca mevcut Local harness uyumluluğu içindir; yerel bir çalışma alanı kök
dosyası olarak kullanmayın: `.mcp.json`. VS Code kendi protokol uyumluluğunu yönetir; dolayısıyla
yapılandırma tek başına hedef revizyonun desteklendiğini doğrulamaz.

## Kaynaklar

- [v2.3.0 sürümündeki resmi Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [İstemci uygulaması](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Oturum keşfi uygulaması](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 sürümlendirmesi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP sunucusu](https://github.com/MicrosoftDocs/mcp)

## Sonraki adımlar

Yerel ve uzak aramaları karşılaştırmak için [vaka çalışmasına](../../README.md#check-your-understanding) dönün
veya isteğe bağlı şu bölümü deneyin: [VS Code dalı](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->