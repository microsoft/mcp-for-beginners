# Laboratuvar 3: Bir hava durumu sunucusu oluşturun ve hatalarını ayıklayın

MCP SDK ile türlendirilmiş bir hava durumu aracı, kaynağı ve istemi yayımlayın **2.3.0**,
ardından stdio ve Streamable HTTP üzerinden davranışlarını inceleyin.
Bu ders şu sürümü temel alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Düzey:** Orta düzey. **Süre:** 45–90 dakika; kurulum, indirmeler
ve bulut sağlama süresi hariç.

## Öğrenme hedefleri

- Girdi kısıtlamalarını ve yapılandırılmış araç çıktılarını tanımlamak.
- Araç yürütme hataları ile JSON-RPC protokol hatalarını ayırt etmek.
- Bir aracın yanında kaynak ve istem sunmak.
- Eski el sıkışma olmadan güncel protokol kullanan bir sunucuda hata ayıklamak.
- Oluşturulmuş Toolkit dosyalarının bulunduğunu varsaymadan uyumlu bir masaüstü ana makinesine bağlanmak.

## Önkoşullar

Tamamlayın [Laboratuvar 2](../lab2/README.md). CPython kullanın; **3.13.17**, isteğe bağlı
debugpy'yi **1.8.22**, ve isteğe bağlı Inspector'ı **2.18.0** Node.js ile **26.14.0 LTS**.
Tüm yükleme ve/çalıştırma komutları şu dosyada bulunur: [hava durumu örneğinin README dosyası](code/weather_mcp/README.md).

## Sunucuyu inceleyin

Bir MCP **aracı** bir işlemi yürütür; bir **kaynak** bir URI ile tanımlanan verileri sağlar;
bir **istem** yeniden kullanılabilir bir ileti şablonudur. Şema,
istemcinin bir aracı çağırmadan önce inceleyebileceği alanları ve kısıtlamaları tanımlar.

Açın [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` SDK 2.x'teki üst düzey sunucu sınıfıdır; 1.x sürümündeki
`FastMCP` adı. `get_weather` işlevi, sınırlandırılmış ve boş olmayan bir
konum kabul eder ve bir Pydantic `Weather` modeli döndürür. SDK hem girdi
hem de çıktı şemalarını oluşturur ve `structuredContent`.

Araç, rastgele bir hava durumu tahmini yerine belirlenimci eğitim verileri döndürür.
Bu `source` alanı, sonucun canlı hava durumu verisi olmadığını belirtir. Boş veya yalnızca boşluklardan oluşan
konumlar hata oluşturur; hata, başarılı bir dize olarak döndürülmez.

Bu `weather://guide` kaynak bu sınırlamayı açıklar. İstem, modelden bunu belirtmesini ister. Üç yetenek türünün tümünü Inspector ile listeleyip çağırın; istem şablonunu bir aracı otomatik çalıştırma talimatıyla karıştırmayın. `weather_report`
—
—
—

## Çalıştırın ve bağlanın

Şu yönergeleri izleyin: [örnek kurulum](code/weather_mcp/README.md#install-and-run).
Giriş noktası şunları destekler: `stdio`, `http`, ayrıca `streamable-http` takma adı.
HTTP şu adreste dinler: `http://127.0.0.1:3001/mcp`, açık Host/ve Origin denetimleriyle,
JSON yanıtları ve durumsuz istekler sunar.

Güncel protokol kullanan bir Toolkit Agent Builder'da bu uç noktayı özel bir
Streamable HTTP MCP sunucusu olarak ekleyin ve kullanılabilir bir model dağıtımı seçin. Şunu sorun:
`What does the Seattle weather fixture say, and is it a live forecast?`
Yanıtın sentetik veriler kullandığını açıkladığını doğrulayın.

Onaylanmış bir dağıtımınız yoksa Agent Builder'ı atlayıp
Inspector'ı veya aşağıdaki otomatik testleri kullanın. Örnek,
otomatik bir Agent Builder başlatma profili sağlamaz.

## Hata ayıklayın ve doğrulayın

Şu yönergeleri kullanın: [Inspector kaynak kurulumu ve CLI komutları](../inspector/README.md).
Sunucuyu keşfedin, araçları listeleyin/kaynakları/istemleri listeleyin ve çağırın `get_weather`, okuyun
`weather://guide`ve alın `weather_report` konum bağımsız değişkeniyle.
Yapılandırılmış araç içeriğini ve kullanılabilir önbellek ipuçlarını inceleyin. Inspector'ın
CLI'si, kablo düzeyindeki ileti zarfını atlayabilir: `resultType: "complete"`.
Seattle için şu değerleri bekleyin: `temperature_c` 21, `condition` `Sunny`, ayrıca `source`
sonucu bir eğitim verisi olarak tanımlayan bir bilgi. Aynı değerler hiçbir şehir için
tahmin değildir.

Örnek [hata ayıklama yönergeleri](code/weather_mcp/README.md#debug-and-test)
debugpy'yi yalnızca loopback arabiriminde başlatır. Şurada bir kesme noktası belirleyin: `get_weather`VS Code'a bağlanın ve istemcinizden çağırın. Bir hata ayıklayıcı işleminin başlaması,
görsel bir ana makinenin bağlandığının kanıtı değildir.
—

Modül kökündeki doğrulama ortamından şu komutu çalıştırın:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Bunlar yalnızca Python işlevinin kendisine yapılan çağrılar değil, gerçek SDK rotalarıdır. Testler şunları kapsar:
güncel meta verileri ve yönlendirme başlıklarını, kaynakları/istemleri, geçersiz girdileri,
eksik kaynak hatasını `-32602`ve bağımsız HTTP isteklerini; bunlar
başlatma veya oturum kimliği gerektirmez.

## Denetleyin ve sorunları giderin

Hem aracı hem de kaynağı neden sunmalı? Araç, bir konum için yapılandırılmış bir
gözlem döndürür; kaynak, bunun nasıl yorumlanacağını açıklar.
İstem bir şablondur ve aracı kendisi çağırmaz. Boş konum
bir tahmin değil, hatadır.

HTTP bağlantı noktası meşgulse veya Inspector bağlanamıyorsa diğer dinleyiciyi durdurun
ve URL'yi ve aktarım türünü şu bölümden kontrol edin:
[örnek sorun giderme](code/weather_mcp/README.md#troubleshooting).

Üç yetenek türünü ve sınırlarını incelediniz. Şuraya dönün:
[önceki ders: Laboratuvar 2](../lab2/README.md)veya devam edin:
[Laboratuvar 4: Bir geliştirme iş akışını otomatikleştirin](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->