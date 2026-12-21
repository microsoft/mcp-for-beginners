# Azure Content Safety'yi MCP ile uygulama

Bu ders şu hedef kitleye yöneliktir: [MCP belirtimi 2026-07-28][mcp-spec].
Güncel [yetkilendirme gereksinimlerini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ve [resmî güvenlik en iyi uygulamalarını](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
uygulayın.
Bu belge, çalıştırılabilir bir Azure SDK uygulamasını değil, bir tümleştirme modelini açıklar.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Seviye:** Orta düzey tasarım başvurusu. **Tahmini süre:** 20 dakika,
kurulum hariç.

**Ön koşullar:** Şunları okuyun: [Azure Content Safety kavramları](./azure-content-safety.md)
ve [güvenlik dersini](./README.md). **Ara yazılım,** istek işleme sürecinin parçası olarak çalışan koddur; bir
sınıflandırıcı **içeriği** olası riskler açısından analiz eder. Bir sınıflandırıcının sonucu yetkilendirme sağlamaz. OAuth
istek terimleri için
[gelişmiş terimler](./README.md#terms-for-the-advanced-references) bölümüne bakın.
Bu sayfa, denetimlerin nereye yerleştirilmesi gerektiğini açıklar; çalıştırılabilir bir
Azure SDK uygulaması değildir. Hizmet kurulumu için bağlantısı verilen Azure hızlı başlangıç kılavuzunu kullanın.

## Öğrenme hedefleri

Bu tasarım başvurusunu okuduktan sonra şunları yapabileceksiniz:

- İçerik incelemesini ve yetkilendirmeyi bir istek akışına yerleştirmek.
- Gerekli bir inceleme denetimi zaman aşımına uğradığında ne yapılacağını açıklamak.

> **Ele Alınan OWASP MCP Riski**: [MCP06 - Amaç Akışı Altüst Etme](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

MCP güvenliğini istem enjeksiyonuna, araç zehirlenmesine ve yapay zekâya özgü diğer güvenlik açıklarına karşı güçlendirmek için Azure Content Safety'nin tümleştirilmesi önemle tavsiye edilir. Bu uygulama kılavuzu şu kaynakla uyumludur: [MCP Güvenlik Zirvesi Atölyesi (Sherpa)](https://azure-samples.github.io/sherpa/) Kampı 3: I/O Güvenliği.

## MCP Sunucusuyla Tümleştirme

Azure Content Safety'yi MCP sunucunuzla tümleştirmek için içerik güvenliği filtresini istek işleme işlem hattınıza ara yazılım olarak ekleyin:

1. Sunucu başlatılırken filtreyi başlatın.
2. Her isteğin kimliğini doğrulayın, kapsamları ve bağımsız değişkenleri doğrulayın ve isteğin
   `Host`, `Origin`, ayrılmış `_meta`ve yansıtılmış HTTP üst bilgilerini denetleyin.
3. Araç yürütülmeden önce güvenilmeyen içeriği inceleyin. İşlem izinlerini içerik sınıflandırıcısının kararından
   bağımsız tutun.
4. Aşağı akış araçlarından alınanlar da dahil olmak üzere, giden içeriği döndürmeden önce inceleyin. Protokolün
   zarfını `resultType` koruyun.
5. Güvenlik olaylarını hassas bilgileri çıkararak kaydedin ve belirteçleri, kişisel verileri veya ham hassas içeriği
   günlüğe kaydetmeden ilke ihlalleri için uyarı oluşturun.
6. İnceleme başarısız olursa korunan işlemi durdurun ve açık bir
   hata döndürün. Güvenlik denetimi başarılı olmuş gibi asla devam etmeyin.

MCP'nin `2026-07-28` başlatma el sıkışması veya protokol oturumu yoktur. Şunları kullanın:
`server/discover` ve açık bağımsız değişkenler ya da sorumlu kimliğine bağlı tutamaçlar. MRTR için
her yeniden denemede yeniden yetkilendirin ve içeriği inceleyin; korunanı kullanmadan önce
`requestState` doğrulayın. İstek modeli
[denetim listesine](./README.md#secure-the-current-request-model).

bakın.
İçerik incelemesi güvenli olmayan veya düşmanca metinleri belirlemeye yardımcı olabilir, ancak araç zehirlenmesinin, veri sızdırmanın ya da zararlı içeriğin saptanmasını
garanti edemez. Araç bütünlüğü denetimlerini, erişim kontrollerini ve çıktı işlemeyi ayrı
savunma katmanları olarak kullanın.

## Bir hata yolunu denetleme

İnceleme hizmetinin, ilkenizin incelenmesini zorunlu kıldığı bir araç eylemini gerçekleştirmeden önce zaman aşımına uğradığını
varsayalım. Bu eylemi durdurun ve zaman aşımını başarılı bir sonuç olarak değerlendirmek yerine
açık bir hata döndürün. Yalnızca yeni bir istek yetkilendirildikten ve inceleme başarıyla tamamlandıktan sonra
yeniden deneyin.

## Azure Content Safety Tümleştirmesi için En İyi Uygulamalar

1. **Özel Engelleme Listeleri**: Özellikle MCP enjeksiyon kalıpları için özel engelleme listeleri oluşturun
2. **Önem Derecesi Ayarı**: Önem derecesi eşiklerini özel kullanım durumunuza ve risk toleransınıza göre ayarlayın
3. **Kapsamlı Koruma**: İçerik güvenliği denetimlerini tüm giriş ve çıkışlara uygulayın
4. **Önbelleğe Alma**: İnceleme sonuçlarını içerik, ilke,/model sürümü ve
   kiracı sınırına göre anahtarlayın. MCP sonuçları için `ttlMs`/`cacheScope` kurallarına uyun;
   başka bir sorumlu kimliğin önbelleğe alınmış içeriğini veya yetkilendirme kararlarını yeniden kullanmayın.
5. **Hata davranışı**: İnceleme gerektiren işlemlerde varsayılan olarak erişimi reddedin
   hizmet zaman aşımına uğradığında veya kullanılamadığında; açık bir hata döndürün
6. **Kullanıcı Geri Bildirimi**: Güvenlik endişeleri nedeniyle içerik engellendiğinde kullanıcılara açık geri bildirim sağlayın
7. **Sürekli İyileştirme**: Gelişen tehditlere göre engelleme listelerini ve kalıpları düzenli olarak güncelleyin

Sınıflandırıcılar her istem enjeksiyonunu güvenilir biçimde önleyemez. Kabul edilen
içeriği güvenilmeyen olarak değerlendirin, en az ayrıcalık ilkesini uygulayın, sembolik bağlantıları
çözdükten sonra dosya sistemi erişimini kısıtlayın ve hassas işlemler için insan onayını koruyun.

## Ek Kaynaklar

### OWASP MCP Güvenlik Rehberi
- [OWASP MCP Azure Güvenlik Kılavuzu](https://microsoft.github.io/mcp-azure-security-guide/) - Azure uygulamasını içeren kapsamlı OWASP MCP Top 10
- [MCP06 - İstem Enjeksiyonu](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - İstem enjeksiyonunu azaltmaya yönelik ayrıntılı kalıplar
- [MCP Güvenlik Zirvesi Atölyesi](https://azure-samples.github.io/sherpa/) - Uygulamalı Kamp 3: I/O Güvenliği içerik güvenliğini ele alır

### Azure Belgeleri
- [Azure Content Safety'ye Genel Bakış](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields Belgeleri](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety Hızlı Başlangıç Kılavuzu](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Özet

İçeriği ayrı bir katman olarak inceleyin ve gerekli bir inceleme
başarısız olduğunda korunan işlemleri durdurun. İstekleri yetkilendirmeye ve araç erişimini kısıtlamaya devam edin.

## Sırada Ne Var?

- Önceki: [Azure Content Safety kavramları](./azure-content-safety.md)
- Şuraya dön: [Güvenlik dersi](./README.md)
- Temel öğrenme yolculuğuna devam edin: [Basit kimlik doğrulama](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->