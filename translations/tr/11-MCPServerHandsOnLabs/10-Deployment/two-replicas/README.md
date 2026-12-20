# Aynı çağrıyı iki gerçek çoğaltılmış örnekte çalıştırın

> Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu seçmeli ders, [lab 10, deployment strategies](../README.md)konusunu genişletir. Şimdi
iki MCP sunucusunu ayrı işletim sistemi süreçleri olarak başlatacak, önlerine
round-robin proxy koyacak ve ikisine ortak bir depolama alanı vereceksiniz. Ardından sunuculardan birini
bilerek çökertecek ve çağıran tarafın bunu fark etmediğini kontrol edeceksiniz.

Bunu iki görevli ve tek bir askılığın bulunduğu bir vestiyer gibi düşünün. Bilet numaranız
görevlinin hafızasında değil, askılıkta bulunur; bu nedenle görevli hangi kişi olursa olsun paltonuzu alabilir.
Görevli yine de biletin size ait olduğunu kontrol eder. Görevlilerden biri
mola verdiğinde diğeri aynı askılıktan hizmet vermeye devam eder.

Yerel kısım için 45–60 dakika ayırın. Azure kısmı isteğe bağlıdır.

## Öğrenecekleriniz

- 2026-07-28 tarihli bir sunucunun neden oturum benzeşimine ihtiyaç duymadığını ve bunun yerine ne kullanıldığını.
- Sunucu tarafından verilen bir tanıtıcının, onu oluşturan çağıran tarafa her çoğaltılmış
  örnekte nasıl bağlı kaldığını.
- Bir çoğaltılmış örnek işlemi tamamladıktan sonra ölürse güvenli biçimde nasıl yeniden deneneceğini: yeni bir JSON-RPC
  `id`isteği, aynı uygulama işlemi anahtarı ve yinelenen yan etki olmadan.
- W3C `traceparent` içindeki bir `_meta` izlerin farklı
  çoğaltılmış örneklerden birleştirilmesini nasıl sağlar.
- Soğuk ve sıcak gecikmeyi, çoğaltılmış örnek başına çağrıları ve depolama
  işlemlerini nasıl ölçüp, ardından sayıları maliyet *tahminine*.
- Uzun süreli bir `subscriptions/listen` akışın ve sunucusuz çalışma süresi sınırlarının neden
  farklı yönlere çektiğini.

## Ön koşullar

- Şunu tamamlayın: [durumsuz istekler ve açık tanıtıcılar](../../../03-GettingStarted/17-stateless-core/README.md).
  Bu laboratuvarda, süreç içindeki çoğaltılmış örnekleri gerçek süreçlere taşıyacaksınız.
- Şunu okuyun: [abonelikler ve değişiklik olayları](../../../03-GettingStarted/19-subscriptions/README.md)
  Bu laboratuvarın ilerleyen bölümlerindeki karşılaştırma tablosu için.
- CPython 3.13.17 (dersin hedef sürümüdür) ve `mcp==2.3.0`kayıtlı çalıştırmalar
  Windows'ta CPython 3.13.14 kullanmıştır.
- Yerel kısım için Docker, bulut hesabı, model API'si veya kimlik bilgisi gerekmez.

## Düzenek nasıl bir araya geliyor?

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Dosya | Görevi |
| --- | --- |
| `server.py` | Tek bir çoğaltılmış örnek. JSON yanıtları kullanan durumsuz Streamable HTTP. `MCPServer` araçları `create_basket`, `add_item`ve `view_basket`bir bearer token'ı bir asıl kimliğe eşler, `x-replica` ve `x-replica-pid` yanıt üst bilgilerini ekler ve `/healthz`. |
| `balancer.py` | Küçük bir round-robin ters proxy. Çağıran tarafı hiçbir zaman tek bir çoğaltılmış örneğe sabitlemez. Bağlanamazsa sonraki çoğaltılmış örneği dener. İstek gönderildikten sonra bir çoğaltılmış örnek ölürse `502` durumunu `x-upstream-error: after-send`ile döndürür; çünkü aracın işlemi tamamlayıp tamamlamadığını bilemez. |
| `fleet.py` | Her iki çoğaltılmış örneği ve yük dengeleyiciyi geçici loopback bağlantı noktalarında başlatır, `/healthz` için süre sınırlı bekler ve bir çoğaltılmış örneği sonlandırır ya da yeniden başlatır. |
| `client.py` | Senaryoyu çalıştırır, her isteğe hangi çoğaltılmış örneğin hizmet verdiğini kaydeder, güvenli biçimde yeniden dener ve ölçümleri yazdırır. |
| `cost_estimate.py` | Ölçülen sayıları etiketli bir maliyet tahminine dönüştürür. |
| `test_two_replicas.py` | Değişmezleri kanıtlayan yedi test. |
| `Dockerfile`, `../infra/` | İsteğe bağlı Azure Container Apps dağıtımı. Dersin yazarları tarafından çalıştırılmamıştır. |

