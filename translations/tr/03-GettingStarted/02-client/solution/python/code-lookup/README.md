# İsteğe bağlı alıştırma: stdio üzerinden yerel kod arama

Bu ders şu hedefi gözetir: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython kullanın **3.13.17** ve **mcp==2.3.0**, şurada belirtildiği gibi:
[Python istemci kurulumu](../README.md). Ayrıca Git'e ihtiyacınız olacak.

Geçici bir Git deposu oluşturun, açıkça seçin ve yerel bir arama aracını keşfedip çağırmak için bir MCP istemcisi
kullanın. Bulut hesabı gerekmez.
Sabitlenmiş bağımlılığı yükledikten sonra alıştırma ağ erişimi gerektirmez.

## Geçici bir depo hazırlayın

Bu dizinden bir **yeni ve boş** klasör seçin. Bu örnekler, sisteminizin geçici dizini içinde
adlı bir klasör oluşturur `lookup-fixture` ve içine yalnızca birlikte verilen örneği kopyalar.
Bu yol zaten varsa başka bir yol seçin.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS veya Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

İstemci, seçilen dizinle birlikte `server.py` başlatılır, gerçek bir
`server/discover`aracı listeler `find_symbol`ve bunu `parse_config`için çağırır.
Sonuç, tanımının 1. satırda ve bir çağrının 6. satırda bulunduğunu gösterir; her ikisi de
`load_config`Geçici `example.py` üzerinde değişiklik yapmayı deneyin ve istemciyi yeniden çalıştırın.
İşiniz bittiğinde yalnızca oluşturduğunuz geçici klasörü kaldırın.

## Sınırları anlayın

- Bir klasör seçmek onu korumalı alana almaz. Sunucu süreci, onu başlatan kullanıcının işletim
  sistemi izinlerine sahiptir. Geçici bir klasör kullanın, herhangi bir sunucuyu çalıştırmadan önce
  inceleyin ve gerekirse işletim sistemi düzeyinde yalıtım uygulayın.
- Bu örnek yalnızca `example.py` okur; dizin veya önbellek oluşturmaz.
  Diğer yerel kod arama sunucuları dizinler veya önbellekler yazabilir. `git init`
  ise bir `.git` dizini yazar.
- Bu istemci bir modele bağlanmaz. Bir modele bağlı istemci, döndürülen
  kaynak satırlarını sağlayıcısına gönderebilir. Böyle bir entegrasyonu
  etkinleştirmeden önce verileri ve izinleri gözden geçirin; gizli bilgileri göndermeyin.
- Araç, Python sözdizimini dosyayı çalıştırmadan ayrıştırır. Doğrudan
  ad çağrılarını bildirir; eksiksiz veya doğrulanmış bir çağrı grafiği sunmaz: diğer adlar, yöntemler,
  dinamik çağrılar, içe aktarmalar ve çalışma zamanı davranışları ayrı analiz gerektirir.
  Fonksiyon dekoratörleri ve varsayılan değerlerdeki çağrılar, kapsayan
  fonksiyona veya böyle bir fonksiyon yoksa modül kapsamına atanır. En fazla 64 KiB okur
  ve sembolik bağlantıyla gösterilen `example.py`.

Şunu çalıştırın: [Ortak Module 03 Python testleri](../../../../tests/python/README.md)
keşfi, çağrıları ve hata işlemeyi sınamak için. Topluluk tarafından sunulan bir örnek olarak,
[Sem](https://github.com/Ataraxy-Labs/sem) açık kaynaklı bir kod arama sunucusudur
ve benzer fikirleri gerçek depolara uygular. Bu alıştırma için gerekli değildir ve
bu alıştırma tarafından onaylanmamaktadır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->