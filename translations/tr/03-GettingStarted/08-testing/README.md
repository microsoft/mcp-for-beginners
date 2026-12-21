# Test etme ve hata ayıklama

Bu ders şu hedefi ele alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Tahmini süre:** Kurulum hariç 45–90 dakika.
**Ön koşul:** [Inspector](../13-mcp-inspector/README.md) ve güvenlik
öğrenme yolunda açıklanan [aşamasını](../README.md#your-learning-path).

**Yolculuk:**
[Önceki: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Sonraki: Dağıtım](../09-deployment/README.md).

MCP sunucunuzu test etmeye başlamadan önce, hata ayıklama için kullanılabilen araçları ve en iyi uygulamaları anlamak önemlidir. Etkili testler, sunucunuzun beklendiği gibi davranmasını sağlar ve sorunları hızla belirleyip çözmenize yardımcı olur. Aşağıdaki bölümde MCP uygulamanızı doğrulamak için önerilen yaklaşımlar açıklanmaktadır.

## Genel Bakış

Bu derste doğru test yaklaşımını ve en etkili test aracını nasıl seçeceğiniz ele alınmaktadır.

Sabitlenmiş [upstream kapısı](../../.github/conformance/README.md) artık
her iki rolü de kapsıyor: 37 zorunlu sunucu senaryosu ve 32 zorunlu Python SDK istemci
senaryosu; olumsuz kontroller ve saklanan kablo kanıtları da buna dâhil. Başarılı bir
temel çizgiyi dikkate alan sunucu işi, bilinen hatalarını yine de bildirir; bu, temiz bir
uyumluluk geçişi değildir. İstemci kapısının hata temel çizgisi yoktur ve belgelenmiş
eski mock istisnası, temmuz ayına ait kablo kanıtı değildir.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Test için çeşitli yaklaşımları açıklamak.
- Kodunuzu etkili bir şekilde test etmek için farklı araçları kullanmak.


## MCP Sunucularını Test Etme

MCP, sunucularınızı test etmenize ve hatalarını ayıklamanıza yardımcı olacak araçlar sağlar:

- **MCP Inspector**: Hem CLI aracı hem de görsel araç olarak çalıştırılabilen bir komut satırı aracı.
- **Elle test etme**: Web istekleri göndermek için curl gibi bir araç kullanabilirsiniz; ancak HTTP çalıştırabilen herhangi bir araç iş görür.
- **Birim testleri**: Hem sunucu hem de istemci özelliklerini test etmek için tercih ettiğiniz test çerçevesini kullanabilirsiniz.

### MCP Inspector'ı Kullanma

Inspector, Node.js ile oluşturulmuştur. Bu `npx` komut bir paketi indirebilir
paket yerel olarak zaten mevcut değilse; npm indirilen paketi önbelleğe alabilir.

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) şunları yapmanıza yardımcı olur:

- **Sunucu Özelliklerini Keşfetme**: Kullanılabilir kaynakları, araçları ve istemleri otomatik olarak algılama
- **Araç Yürütmesini Test Etme**: Farklı parametreleri deneyip yanıtları gerçek zamanlı olarak görme
- **Sunucu Meta Verilerini Görüntüleme**: Sunucu bilgilerini, şemaları ve yapılandırmaları inceleme

TypeScript ilk sunucusunu [oluşturun](../01-first-server/solution/typescript/README.md)
ve dizininden şu komutu çalıştırın:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Komut, Inspector'ı ve seçilen yerel sunucuyu başlatır. Görüntülenen
bağlantıyı kullanarak web arayüzünü açın, modern protokol dönemini seçin ve
sunucunun araçlarını, kaynaklarını ve istemlerini incelemek için bağlanın.

Aşağıdaki görselde yerel bir sunucuya bağlanmadan önce Inspector 0.10.2
gösterilmektedir; mevcut arayüz farklı olabilir.

![Bağlantısı kesilmiş bir Node stdio sunucusunu gösteren eski Inspector görünümü.](../../../../translated_images/tr/connect.141db0b2bd05f096.webp)

Bu aracı, `--cli` özniteliğini ekleyerek CLI modunda da çalıştırabilirsiniz. Sunucudaki tüm araçları listeleyen bir araç örneği:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