Yük dengeleyici, istemci tarafında round-robin yerine ayrı bir süreçtir. İstemci
tarafındaki bir döngü çoğaltılmış örnekleri kendisi seçebilir; ancak o zaman istemciniz
çoğaltılmış örneklerden haberdar olur; oysa gerçek bir yük dengeleyici tam da bunu gizler. Proxy ile
istemci, Azure'da olacağı gibi tek bir URL görür.

## Çalıştırın

Depo kök dizininden:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS veya Linux'ta `python3` kullanarak `python` PATH'inizde değilse.

### Beklenen çıktı

Süreç kimlikleri, bağlantı noktaları, iz kimlikleri ve süreler her çalıştırmada farklı olur. Çoğaltılmış örneklerin
sırası `B`ile başlayabilir. Bu, kaydedilmiş bir çalıştırmadan alınmıştır:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Her `[A#9:502 -> B#10:200]` iz, çoğaltılmış örneği, JSON-RPC `id`isteğini ve
her denemedeki HTTP durumunu listeler. Sonlandırılan bir sürecin Windows çıkış kodu
`1`olur. Çıkış kodu `70` işlemi
tamamladıktan sonra bir çoğaltılmış örneği çökerten test kancasından gelir.

## Oturum benzeşimine neden gerek yok?

