# Python uygulamalı sunucu ve istemci

Bu ders şunları hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın `3.13.17`, resmi `mcp` SDK `2.3.0`ve pytest `9.2.0`.
Bu, şu dersteki seçeneklerden biridir: [uygulamalı uygulama dersi](../../README.md):
kurulum ve indirmeler hariç ders için 60–120 dakika ayırın. Python çalıştırma konusunda
rahat olmalı ve araçlar ile kaynakları anlamalısınız.
İstemciyi çalıştıracak, bir araç çağrısını izleyecek ve bir istemi model
yanıtından ayırt edeceksiniz.
SDK, bir MCP uygulaması oluşturmak için kullanılan bir kütüphanedir. Kaynak şablonu, örneğin şu türden bir kaynak adresleri ailesini
tanımlar: `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) şu özellikleri sunar:

| Tür | Ad veya URI | Amaç |
| --- | --- | --- |
| Araç | `completion` | Şuna ait simüle edilmiş bir yanıt döndür `demo-model` |
| Araç | `add` | İki tam sayıyı topla |
| Kaynak | `models://` | Yerel demo modelini açıkla |
| Kaynak şablonu | `greeting://{name}` | Kişiselleştirilmiş bir karşılama mesajı döndür |
| İstem | `review_code` | Kod incelemesi için bir istem oluştur |

Herhangi bir model sağlayıcısıyla iletişim kurulmaz. Sıcaklık ve token parametreleri,
gerçek model üretiminin veya kullanımının kanıtı değil, açıklayıcı girdilerdir.
Token'lar bir modelin kullandığı metin parçalarıdır; sıcaklık genellikle
model yanıtlarının ne kadar çeşitli olacağını etkiler. Bu ayarların hiçbiri simülasyonu değiştirmez.

## Yükleme ve çalıştırma

Bu dizinden, hedef Python yorumlayıcısını kullanarak:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) kendi sunucu alt sürecini başlatır ve kapatır; bu işlemde
aynı Python yorumlayıcısını kullanır. Başka bir sunucuyu ayrı bir terminalde başlatmayın.
Bulunan sürümü, araç adlarını, toplamı içeren JSON çıktısı verir `12`,
simüle edilmiş tamamlamayı, model açıklamasını, karşılama mesajını ve inceleme istemini.
Örneğin, `"sum": "12"` ve `"greeting": "Hello, MCP Explorer!"`.

Etkinleştirme engellenirse şunu çalıştırın:
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
ardından `.\.venv\Scripts\python.exe client.py` etkinleştirmeden. Aşağıdaki testlerde
aynı yorumlayıcıyı kullanın. İçe aktarma başarısız olursa yüklemenin, istemciyi çalıştıran yorumlayıcı için
başarılı olduğunu kontrol edin.

**Windows sınırlaması:** Python ile yapılan testlerde keşif zaman aşımına uğradı:
`3.13.14` ve `mcp` `2.3.0`. Yukarıdaki ayar istemcide arabelleği devre dışı bırakır, ancak
SDK, `PYTHONUNBUFFERED` ayarını sunucu alt sürecine iletmez. Bu sürecin arabelleğini devre dışı bırakmak için
şunu açıkça yapılandırın: `env={"PYTHONUNBUFFERED": "1"}` içinde
`StdioServerParameters` ya da `-u` Python argümanlarında sunucu betiğinden önce ekleyin. Bu değişikliklerin hiçbiri sayfalandırma zaman aşımları için doğrulanmış bir çözüm değildir.
(Bu parça, sayfalandırma zaman aşımları için doğrulanmış bir çözüm olmadığı bilgisini sürdürür.)

Başka bir stdio istemcisinin sunucuyu başlatmasını sağlamak için şunu yapılandırın: `python server.py`.
Bu komutu doğrudan başlatmak, standart üzerinden MCP iletilerini bekler
girdi// (stdio). Sunucu günlükleri standart hataya gider (stderr), hiçbir zaman
standart çıktıya (stdout), çünkü protokol iletileri bu kanalı kullanır. Bu örnekte uzak bir dinleyici
veya OAuth yoktur. OAuth, hizmetlere erişim izni vermeye yönelik bir çerçevedir.
Bu modern akışta uzak bir dinleyici veya OAuth yoktur.

## Geçerli protokolün keşif sürecini anlama

Keşif, istemcinin sunucunun neleri desteklediğini öğrenmesini sağlar. İstemci şu sürümü seçer:
`mode="2026-07-28"` böylece daha eski bir sürümü sessizce kullanamaz
sürüm. SDK'de `2.3.0`, bir sürüm seçmek yerel bir keşif
sonucunu da önceden doldurur. Yalnızca `session.discover()` çağrısı, sunucuya sormadan bu kaydedilmiş sonucu döndürebilir. Gerçek sunucuyu denetlemek için istemci
şunu gönderir:
`session.send_discover`, yanıtı doğrular, sunulan sürümü denetler,
ardından bu yanıtı kullanır.

Sonraki istekler protokol sürümünü ve istemci meta verilerini taşır;
istemciyi tanımlayan bilgileri. Bu modern akışta `initialize` /
`notifications/initialized` alışverişi yoktur.

## Testleri çalıştırma

```powershell
python -m pytest -q tests
```

Beş denetim gerçek SDK sunucularını başlatır, her özelliği kullanır, desteklenmeyen
modelleri ve hatalı bağımsız değişkenleri reddeder, belgelenen iki istemciyi de çalıştırır
ve ham stdio sonuç meta verileriyle desteklenmeyen sürüm hatalarını doğrular.
Test paketi ayrıca
[sayfalandırma sunucusunu ve istemcisini](../../pagination/README.md)de kapsar; buna tüm
sayfalar, eski ve geçersiz imleçler ile eksik kaynaklar dahildir.

## Sunucuyu inceleme

Şu adımları izleyin: [Inspector CLI kurulumu](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector'ın aynı yorumlayıcıyı başlatması için sanal ortamı etkin durumda tutun
ve yüklenen SDK'yi kullanmasını sağlayın.

## Denetleme ve devam etme

Şunu bulun: `add` içinde [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) ve içindeki çağrısını [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Neden `review_code` tek başına bir kod incelemesi değildir? Bir istem döndürür; bir modeli
çağırmaz.

İstemci sunucuyu keşfeder ve sunucunun araçlarını, kaynaklarını ve istemini kullanır.
Tamamlama yanıtı simüle edilmiştir, bir model tarafından oluşturulmamıştır. Şuraya dönün:
ders [alıştırması](../../README.md#exercise) ya da şunu deneyin:
[sayfalandırma](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->