# JavaScript ve TypeScript protokol kontrolleri

Bu ders [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Öğrenecekleriniz

Bu isteğe bağlı, orta düzey başvuru kaynağını şu dersle birlikte kullanın:
[Test etme ve hata ayıklama](../../08-testing/README.md).
Kurulum hariç, bu süre o dersin 45–90 dakikalık tahminine dahildir.
Örnek testleri çalıştıracak, ardından sunucuların doğru yanıt verip vermediğini kontrol edeceksiniz
gerçek bir MCP istemcisine.

## Önkoşullar

Şu dersi tamamlayın: [TypeScript ile ilk sunucu](../../01-first-server/solution/typescript/README.md).
Araçları, kaynakları ve istemleri tazelemek için şuraya bakın:
[Temel kavramlar](../../../01-CoreConcepts/README.md).
Node.js 26.14.0 LTS ve npm kullanın. Aşağıdaki komutlar Bash kullanır (Git Bash'i
Windows'ta) depo kök dizininden. Kimlik doğrulama örnekleriyle çalışmadan önce [Modül 02'yi](../../../02-Security/README.md)
okuyun. Testler gerçek kimlik bilgilerine ihtiyaç duymaz.

## Kontroller nasıl çalışır

Her örneğin kendi bağımlılıkları vardır. Paylaşılan çalıştırıcı SDK 2.4.0'ı içe aktarır
başka bir kopya kurmak yerine first-server örneğinden. Node
adaptörü 2.1.2'dir; MCP Apps uzantısını kullanan örnekler 2.0.4 sürümünü sabitler.

## Adım 1: Yükleme ve derleme

Derlemeden önce her kilit dosyasındaki tam paketleri yükleyin. Üst dizindeki
[MCP Apps](../../15-mcp-apps/README.md) başlatıcısı da derlenir, `my-app` bu nedenle ikisinin de
önce paketlere ihtiyacı vardır. Bu bloğu Bash'te çalıştırın:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Adım 2: Örnekleri tek tek test edin

Örneklerin kendi testlerini depo kök dizininden çalıştırın:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Adım 3: Sunucuları birlikte test edin

Paylaşılan protokol paketini depo kök dizininden bir kez çalıştırın:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Node'un son test özetinde sıfır hata olduğuna bakın. Çalıştırıcı
eksik bir SDK paketi veya `build/index.js`bildirirse, hatanın adını verdiği
örneği kontrol edin. 3. adımı yeniden çalıştırmadan önce 1. adımdaki her iki döngüyü de tamamlayın.

Çalıştırıcı, standart girdi ve çıktı kullanan dokuz sunucuyu başlatır (stdio),
üç HTTP hedefini ve MCP Apps için bir test ana makinesini. İstemcileri
`2026-07-28` eski bir sürüme geri dönmeden bu revizyonu kullanır. Özellikleri keşfeder,
araçları listeler ve çağırır; kaynakları, şablonları ve istemleri
kullanılabiliyorsa okur. Diğer kontroller mesajları doğrudan inceler: örneğin,
desteklenmeyen bir sürüm şunu döndürür: `-32022` ve eksik bir kaynak şunu döndürür: `-32602`.

Aynı paket gerçek bağımsız
`02-client/client_example_typescript.ts`uygulamayı çevirip çalıştırır; ayrıca derlenmiş temel
istemciyi de çalıştırır.

HTTP kontrolleri yönlendirme başlıklarını, yerel Host ve Origin kontrollerini,
kimlik doğrulama hatalarını ve
[Basit kimlik doğrulama](../../11-simple-auth/README.md):
kapsamını, kullanıcıyı, vereni, hedef kitleyi ve sona erme süresini kapsar. Ayrıca
protokol oturum başlıklarının bulunmadığını kontrol eder ve bağımsız bir
GET akışının olmadığını doğrular.
JWT alıştırması, bağlantı durumunu değil, açıkça sağlanan dosya adlarını kullanır.
Bağımsız JWT laboratuvarı bir token imzalama alıştırmasıdır, MCP sunucusu değildir.

Model istemcisi testleri, gerçek MCP sunucusunu çalıştırırken sağlayıcıyı simüle eder.
Bulut kimlik bilgileri, dağıtım veya ücretli hizmetler gerekmez.
Tarayıcıda görüntüleme, canlı sağlayıcı çağrıları, harici düzenleyici tümleştirmeleri ve
kapsayıcı/bulut dağıtımı ayrı doğrulama gerektirir.

## Inspector

Inspector 2.18.0'ı şu sürümle kullanın: `--protocol-era modern`Bir kayıt defteri bu sürüm için 404 döndürürse,
resmî sürümü
[daha eski bir paketi ikame etmek yerine](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
derleyin. SDK testleri Inspector çalıştırması değildir.

Inspector görüntülediği çıktıyı basitleştirir. Paylaşılan testler ayrıca
özgün protokol mesajlarındaki alanları kontrol eder.

## Anladığınızı kontrol edin

Başarılı bir model istemcisi testi, canlı sağlayıcınızın yapılandırıldığı anlamına mı gelir?
Hayır. Model yanıtı simüle edilir; istemci yine gerçek bir yerel
MCP sunucusunu çağırır.

## Özet ve sonraki adım

Odaklı testler tek tek örnekleri kontrol eder. Paylaşılan paket, istemcilerin ve sunucuların değiş tokuş ettiği
mesajları kontrol eder. Şuraya dönün:
[Test etme ve hata ayıklama](../../08-testing/README.md) kendi testinizi planlamak için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->