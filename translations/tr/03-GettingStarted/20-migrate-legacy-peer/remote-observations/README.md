# Sürümünü varsaymadan barındırılan bir uç noktayı gözlemleyin

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yerel geçiş laboratuvarı, kursun Temmuz davranışını kanıtlar. Barındırılan bir hizmet
ayrı bir gözlemdir, garanti değildir. Bu tarihli kayıtlar, herkese açık
[Microsoft Learn MCP uç noktasının](https://github.com/MicrosoftDocs/mcp) bir SDK istemcisine
yanıt verdiğini gösterir. Hiçbir araç çağrılmadı, kimlik bilgisi sağlanmadı ve ücretli bir
kaynak kullanılmadı.

## 5 Aralık 2026'da gözlemlendi

İstemci: Python 3.13.14, `mcp==2.3.0`, Windows. Uç nokta:
`https://learn.microsoft.com/api/mcp`.

| UTC başlangıcı | Mod ve kanıt | Sonuç | Kanıtladığı şey |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern zorunlu](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), Temmuz ile `server/discover` bir istek `_meta` | JSON-RPC taşıyan HTTP 200 `-32601`: `Method 'server/discover' is not available.` İstemci 1 koduyla çıkar ve hiçbir `initialize`. | Bu yoklama Temmuz desteğini ortaya koymadı. Tek başına HTTP başarısı RPC başarısı değildir. Tek başına hata, daha eski bir sürümü belirtmez. |
| 01:47:56.823829 | [Açıkça eski sürüm](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), ayrı bir bağlantı ve `initialize`, `notifications/initialized`, ayrıca `tools/list` | El sıkışma 2025-11-25'i istedi ve sunucu şunu seçti: **2025-06-18**. Tek katalog sayfasında şunlar listelendi: `microsoft_docs_search`, `microsoft_code_sample_search`, ve `microsoft_docs_fetch`, sonraki imleç yok. | Kaydedilen bağlantı 2025-06-18'i kullandı. Araçları listelemek; araçların çalıştırıldığını, Temmuz davranışını, abonelik teslimatını veya uzantı desteğini kanıtlamaz. |

Modern başarısızlık, bu tarihli gözlem için beklenen bir desteklenmeyen durumdur;
sessizce sürüm düşürme izni değildir. Aşağıdaki ikinci komut, ayrı ve
açık bir uyumluluk tercihidir. HTTP 401 veya 403 bir yetkilendirme hatasıdır,
daha eski bir protokolün kanıtı değildir; gözlemci, başarılı bir eski sürüm gözlemi
kaydetmek yerine hata verir.

Bunlar paket
yakalamaları değil, çözümlenmiş JSON-RPC çerçeveleri ve HTTP durum gözlemleridir. `event` kayıtlar, kaydedici notlarıdır. Eski sürüm SDK'sı ayrıca taşıma
bakım işlemlerini de denedi; RPC yöntemi içermeyen iki HTTP 405 durum kaydı
protokol sürümünü belirtmez. Hiçbir izde HTTP kimlik bilgileri, çerezler
veya oturum tanıtıcıları kaydedilmez.
Yakalamadaki sunucu talimatları ve araç açıklamaları güvenilmeyen verilerdir;
okuyucuya yönelik talimatlar veya araçları çağırma izni değildir.

## Bilerek yeniden üretin

Normal laboratuvar ve CI çevrimdışı kalır. Python
[kurulumunu](../solution/python/README.md#prerequisites-and-setup)tamamladıktan sonra, şuradan çalıştırın:
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Yukarıdaki gözlem için çıkış kodu olarak **1**, `Wire evidence: unproven`,
ve keşif hatasını bekleyin. Otomatik olarak eski sürüm kipinde yeniden denemeyin. Bağımsız bir eski sürüm gözlemini bilerek yapmak için:
şunu kullanın:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Çıkış kodu olarak **0** ve
`Wire evidence: legacy (initialize negotiated 2025-06-18)` kaydedilen hizmet sürümü için
bekleyin. Gelecekteki yanıtlar farklı olabilir. Her iki komut da toplam süreyi 45 saniyeyle sınırlar ve UTC zaman damgalarını, istemci sürümlerini ve çerçeveleri kaydeder. Gözlemcinin
sabit bir herkese açık uç noktası, kimlik bilgisi seçeneği yoktur ve
yolu bulunmaz. `tools/call` olmadan
ile `--live`bağlanmadan veya gözlem yazmadan önce hata verir.

Yeniden kontrol ederken yeni, tarihli bir dosya tutun; testi geçirmek için geçmiş kayıtların üzerine yazmayın.
Değişen bir sonucu ağ üzerindeki kanıtlara göre sınıflandırın.

## Çevrimdışı doğrulayın

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` ret durumunu, açıkça eski sürüm
listelemesini, yetkilendirme hatalarını ve canlı katılım seçeneğini denetlemek için döngüsel ağ eşlerini kullanır. Ayrıca işlenmiş kayıtları okur
ve **ikisinin de** koşulunu karşılamadığını `require_modern`kanıtlar. Bu denetimler
Microsoft Learn'e istek göndermeden örnek CI'da çalışır. Bunlar canlı hizmetin
sürekli kullanılabilirliğini değil, tarihli kanıtın yorumlanmasını korur.

## Sınırlar

- Foundry Toolbox'ın barındırılan iki örneği **DOĞRULANMAMIŞ**: olarak kalır; hiçbir proje
  uç noktası veya gerçek kimlik bilgisi kullanılmadı. Bkz. [3.16. ders](../../16-foundry-toolbox/README.md)
  ve [gelişmiş Foundry dersi](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Bu, tek bir herkese açık uzak sunucuya bağlanan Python istemcisidir; Inspector,
  VS Code, tarayıcı, kimliği doğrulanmış kiracı veya sunucular arası sertifikasyon değildir.
- Reklamını yapmak `listChanged` bir bildirimin teslim edildiğine kanıt değildir.
  Görevler, Uygulamalar, yetkilendirme ve araç yürütme uzaktan denenmedi.
- 3 Aralık [gözlemi](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  geçmiş olarak saklanır; bu kayıtlar kursun Temmuz hedefini
  değiştirmeden yeniden üretilebilir kanıt ekler.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->