Spesifikasyon, MCP'yi durumsuz bir protokol olarak tanımlar. İçinde
[Durumsuzluk](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
sunucuların **SHOULD NOT** istemcinin aynı bağlantıyı veya
süreci yeniden kullanmasını gerektirmemesi ve istekler arasında devam eden durumun **MUST** her istekte istemcinin gönderdiği açık bir
tanımlayıcıyla belirtilmesi gerektiği söylenir. Streamable HTTP
[taşıması](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
protokol düzeyindeki oturumları kaldırdı; dolayısıyla yönlendirme için kullanılacak bir `Mcp-Session-Id` yoktur.

Böylece kodunuz için iki görev kalır:

1. **Durumu sürecin dışında tutun.** Her iki çoğaltılmış örnek de aynı SQLite dosyasını açar.
   Her araç çağrısı kendi kısa işlemini açar ve yazma işlemlerinde
   `BEGIN IMMEDIATE`kullanılır; böylece iki süreç hiçbir zaman yarım kalmış yazma işlemlerini iç içe geçirmez.
2. **Bir tanıtıcının her kullanımını yetkilendirin.** `create_basket` öngörülemez bir
   değer `basket_id`döndürür ve depo, tanıtıcının sahibi olan asıl kimliği kaydeder.
   bunu. `view_basket` ve `add_item` sepeti arar; *ile* başkasına ait bir sepet için
   olmayan bir sepetle aynı `Basket unavailable` yanıtı alır; böylece hata, bir tanıtıcının gerçekten
   var olduğunu doğrulamaz.
   olduğunu doğrulamaz.

Her iki görev de kodda ve veride bulunduğundan, Azure Container Apps'teki
[oturum benzeşimi](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
varsayılan ayarında kalır: `none`.

## Bir çoğaltılmış örneği yeniden başlatın ve durumu koruyun

`fleet.kill("A")` çoğaltılmış örnek A'nın sürecini sonlandırır. Yük dengeleyicinin bağlantı girişimi
başarısız olur; bu yüzden istek, depodan sepeti okuyan B'ye gönderilir.
`fleet.restart("A")` yeni bir süreç başlatır; bu sürecin yeni bir süreç kimliği ve yeni bir
bağlantı noktası olur ve yük dengeleyiciye yeni adres bildirilir. Ardından yeniden başlatılan A, oluşturulurken hiç görmediği bir
sepete hizmet verir. Ölçeği genişletmenin özelliği budur: hiçbir çoğaltılmış örnek
hiçbir şeye sahip olmaz.

## Yan etkiyi yinelemeden yeniden deneyin

Tehlikeli olan, işlemi tamamlayıp yanıt vermeden önce ölen bir çoğaltılmış örnektir.
Test kancası, `cheese` çağrısı için tam olarak bunu yapar:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

İki kural, yeniden denemeyi güvenli kılar:

- **Her deneme için yeni bir JSON-RPC `id` isteği.** Yanıt `id` yalnızca bir yanıtı
  isteğiyle eşleştirir. Spesifikasyon, bunun gönderenin hâlâ yanıt beklediği tüm isteklerden farklı olmasını gerektirir; ancak işin
  zaten gerçekleşip gerçekleşmediği konusunda bir şey söylemez. SDK, her deneme için yeni bir
  değer ayırır; bu nedenle `id` yinelenen istekleri algılamak için
  değerini `id` kullanmayın.
- **Aynı amaç için aynı işlem anahtarını kullanın.** `add_item` ve
  `create_basket` bir `operation_key`gerektirir. Depo, her anahtarı asıl kimlik başına; bağımsız değişkenlerin parmak izi ve sonuçla birlikte, değişiklikle aynı
  işlemde kaydeder. Aynı bağımsız değişkenlerle yapılan tekrar,
  saklanan sonucu
  ile `replayed: true`döndürür. Farklı *bağımsız değişkenlerle* yapılan tekrar ise
  ile reddedilir. `Operation key already used for a different request`.

`client.py` yalnızca salt okunur araçları veya işlem anahtarı içeren çağrıları yeniden dener.
Anahtarların ve sepetlerin süresi dolar; böylece deponun boyutu sınırlı kalır.

## Çoğaltılmış örnekler arasındaki izleri ilişkilendirin

Spesifikasyon, `traceparent`, `tracestate`ve `baggage` anahtarlarını
içinde [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context için ayırır. `client.py` tüm `cheese`
işlem boyunca tek bir iz kimliği, her deneme içinse yeni bir açıklık kimliği gönderir:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Yük dengeleyici ilettiği iz kimliğini günlüğe kaydeder; her çoğaltılmış örnek bir JSON
`tool_call` günlük satırını `trace_id`, `parent_span_id`, `jsonrpc_id`ve
`operation_key`ile yazar. Beklenen çıktıda, A çoğaltılmış örneği işlemi tamamlayan
denemeyi, B ise yeniden yürütmeyi aynı iz
`ba68082fee58d280957fa593d06a6a0d`altında günlüğe kaydetmiştir. Bu kimliği ararsanız her iki açıklığı da bulursunuz.
Hatalı biçimlendirilmiş bir `traceparent` yok sayılır ve çoğaltılmış örnek yeni bir iz başlatır.

Bu laboratuvar OpenTelemetry açıklıklarını dışa aktarmak yerine günlük satırları yazar; böylece
bunları bir toplayıcı olmadan okuyabilirsiniz. Alan adları, bir dışa aktarıcının
göndereceği alan adlarıyla uyumludur.

## Gecikmeyi, çağrıları ve depolama işlemlerini ölçün

Gecikme tablosunda her çoğaltılmış örnek süreci için bir satır bulunur; *süreç*, bu nedenle yeniden başlatılan bir çoğaltılmış örnek
yeni bir satır alır:

- **Başlangıç süresi (ms)**: sürecin başlatılmasından sağlıklı duruma gelmesine kadar geçen süre. `/healthz`.
- **Soğuk süre (ms)**: bu sürecin hizmet verdiği ilk MCP isteği.
- **Sıcak p50 (ms)**: geri kalan isteklerin medyanı.
- **İstekler** ve **depolama işlemleri**: istemci, her çoğaltılmış örneğin
  yönlendirme rotası ve günlük satırları tarafından sayılır. Testler, `/stats` üç sayımın
  birbiriyle uyuştuğunu denetler.

Bunlar tek bir makinede alınmış loopback ölçümleridir. Yorumlayıcı başlangıcı gibi süreyi nelerin etkilediğini gösterirler,
ancak bulut gecikmesini göstermezler. Testler zaman eşiklerini değil
değişmezleri denetler: her iki çoğaltılmış örnek de hizmet verdi ve durum korundu.

## Ölçtüklerinizden maliyeti tahmin edin

`cost_estimate.py` bir **tahmindir**, ve mühendislik uygulaması olarak etiketlenmiştir. Bu
bir fatura, fiyat listesi veya protokol gereksinimi değildir:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Ders, fiyatları sık değiştikleri ve bölgeye ve para birimine bağlı oldukları için içermez. Kopyalayın:
şunu `prices.example.json` şuraya `prices.json`kadar, birim
fiyatlarını bağlantı verilen Azure fiyatlandırma sayfalarından doldurun ve çalıştırın:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Tahminde, `infra/main.bicep`ile eşleşen vCPU ve bellek boyutları kullanılır. Tahmin
aylık ücretsiz kullanım hakkını düşmez; çünkü bu hak aboneliğinizdeki tüm
uygulamalar arasında ortaktır. Doğrusal ölçeklendirme, yoğun bir uygulamanın işlem gücü maliyetini olduğundan fazla gösterir ve
boşta `minReplicas` olan çoğaltılmış örnekleri çalışır durumda tuttuğunda düşük gösterir; bu nedenle dağıtım yaparsanız
gerçek değerlerle karşılaştırın.

## Uzun süreli akışlar ve barındırma sınırları

Kısa araç çağrıları neredeyse her barındırma ortamına uygundur. Bir `subscriptions/listen` akış ise
farklıdır: yanıtı açık kalan tek bir istektir.

| Soru | `subscriptions/listen` (Protokol) | Azure Container Apps | Azure Functions, HTTP tetikleyicisi |
| --- | --- | --- | --- |
| Tek bir istek ne kadar sürebilir? | Protokol düzeyinde bir üst sınır yoktur. İstemci isteği iptal edene, sunucu akışı bitirene veya taşıma bağlantısı kapanana kadar akış açık kalır. | Giriş [istek zaman aşımı 240 saniyedir](https://learn.microsoft.com/azure/container-apps/ingress-overview). Ücretlendirilen özel bir iş yükü profilinde çalışan Premium giriş, [4–30 dakikalık boşta istek zaman aşımı](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) ((varsayılan 4 dakika) ekler.). | HTTP tetikleyicili bir işlevin şu süre içinde yanıt vermesi gerekir: [230 saniye](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) tüm planlarda. Bu sürenin sonunda çağıran taraf `502` yanıtını alırken işlev çalışmaya devam eder. |
| Ayrı yürütme sınırı | Yok. | Giriş sınırının ötesinde istek başına sınır yoktur. Çoğaltılmış örnekler ölçekleri küçültülene kadar çalışır. | İşlev zaman aşımı: Consumption için varsayılan 5 dakika, en fazla 10 dakika. Flex Consumption, Premium ve Dedicated için varsayılan 30 dakika. |
| Akış beklenmedik biçimde sona erdiğinde ne olur? | Taşıma bağlantısı [tamamlanma sonucu olmadan kapanır](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). İstemci yeniden bağlanabilir, `subscriptions/listen` isteğini yeniden göndermeli ve güncel durumu almalıdır; çünkü kaçırılan bildirimler yeniden oynatılmaz. | Aynı protokol kuralları geçerlidir. Ölçeğin küçültülmesi veya yeni bir sürüm de açık akışları sonlandırabilir. | Aynı protokol kuralları geçerlidir; bu durum çok daha sık yaşanır. |
| Bu laboratuvara uygunluk | Kullanılmıyor. Bu laboratuvardaki araçlar kısa çağrılardır. | Kısa çağrılar için uygundur. Uzun akışlar, yeniden bağlanıp verileri yeniden alabilen bir istemci gerektirir. | Kısa çağrılar uygundur. Uzun süreli dinleme akışı HTTP sınırına uymaz. |

Barındırma sınırları platformla ilgili gerçeklerdir. Sık yeniden bağlantıları kabul edip etmemek
bir mühendislik uygulamasıdır, protokol gereksinimi değildir. 240 saniyelik
Container Apps sınırının olay göndermeyi sürdüren bir akışı kesip kesmediği burada
doğrulanmamıştır. Buna güvenmeden önce kendi dağıtımınızda test edin.

## İsteğe bağlı: Azure Container Apps'e bütçeyi gözeterek dağıtım yapın

> [!IMPORTANT]
> **DOĞRULANMAMIŞ dağıtım.** Dersin yazarları bunu derleyip lint denetiminden geçirdi:
> `infra/main.bicep` Bicep CLI 0.49.2 ile; ancak görüntüyü oluşturmadılar veya
> dağıtın. Adımlar ücretlendirilebilir kaynaklar oluşturur: bir Basic
> konteyner kayıt defteri, bir depolama hesabı, bir Log Analytics çalışma alanı ve bir
> konteyner uygulaması. Bütçe uyarılar gönderir ancak harcamayı durdurmaz ve maliyet
> verileri 8–24 saat gecikebilir. İşiniz bittiğinde tüm kaynakları kaldırın.

`infra/main.bicep` dağıtımı küçük tutar:

- `minReplicas: 0` varsayılan olarak, böylece uygulama [sıfıra ölçeklenir](https://learn.microsoft.com/azure/container-apps/scale-app)
  ve boşta kullanım ücreti alınmaz.
- `maxReplicas: 2`, şablonun izin verdiği en yüksek değer.
- Oturum yakınlığı `none`, tek revizyon modu ve her replika için 0.25 vCPU ile 0.5 GiB
  bellek.
- Log Analytics için günlük alım sınırı ve 30 günlük saklama süresi.
- Gerçek maliyetin %50 ve %90'ında, tahmini maliyetin %100'ünde uyarı veren aylık bir bütçe.
  tahmini maliyet.
- Yönetilen kimlikle çekilen görüntü ve gizli dizi olarak aktarılan rastgele bearer token'lar. Sunucu, herkese açık örnek
  token'larıyla loopback dışından başlatılmayı reddeder.
  token'lar.

> [!WARNING]
> Şablon, SQLite dosyasını bir Azure Files paylaşımından bağlar. Bu,
> alıştırmayı tek bir hareketli parçayla sınırlar; ancak bir ağ dosya sisteminde SQLite kullanımı
> yalnızca düşük eşzamanlılıkta güvenlidir; ayrıntılar için
> [SQLite'ın kendi kılavuzuna](https://www.sqlite.org/useovernet.html)bakın. Gerçek
> trafik için aynı depo sözleşmesini yönetilen bir veritabanına yerleştirin.

PowerShell 7 ve Azure CLI ile dağıtın. `az acr build` görüntüyü
Azure'da derler, bu nedenle Docker'a ihtiyacınız yoktur:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Betik MCP URL'sini yazdırır ve `TWO_REPLICAS_TOKEN` ile
`TWO_REPLICAS_BOB_TOKEN` bunları yazdırmadan PowerShell oturumunuzda ayarlar.

İki sıcak replikayı ölçmek için ölçüm süresince taban sayısını artırın:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Soğuk başlangıcı ölçmek için uygulamanın sıfıra ölçeklenmesini bekleyin. Ölçek küçültme
bir bekleme süresinden sonra gerçekleşir; bu yüzden
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ile kontrol edin. Ardından istemciyi yeniden çalıştırın. İlk isteği, replikayı başlatma süresini de içerir.

Replika adları `CONTAINER_APP_REPLICA_NAME` ortam değişkeninden gelir.
Depo işlemleri ve iz ilişkilendirmesi
[Log Analytics'teki konsol günlüklerinden gelir](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Gerçek maliyeti Azure portalında ölçün: **Maliyet Yönetimi** > **Maliyet
analizi'ni açın**, kapsamı kaynak grubunuz olarak ayarlayın, şu ölçüte göre gruplandırın: **Sayaç**, ve
günlük ayrıntı düzeyini kullanın. Bunu `cost_estimate.py` çıktınızla karşılaştırın ve
varsayımlarınızı ayarlayın. Verilerin gelmesi için bir gün bekleyin.

Tüm kaynakları kaldırın:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

İkinci komut, silme tamamlandığında `false` değerini yazdırır.

## Doğrulama

Testleri şu konumdan çalıştırın: `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Beklenen sonuç: `7 passed`. Her test kendi replika çiftini başlatır; bu nedenle
test paketi bir iki dakika sürer. Gecikme tablosunu görmek için `-s` ekleyin.

| Ölçüt | Test |
| --- | --- |
| Çağrılar iki işlem arasında sırayla geçiş yapar ve bir replikadaki tanıtıcı, oturum başlığı olmadan diğerinde çalışır | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Diğer bir sorumlu her iki replikada da reddedilir ve belirteci olmayan bir istek `401` | `test_other_principal_is_denied_on_either_replica` |
| Tanıtıcıyı oluşturan replika sonlandırılır, diğerinde çalışmaya devam edilir, replika yeniden başlatılır ve aynı durum her ikisinde de okunur; bob yine reddedilir | `test_recycling_a_replica_preserves_authorized_state` |
| Commit işleminden sonraki çökme, yeni bir JSON-RPC ile yeniden denenir `id` ve aynı işlem anahtarı kullanılır; yinelenen öğe oluşmaz. Anahtarın farklı bağımsız değişkenlerle yeniden kullanılması reddedilir | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Tek bir iz kimliği, yük dengeleyiciyi ve her iki replikayı birbirine bağlar; hatalı biçimlendirilmiş bir `traceparent` yeni bir iz başlatır | `test_traceparent_correlates_spans_across_replicas` |
| Soğuk ve sıcak gecikme, replika başına istek sayısı ve depo işlemleri ölçülür, üç farklı şekilde sayılır ve etiketli bir tahmine aktarılır | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Loopback dışına bağlanan bir replika, herkese açık örnek token'larını reddeder | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Kendinizi sınayın:

- Yük dengeleyici neden bir bağlantı hatasında yük devretme yapabilir, ancak isteği
  gönderdikten sonra bunu yapamaz?
- Yeniden deneme işlem anahtarını yeniden kullanıp öğeyi değiştirirse ne
  ters gider?
- Tablodaki hangi sayılar Azure'da değişir, hangileri
  aynı kalır?

## Kaynakların kökeni

Belirtim (2026-07-28):

- [Durumsuzluk](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ve [`_meta` iz bağlamı](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Akış yapılabilir HTTP aktarımı](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonelikler ve iptal](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([sürümü](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, ve `streamable_http_app()` ile
  `stateless_http=True` ve `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` istemcinin bilgisini taşır `_meta`, buna
  `traceparent`: `src/mcp/server/mcpserver/context.py` ve
  `src/mcp/server/context.py`.
- yeni bir JSON-RPC `id` her istek için: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Bir `502` yük dengeleyiciden `MCPError` koduyla birlikte iletilir `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn'deki Azure belgeleri:

- [Gelen trafik genel bakışı](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [oturum yakınlığı](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ve [ortamın gelen trafik ayarları](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Ölçeklendirme kuralları ve replika sınırları](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sağlık araştırmaları](https://learn.microsoft.com/azure/container-apps/health-probes),
  ve [Azure Files depolama bağlamaları](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Faturalandırma ve ücretsiz kullanım hakkı](https://learn.microsoft.com/azure/container-apps/billing)
  ve [yerleşik ortam değişkenleri](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions zaman aşımı süreleri](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ve [HTTP tetikleyici sınırları](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Bütçe oluşturma](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ve [Log Analytics günlük sınırı](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Fiyatlar: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ve
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kurs yazarları şu dosyayı derledi ve lint denetiminden geçirdi: `infra/main.bicep` (Bicep CLI 0.49.2,
uyarı yok) ve ayrıştırma `infra/deploy.ps1` hatasız tamamlandı. Doğrulanmayanlar: şablonun
dağıtılması, görüntünün derlenmesi, dağıtım betiğinin çalıştırılması,
Azure Files üzerinde SQLite kilitlemesi, bütçenin silinmesi, KQL sorguları, gerçek maliyet
ve Container Apps ya da Functions'ın uzun bir `subscriptions/listen`
akışı nasıl işlediği.

## Sırada ne var?

Şuraya dönün: [10. laboratuvar, dağıtım stratejileri](../README.md)ya da
[üretim ortamı kalıpları için durumsuz bir MCP uygulamasını ölçeklendirme](../../../05-AdvancedTopics/mcp-scaling/README.md)
başlıklı yazıyı okuyun.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->