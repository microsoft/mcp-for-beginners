# Python'da Abonelikler

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

panodaki değişiklikleri dinlemek, her olayda verileri yeniden almak ve sunucu ... yaptıktan sonra toparlanmaktır
akışı kapatır. Önce [dersin genel görünümünü](../../README.md) okuyun.

## Ön koşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta, şununla etkinleştirin: `source .venv/bin/activate` yerine.
Tek sabitlenen bağımlılık MCP SDK 2.3.0'dır.

## Çalıştırın

```powershell
python -W error client.py
```

İstemci başlar `server.py` stdio üzerinden, tek bir abonelik yaşam döngüsünü baştan sona yürütür
ve bir JSON raporu yazdırır. Bunu şu çıktıyla karşılaştırın:
[beklenen çıktı](../../README.md#run-the-lab).

## Doğrulayın

```powershell
python -W error -m unittest -v test_subscriptions
```

14 testin başarılı olmasını bekleyin. Çoğu, doğrudan işlem içi bir sunucuya bağlanır.
Aktarım kaybı testi ise SDK'nın JSON-RPC dağıtıcısını bellek akışları üzerinden çalıştırır
sunucunun çıktısını tamamlanma sonucu olmadan kapatır ve yeni bir
Şunları denetler: `SubscriptionLost`, yeniden dinlemeyi, kaçırılan bir değişiklikten sonra yeni bir anlık görüntü alınmasını
, olayların yeniden oynatılmamasını ve yeni olayların iletilmesini.
Yeniden deneme testleri sunucuyu `recording_relay` üzerinden yönlendirip
`wire_recorder.py`ilk `add_task` yanıtı düşürür ve ... ile ve ... olmadan yeniden dener.
bir `operation_key`stdio istemcisini bir
alt süreç olarak, ... ile `--record`, ardından kaydedilen izi denetler.

## Bir kablo izi kaydedin

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Herhangi bir dilde yazılmış bir stdio sunucusunu kaydetmek için, kaydediciyi sunucunun
komutunun önüne yerleştirin: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Bkz. [dinleme akışını çağrı akışından ayırt edin](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->