# MCP veritabanı ve bilgi erişimi laboratuvarları

Bu ders [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu isteğe bağlı ileri düzey yol, 10. modülü izler ve önceki MCP kavramlarını uygular
bir perakende senaryosuna. PostgreSQL ile salt okunur bir perakende analiz sunucusu oluşturun,
satır düzeyinde güvenlik (RLS), ve Microsoft'ta Azure OpenAI kullanarak ürün bilgisi erişimi
Foundry'de. Kullanın **CPython 3.13.17**, **mcp 2.3.0**, ve isteğe bağlı olarak,
**MCP Inspector 2.18.0**.
Bu [sabitlenmiş bağımlılıklar](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) ve
[çalıştırılabilir çözüm](./solution/README.md) bu müfredata dahildir.
Bilgi erişimiyle zenginleştirilmiş üretim (RAG) modelin yanıtını dayandırmak için erişilen verileri kullanır.
Çok turlu istek (MRTR) sunucunun istemciden
bir işlemi tamamlamadan önce eksik girdiyi istemesine olanak tanır.

## Sonraki laboratuvarınızı seçin

Bu 13 laboratuvar tek bir paylaşılan uygulamayı kullanır; ayrı sunucular değildir. Planlayın
Kurulum, indirmeler ve bulut kaynaklarının sağlanması hariç, laboratuvar başına 45–90 dakika.
İlk laboratuvarlar tasarımı açıklar; sonraki laboratuvarlar kurulum ve veritabanı
çalışmalarını temel alır. Bulut ve ana makine alıştırmaları isteğe bağlıdır ve ek hizmetler gerektirir.
Bu öğretim örneği, üretim ortamı sertifikası değildir.

| Ders | Odak | Kaynak veya alıştırma |
| --- | --- | --- |
| [00 Giriş](./00-Introduction/README.md) | MCP'nin faydaları, perakende gereksinimleri, mimari, kurumsal kalıplar, teknolojiler | İş gerekçesi ve güven sınırları |
| [01 Mimari](./01-Architecture/README.md) | Katmanlar, çok kiracılı kullanım, havuzlama, kaynak ömrü, hatalar ve ödünleşimler | `server.py`, `retail.py`, `schema.sql` |
| [02 Güvenlik](./02-Security/README.md) | RLS, Azure kimliği, yetkilendirme, denetim, test ve tehditlere müdahale | Asıl kullanıcı denetimleri, işlem düzeyinde bağlam, güncel HTTP yetkilendirme tasarımı |
| [03 Kurulum](./03-Setup/README.md) | Araçlar, Azure kaynaklarının sağlanması, kapsayıcılar, bağlantı, sorun giderme, iş akışı | Önce çevrimdışı kurulum; isteğe bağlı, operatör denetimli hizmetler |
| [04 Veritabanı](./04-Database/README.md) | Perakende şeması, pgvector, RLS, sentetik veriler, performans, yedekleme ve kurtarma | `schema.sql`, `seed.sql`, gerçek veritabanı doğrulaması |
| [05 Sunucu](./05-MCP-Server/README.md) | SDK sunucusu, havuzlama, iç gözlem, sorgu yürütme, bağlam, sistem durumu, yerel test | Resmî `MCPServer`, keşif, stdio bileşimi |
| [06 Araçlar](./06-Tools/README.md) | Doğrulama, güvenli sorgular, iç gözlem, analiz, hatalar, optimizasyon | Beş yönlendirilmiş araç ve MRTR mağaza seçimi |
| [07 Arama](./07-Semantic-Search/README.md) | Gömme vektörleri, pgvector, anlamsal/karma arama, optimizasyon, öneriler | Sağlayıcı bağdaştırıcısı, veri alımı, sıralama ve öneri araçları |
| [08 Test](./08-Testing/README.md) | Birim/ve tümleştirme testleri, hata ayıklama, gerçeğe yakın yük, izleme, CI | Çevrimdışı SDK/protokol testleri ve isteğe bağlı canlı RLS testi |
| [09 VS Code](./09-VS-Code/README.md) | Ana makine ayarları, sohbet, hata ayıklama, istemler, çalışma alanı ve birden çok sunucu | Güncel stdio yapılandırması ve açık istek bağımsız değişkenleri |
| [10 Dağıtım](./10-Deployment/README.md) | Çok aşamalı kapsayıcı, Container Apps, ağ iletişimi, PostgreSQL HA, CI/CD, ölçeklendirme, izleme | Stdio kapsayıcısı ve koşula bağlı uzaktan dağıtım alıştırması; seçmeli [iki replikalı laboratuvar](./10-Deployment/two-replicas/README.md) |
| [11 İzleme](./11-Monitoring/README.md) | Application Insights, günlükler, ölçümler, uyarılar, panolar, operasyon kılavuzları | Yerel telemetri ve isteğe bağlı bulut gözlemlenebilirliği alıştırmaları |
| [12 En iyi uygulamalar](./12-Best-Practices/README.md) | Performans, sağlamlaştırma, ölçeklendirme, operasyonlar, maliyet, topluluk | Ölçülebilir bitirme projesi ve üretim kabul ölçütleri |

## Buradan başlayın

**Önceki yolculuk:** [10. modül](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Bir MCP sunucusu ve istemcisi çalıştırma konusunda eşdeğer deneyiminiz varsa,
bu isteğe bağlı aşamaya geçin. Python, bir terminal, temel
SQL ve ortam değişkenlerine aşinalık faydalıdır.
Okuyun [giriş bölümünü](./00-Introduction/README.md), ardından laboratuvarları izleyin
sırayla. Şunlarla başlayın: [çevrimdışı testler](./solution/README.md#run-without-external-services)
herhangi bir kaynağı sağlamadan önce. Python ve bağımlılık indirmeleri gerekir;
çevrimdışı testler için Azure, PostgreSQL, Docker ve VS Code gerekmez.

Uygulama, sınırsız model tarafından yazılmış SQL yerine adlandırılmış, parametreli salt okunur
işlemler sunar. Güvenli sorgulama dersi, bir SQL anahtar sözcüğü filtresinin güvenlik sınırı olduğunu öne sürmeden iç gözlem ve
analizi de kapsar.
Mağaza seçimi her çağrıda açıkça belirtilir; seçim yapılmazsa
çok turlu istek (MRTR), bağlantı durumu değil, kullanılır.

## Doğru kontrolleri seçin

Çevrimdışı testler **gerçek resmî SDK'nın**, keşfini, JSON-RPC stdio'sunu,
zorunlu `resultType`, sürüm reddini, beş aracın tümünü, MRTR'yi, bağımsız değişken
doğrulamasını, stderr üzerinden operatör günlüğü kaydını ve eklenen veritabanı/sağlayıcı sınırlarını sınar.
Bunlar **kanıtlamaz** PostgreSQL RLS'yi, pgvector sıralama kalitesini, Azure kimliğini,
Foundry dağıtımının kullanılabilirliğini, VS Code birlikte çalışabilirliğini, kapsayıcı derlemelerini
veya Azure altyapısını.

Canlı veritabanı testi yalnızca `TEST_DATABASE_URL` önceden sağlanmış olduğunu belirtir
ve verilerle doldurulmuş, geçici bir laboratuvar veritabanını. Bu ayar olmadan pytest canlı testi atlar; RLS'yi denetlemek için gerçek bir veritabanı kullanın.
Varsayılan test komutu bulut kaynaklarını dağıtmaz, Docker'ı başlatmaz
veya bulut ücreti oluşturmaz.

## Resmî kaynaklar

- [Sürüm değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Güvenlik için en iyi uygulamalar](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP topluluğu](https://modelcontextprotocol.io/community/communication)

Bitirme projesinden sonra şuraya geçin: [12. modül](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->