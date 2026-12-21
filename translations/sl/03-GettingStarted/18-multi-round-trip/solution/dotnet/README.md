# Vhod z večkratnim krožnim potovanjem z .NET

Ta lekcija je namenjena [specifikacija MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite se `InputRequiredException`, časovno omejenega zaščitenega stanja in obravnavalnika SDK
za pridobivanje podatkov, ki uporabnika prosi za resnično odločitev. Preberite
[meje identitete in ponovnega predvajanja](../../README.md#protect-continuation-state).

## Predpogoji in nastavitev

Za standardni izvajalnik testov uporabljajte .NET SDK 10.0.404 in Python 3.13.17.
V tem imeniku:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` in `ModelContextProtocol.AspNetCore` sta zaklenjena na različico
2.4.1, s ciljem `net10.0`. Najnižja podprta različica SDK-ja je 2.0.0; ta vzorec uporablja
novejšo ciljno različico repozitorija. Pri prevajanju se opozorila obravnavajo kot napake.

## Zaženite

```powershell
dotnet run --no-build -- --client
```

Pričakujte `input_required: original request has ended`. Vnesite `brief` ob pozivu, nato pričakujte
. Ponovite z `complete: brief note about MCP`ali `decline`
; pričakujte, da opombe ne bo. SDK odmeva stanje in ponovi poskus šele, ko `cancel`obravnavalnik vrne uporabnikovo odločitev.
obravnavalnik vrne uporabnikovo odločitev.

Za HTTP pustite ta strežnik zagnan:

```powershell
dotnet run --no-build -- --http
```

V drugem terminalu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interakcija je enaka. Strežnik ustavite s Ctrl+C.

## Preverjanje

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Pričakujte pet uspešno opravljenih testov in `preview_note` orodje. Testi zaženejo in ustavijo
lastne strežnike. Inspector preverja odkrivanje; odjemalski testi SDK-ja preverjajo
celoten krožni tok. Oglejte si [izvorno kodo API-ja in dokazila](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->