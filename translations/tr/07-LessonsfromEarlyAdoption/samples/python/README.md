# Örnek senaryoları çalıştırma

Bu yerel uygulama, müşteri desteği başvuru bilgilerinin alınmasını,
sağlık hizmetleri eğitim vakalarının alınmasını ve finansal aritmetiği
resmî MCP Python SDK'sı aracılığıyla sınar. Tüm test verileri uydurmadır. Bir model çağırmaz,
destek talebi göndermez veya elektronik sağlık kaydına erişmez (EHR), finansal
karar vermez ve harici bir hizmet kullanmaz.

Bu dersin hedeflediği sürüm [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu, şu ders için yerel alıştırmadır: [Erken benimseme dersleri](../../README.md).
Python kurulumunu ve bağımlılık indirmelerini hariç tutarak çalıştırıp incelemek için 10–15 dakika ayırın.
indirmelerini.

Önceki ders; stdio, JSON-RPC, şemalar ve diğer MCP terimlerini açıklar.
Python'da bir dekoratör, sunucuya bir işlev kaydeder; Pydantic
modeli ise yapılandırılmış verileri tanımlar ve doğrular.

## Öğrenme hedefleri

- İstemciyi çalıştırın ve üç sentetik aracın sonuçlarını belirleyin.
- Alınan istemin neden tek başına insan incelemesini zorunlu kılmadığını açıklayın.

## Gereksinimler

- Python 3.10 veya üzeri; örnekte temel alınan CPython sürümü `3.13.17`.
- `mcp==2.3.0`, şu dosyada sabitlenmiştir: `requirements.txt`.
- `pytest==9.2.0` testler için şu dosyada sabitlenmiştir: `requirements-test.txt`.

SDK ve protokol sürümleri birbirinden ayrıdır.

## Kurulum ve çalıştırma

Depo kök dizininde bir terminal açın, ardından örnek dizinine geçin:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Windows'ta PowerShell kullanıyorsanız:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOS veya Linux'ta şu dizine geçin: `07-LessonsfromEarlyAdoption/samples/python`,
ortamı oluşturmak için `python3` ortamı oluşturmak için `export PYTHONUNBUFFERED=1`komutunu çalıştırın ve
şunu `.\.venv\Scripts\python.exe` şununla değiştirin: `./.venv/bin/python`.
Kimlik bilgisi gerekmez. İstemci bir stdio alt işlemi başlatıp kapatır;
dinlemeye açık bir ağ hizmeti bırakmaz.

Başarılı bir çalıştırmada istemci, diğer alanların yanı sıra şu değerleri içeren JSON çıktısı verir:
şu değerleri içeren JSON çıktısı verir:

| Alan | Beklenen değer |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Test komutu, sıfırdan büyük sayıda testin geçtiğini ve hiçbir hata olmadığını göstererek tamamlanmalıdır.
İstemci tek çalıştırmada üç aracı çağırır, kaynağı okur ve inceleme istemini alır;
bir modeli çağırmaz.

Çalıştırın `server.py` yalnızca bir stdio MCP istemcisi bağlarken doğrudan. Komut,
stdin üzerinden JSON-RPC bekler; etkileşimli bir terminal uygulaması değildir. Tanılamaları hiçbir zaman stdout'a yazdırmayın,
çünkü bu akış protokol mesajlarını taşır.

## Sorun giderme

- **Python bulunamıyor:** Python'ı kurun ve terminali yeniden açın; kontrol etmek için
  `python --version` (veya `python3 --version` macOS'ta/Linux'ta) kullanın.
- **Bir bağımlılık kurulamıyor:** Ağ erişimini ve paketlerin kullanılabilirliğini kontrol edin,
  ardından örnek dizininde kurulum komutunu yeniden çalıştırın. requirements dosyaları doğrudan bağımlılıkların sürümlerini sabitler, ancak tüm geçişli bağımlılıkları sabitlemez.
  requirements dosyaları doğrudan bağımlılıkların sürümlerini sabitler, ancak tüm geçişli bağımlılıkları sabitlemez.
- **Bir modül bulunamıyor:** Kurulum ve istemci komutlarının ikisini de
  sistem yorumlayıcısıyla değil, sanal ortamın Python yorumlayıcısıyla çalıştırın.
- **Sunucu bekliyor gibi görünüyor:** Doğrudan başlatılmış bir `server.py` işlemini
  Ctrl+C ile durdurun ve bunun yerine `client.py` çalıştırın. Sunucu,
  yazılan komutları değil, stdin üzerinden protokol mesajlarını bekler.
- **`server/discover` zaman aşımına uğruyor:** şunun ayarlandığını doğrulayın: `PYTHONUNBUFFERED=1` terminalde ayarlanmış
  ve istemciyi yeniden deneyin. Bunun işe yarayıp yaramadığı bilinmiyor: SDK bu değişkeni sunucu alt işlemine
  iletmiyor ve değişken ayarlanmış olsa bile zaman aşımları yaşandı. Sorun devam ederse tam hata mesajını, Python sürümünü
  ve yüklü paket sürümlerini kaydedin. Sabitlenmemiş geçişli bağımlılıklar
  kurulumlar arasında farklılık gösterebilir.
  kurulumlar arasında farklılık gösterebilir.
- **Bir test başarısız oluyor veya çıktı farklı:** Python ve yüklü SDK sürümlerini kontrol edin
  ve bildirilen hatayı okuyun.

## Uygulamayı inceleme

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dekoratörlerle araçları, bir kaynağı ve bir istemi kaydeder.
`MCPServer` Pydantic modelleri, yapılandırılmış araç çıktısı şemaları oluşturur.
Python `Literal` türleri, destek ve sağlık hizmetleri girdilerini belirli
değerlerle sınırlar; ondalık dizge şemaları finansal girdilerin sınırlarını belirler. Sunucu, geçersiz girdiler için
açık araç hataları döndürür. Araç açıklamaları davranışı tanımlar,
ancak izin vermez veya izinleri zorunlu kılmaz.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) ortamın kendi `sys.executable` alt işlemi için
sürüm sabitlemeli istemci modu, bu SDK'da sentetik keşif verilerini yalnızca kendisi sağladığından, istemci
açıkça `server/discover`gönderir, döndürülen sürümleri doğrular
ve gerçek sonucu benimser. Önbelleğe alınmış hiçbir keşif verisi kanıt olarak kabul edilmez.