npm kayıt defterinizde Inspector 2.18.0 bulunmuyorsa
[kaynak koddan derleme yönergelerini](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI ile sınırlı bir alternatif olarak kullanın.

### Elle Test Etme

Sunucu özelliklerini test etmek için Inspector aracını çalıştırmanın yanı sıra, örneğin curl gibi HTTP kullanabilen bir istemci çalıştırmak da benzer bir yaklaşımdır.

Modern HTTP istekleri birbirinden bağımsızdır. Bir başlatma el sıkışması ya da
protokol oturum kimliği yoktur. Şu sunucuyu başlatın: [temel kimlik doğrulamalı TypeScript sunucusunu](../11-simple-auth/code/basic/typescript/README.md)
şurada `http://127.0.0.1:8000/mcp`ayarlayarak `MCP_TOKEN` her iki kabukta da yerel olarak oluşturulmuş bir
gizli değer kullanın. Aşağıdaki Bash örneğinde curl kullanılır; PowerShell'de
şunu `curl.exe` ve ilgili ortam değişkeni söz dizimini kullanın.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Başarılı kablo yanıtları şunları içerir: `resultType: "complete"`. Keşif ve liste yanıtları
ayrıca şu gibi önbellek meta verileri de içerir: `ttlMs` ve `cacheScope`. Inspector ve SDK'nın
kolaylık yöntemleri bu alanları normalleştirerek kaldırabilir: kablo sözleşmesini
doğrularken ham yanıtları inceleyin. Desteklenmeyen revizyonlar hata
`-32022`döndürür. Eksik kimlik bilgileri HTTP 401; reddedilen Host ve Origin başlıkları
ise 403 döndürür. Örnek, bağımsız bir GET akışı sunmaz.

Şu [otomatik JS/TS protokol paketini](../tests/javascript/README.md) kullanarak
bu sözleşmeleri bulut kimlik bilgileri olmadan tekrarlanabilir biçimde denetleyin.

### Birim Testleri

Beklendiği gibi çalıştıklarından emin olmak için araçlarınız ve kaynaklarınız için birim testleri oluşturun. İşte örnek bir test kodu.
Paylaşılan Python test gereksinimlerini [yükleyin,](../tests/python/README.md),
bu örneği şu adla kaydedin: `test_example.py`ve aynı ortamda çalıştırın:

```sh
python -m pytest -q test_example.py
```

Başarılı bir çalıştırma tek test bildirir.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Önceki kod şunları yapar:

- Testleri işlevler olarak oluşturmanıza ve assert ifadeleri kullanmanıza olanak tanıyan pytest çerçevesinden yararlanır.
- Bir `add` aracı olan MCP sunucusu oluşturur.
- Koşulların karşılandığını denetlemek için `assert` ifadesini kullanır.

Daha fazla örnek için [Python SDK liste yöntemi testlerine](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

bakın. Yukarıdaki dosyayla, özelliklerin beklendiği gibi oluşturulduğundan emin olmak için kendi sunucunuzu test edebilirsiniz.

Tüm büyük SDK'larda benzer test bölümleri bulunur; bu nedenle seçtiğiniz çalışma ortamına uyarlama yapabilirsiniz.

### Üç araç, üç soru

Bir araçtan alınan başarılı sonuç, başka bir aracın sorusunu yanıtlamaz:

| Kanıt | Yanıtladığı soru | Kanıtlamadığı şey |
| --- | --- | --- |
| Inspector 2.18.0'da başarılı bir çağrı | Bu istemci bu sunucuya erişip bir kez sonuç alabiliyor mu? | Hangi protokol revizyonunun çalıştığını veya sunucunun geçersiz girdileri nasıl ele aldığını |
| Bir paketin geri yüklenmesi | Sabitlenmiş SDK sürümü yüklendi mi? | Kodun modern API'yi kullandığını veya uzlaşma sağladığını `2026-07-28` |
| Başarılı bir upstream uyumluluk senaryosu | Sunucu, adı belirtilen bir spec gereksinimini karşılıyor mu? | Araçlarınızın doğru olduğunu veya çalıştırmadığınız senaryoların başarılı olduğunu |

Bu depo, CI'da sabitlenmiş bir upstream uyumluluk kapısı çalıştırır.
[Uyumluluk kapısı kılavuzu](../../.github/conformance/README.md) tam olarak kullanılan
paket sürümünü, commit'i ve senaryoları belirtir; ayrıca işin başarısız olmasını gerektiren, bilerek bozulmuş bir
sunucu içerir. Bunu kendi CI'ınız için örnek alın: paketi sabitleyin, hangi
senaryoların çalıştırıldığını kaydedin ve bir olumsuz test fikstürü bulundurun.

## Anladıklarınızı kontrol edin

Geçersiz bir araç bağımsız değişkeni neden test edilir? Geçersiz girdinin, başarılı bir sonuç sanılmak yerine
hatayla sonuçlanıp sonuçlanmadığını denetler.

## Özet

Etkileşimli keşif için Inspector'ı, kablo ayrıntıları için ham HTTP'yi ve
tekrarlanabilir denetimler için otomatik testleri kullanın.

## Örnekler 

- [Java Hesap Makinesi](../samples/java/calculator/README.md)
- [.NET Hesap Makinesi](../samples/csharp/README.md)
- [JavaScript Hesap Makinesi](../samples/javascript/README.md)
- [TypeScript Hesap Makinesi](../samples/typescript/README.md)
- [Python Hesap Makinesi](../samples/python/README.md)

## Ek Kaynaklar

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Sırada Ne Var?

- Sonraki: [Dağıtım](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->