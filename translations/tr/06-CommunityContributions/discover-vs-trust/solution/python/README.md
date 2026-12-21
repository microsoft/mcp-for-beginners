# Python'da keşfetmek güvenmekle aynı şey değildir

> Bu ders şunları hedefler [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yerel kayıt listesini doğrulayın, kişinin onayladığı araç tanımlarını sabitleyin,
ve araç çıktısını alıntılanmış veri olarak tutun. Önce [laboratuvar genel bakışını](../../README.md)
okuyun.

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta etkinleştirmek için `source .venv/bin/activate` yerine kullanın. Tek
sabitleme MCP SDK 2.3.0'dır. Şema denetimi `jsonschema`kullanır; bunu SDK
zaten yükler.

## Çalıştırın

```powershell
python -W error client.py
```

İstemci, içindeki üç listeyi doğrular `fixtures`başlatır `server.py` üç kez
stdio üzerinden ve bir JSON raporu yazdırır. Bunu şununla karşılaştırın:
[beklenen çıktı](../../README.md#run-the-lab).

Seçmeli etkinlik Beta'dır ve isteğe bağlıdır. Her çalıştırmada düzenek boş bir
`127.0.0.1` bağlantı noktasında başlatılır, ardından durdurulur:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Dosyalar

| Dosya | Amaç |
| --- | --- |
| `trust_gate.py` | Liste doğrulaması, paket mutabakatı, kaynak anahtarlı izin listesi, tanım karma değeri, araç geçidi ve alıntılanmış çıktı |
| `server.py` | Şu `MCPServer` düzeneği şununla çalıştırın `--variant trusted` veya `--variant changed` stdio üzerinden. Seçmeli etkinlik için `loopback_http` onu şu bağlantı noktasında sunar `127.0.0.1` ve bir AI Catalog ile Server Card kullanır. |
| `client.py` | Üç çalıştırmalı izlenecek yol |
| `server_card.py` | Beta seçmeli etkinliğinin kartı alma, doğrulama ve şununla karşılaştırma adımları `server/discover` |
| `server_card_elective.py` | Seçmeli etkinliği bir kart varyantı için çalıştırır |
| `skill_gate.py` | Skills seçmeli etkinliğinin ana makine tarafındaki geçidi: bildirim dosyası denetimleri, kaynağa bağlı onaylar, tembel doğrulanmış okumalar ve `allowed-tools` yetkiler |
| `fixtures/skills.json` | Kaydedilmiş üç `skills/list` anlık görüntü: güvenilir, eklenmiş bir dosya ve değiştirilmiş bir açıklama |
| `test_discover_vs_trust.py` | Çevrimdışı 37 test |
| `fixtures/` | Geçerli bir liste, geçersiz bir liste, yanlış ad alanına sahip bir liste ve işaretçisiyle birlikte yerel paket meta verileri `mcp-name` işaretleyici |
| `schema/` | Sabitlenmiş kayıt ve Server Card şemaları, lisansları ve [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL'leri, commit'leri ve SHA-256 karmalarıyla birlikte |

## Doğrulayın

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

37 testin başarılı olmasını bekleyin. Bunları şununla da çalıştırabilirsiniz:
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testler, bunun dışında ağ kullanmaz: `127.0.0.1` kimlik bilgisi gerektirmez ve düzenek
hiçbir yere yazmaz. Çoğu test işlem içi bir sunucuya bağlanır. Seçmeli etkinliğin
testleri, HTTP düzeneğini boş bir loopback bağlantı noktasında başlatır; belgelenmiş betik
testleri çalıştırır `client.py` ve `server_card_elective.py` alt süreçler olarak;
uyarılar hata olarak değerlendirilir.

| Test sınıfı | Neyi kanıtladığı |
| --- | --- |
| `ListingTests` | Geçerli liste başarıyla doğrulanır. Geçersiz liste sabitlenmiş şemayı, yanlış ad alanına sahip liste ise ad alanı ve sahiplik denetimlerini geçemez. Benzer görünen ad alanları, paket uyuşmazlıkları, yanlış npm veya OCI işaretçileri, sürüm aralıkları ve değiştirilmiş şema baytları reddedilir. |
| `DiscoveryIsNotPermissionTests` | Keşfedilen bir araç, izin listesine eklenene kadar çağrılamaz. `readOnlyHint` onay vermez. Onay, yapılandırılmış kaynağa bağlıdır; `serverInfo`. |
| `ToolPoisoningTests` | Değişmemiş bir tanım denetimden geçer. Değiştirilmiş bir açıklama, yeni bir araç veya yalnızca ek açıklamalarda yapılan bir değişiklik, kişi onaylayana kadar engellenir. Değiştirilmiş çıktı ve enjekte edilmiş metin, kaynaklarıyla birlikte alıntılanmış veri olarak kalır. |
| `ServerCardElectiveTests` | Beta seçmeli etkinliği: doğru bir kart eşleşir `server/discover` ve hiçbir yetki vermez; sapmış bir kart şuna kıyasla başarısız olur `server/discover`, geçersiz bir kart şema doğrulamasından geçemez, loopback dışındaki düz HTTP reddedilir ve katalog girdisi tam olarak şunlardan birini gerektirir: `url` veya `data`. |
| `DocumentedScriptsTests` | Her iki betik de şununla çalışır `-W error`stderr'e hiçbir şey yazmaz ve temel sonuçları yazdırır. |

Şuraya dönün: [laboratuvar genel bakışı](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->