[testler/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) her iki destek konusunu,
sağlık hizmetleri vakasını, reklamı yapılan tüm temel öğeleri, tam kayıp ve yuvarlama sınırlarını,
geçersiz bağımsız değişkenleri, eksik kaynak durumunu `-32602`ve belgelenmiş
istemciyi, ham modern sonuç meta verilerini ve desteklenmeyen sürüm durumunu kapsar. `-32022`.

## Kaynak ve sınırlamalar

Kayıt işlemi, şu adresteki resmî kaynak kodunu izler:
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Araç ve kaynak örneği](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [İstem örneği](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [İstemci uygulaması](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Keşif ve benimseme uygulaması](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Alan verileri ve aritmetik, kopyalanmış müşteri
uygulamaları veya klinik/finansal modeller değil, özgün eğitim örnekleridir. Yalnızca yerel stdio
test edildi. HTTP, kimlik doğrulama, dağıtım, model yönlendirme, uyumluluk, harici
sunucular ve Windows dışı çalıştırma test edilmedi. SDK'nın eski sürümlerle
uyumluluğu devre dışı bırakılmamış ve bu testlerin kapsamına alınmamıştır.

## Özet ve sonraki adımlar

Şuraya dönün: [üç senaryo](../../README.md#three-illustrative-scenarios)
ve açıklamalarını çıktıyla karşılaştırın. Örnek sentetik
verileri ve bir inceleme istemini alır; onay sürecini zorunlu kılmaz veya bir model çağırmaz. Ardından
önceki dersteki bilgi kontrolünü deneyin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->