# .NET Streamable HTTP sunucusu

Bu ders, [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ve resmî C## SDK 2.4.1'yi temel alır.

Streamable HTTP üzerinden yerel bir hesap makinesi sunucusu çalıştırın.

## Öğrenecekleriniz

Bir HTTP sunucusunun toplama aracını keşfedip çağırın.

## Ön koşullar

Şunu kullanın: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (çalışma zamanı 10.0.15) ve [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector 2.18.0 için).
Aşağıdaki komutları bu dizinden çalıştırın.
Şu konudaki [Streamable HTTP dersini](../../README.md).

SDK, durum bilgisi tutmayan istekleri şu özelliklerle sunar: `server/discover`istek başına sürüm ve yetenek meta verileriyle ve `resultType` alanlarıyla. Mevcut HTTP istemcileri `Mcp-Method` ve araç çağrıları için `Mcp-Name`gönderir; başlatma el sıkışması veya protokol oturumu yoktur.

## -1- Bağımlılıkları yükleyin

```bash
dotnet restore
```

## -2- Örneği çalıştırın

```bash
dotnet run
```

Sunucu varsayılan olarak `127.0.0.1:3001` adresine bağlanır ve MCP'yi Streamable
HTTP üzerinden şu adreste sunar: `/mcp`. Varsayılan Host izin listesi yalnızca döngüsel bağlantı adlarına ve
adreslerine izin verir. Bir `Origin` başlığı olmadan gelen istekler kabul edilir; sağlanan bir
`Origin` isteğin şeması ve yetki bilgisiyle tam olarak eşleşmelidir. Bu yerel
demoda kimlik doğrulama yoktur. Uzak erişime açmadan önce HTTPS ve yetkilendirme ekleyin ve
`AllowedHosts` dağıtım ana makine adınız için yapılandırın.

## -3- Örneği test edin

Aşağıdaki komutu çalıştırmadan önce ayrı bir terminal başlatın ((sunucunun hâlâ çalıştığından emin olun).).

Sunucu bir terminalde çalışırken başka bir terminal açın ve şu komutu çalıştırın:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Bu komut, örneği test etmenizi sağlayan görsel arayüze sahip bir web sunucusu başlatmalıdır.

> Aktarım türü olarak **Streamable HTTP'yi** seçin ve URL'yi şu şekilde ayarlayın: `http://127.0.0.1:3001/mcp`.

Sunucu bağlandıktan sonra: 

- araçları listelemeyi deneyin ve `add_numbers`aracını 2 ve 4 bağımsız değişkenleriyle çalıştırın; sonuçta 6 görmelisiniz.

> [!NOTE]
> C## yöntemi çağrılır `AddNumbers`; MCP C## SDK bunu snake_case snake_case biçiminde `add_numbers`.

### CLI modunda test etme

Şu komutu çalıştırarak doğrudan CLI modunda başlatabilirsiniz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Listede `add_numbers` şu tamsayı girdileriyle `a` ve `b`bulunmalıdır. Tam
yanıtlar ayrıca `resultType`, `ttlMs`ve `cacheScope`.

Bir aracı çağırmak için şunu yazın:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Araç sonucu şunu içermelidir: `3`.

> [!TIP]
> Daha fazla bilgi için [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Otomatik protokol testi

Depoyu bütünüyle klonladıktan sonra [.NET test talimatlarını](../../../tests/dotnet/README.md)izleyin. Test paketi; keşfi, listelemeyi, `add_numbers`desteklenmeyen sürüm hatalarını, HTTP meta veri başlıklarını, protokol oturumlarının bulunmamasını ve güvenilmeyen kaynakların, izin listesinde olmayan ana makinelerin ve bağımsız GET akışlarının reddedilmesini denetler.

npm kayıt defterinizde sabitlenmiş Inspector sürümü yoksa, bağlantı verilen
test talimatlarında kaynak koddan nasıl derleneceği açıklanıyor. CLI'nin eski varsayılanından kaçınmak için
`--protocol-era modern` kullanın.

## Sorun giderme

Inspector bağlanamıyorsa sunucunun 3001 numaralı bağlantı noktasında çalıştığını ve
yukarıda gösterilen uç noktayla Streamable HTTP'yi seçtiğinizi kontrol edin.

## Anladıklarınızı kontrol edin

Bu döngüsel bağlantı demosu çağıranların kimliğini doğruluyor mu? Hayır. Uygun yetkilendirme
ve dağıtım denetimleri eklemeden önce uzaktan erişime açmayın.

## Özet

Yerel sunucu, Streamable HTTP üzerinden hesap makinesi aracı çağrılarını işler.

## Sırada ne var?

Şununla devam edin: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->