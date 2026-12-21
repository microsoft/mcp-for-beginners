# Opsyonal na pagsasanay: lokal na paghahanap ng code gamit ang stdio

Tumutukoy ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang CPython **3.13.17** at **mcp==2.3.0**, gaya ng nasa
[setup ng Python client](../README.md). Kakailanganin mo rin ang Git.

Gumawa ng pansamantalang Git repository, tahasang piliin ito, at gumamit ng MCP
client para tumuklas at tumawag ng lokal na tool sa paghahanap. Hindi kailangan ng cloud account.
Pagkatapos i-install ang naka-pin na dependency, hindi na kailangan ng koneksyon sa network para sa pagsasanay.

## Maghanda ng pansamantalang repository

Mula sa direktoryong ito, pumili ng **bago at walang laman na** folder. Lumilikha ang mga halimbawang ito ng
folder na pinangalanang `lookup-fixture` sa loob ng pansamantalang direktoryo ng iyong system at kinokopya roon ang
naka-bundle na halimbawa lamang. Kung mayroon na ang path na iyon, pumili ng iba.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS o Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Inilulunsad ng client ang `server.py` gamit ang napiling direktoryo, nagpapadala ng aktuwal na
`server/discover`, naglilista ng `find_symbol`, at tinatawag ito para sa `parse_config`. Ang
resulta ay tumutukoy sa depinisyon nito sa linya 1 at sa isang pagtawag sa linya 6 sa loob ng
`load_config`. Subukang i-edit ang pansamantalang `example.py` at patakbuhin muli ang client.
Kapag tapos na, alisin lamang ang pansamantalang folder na ginawa mo.

## Unawain ang mga limitasyon

- Hindi nangangahulugang sandbox ang pagpili ng folder. Taglay ng proseso ng server ang mga pahintulot sa
  operating system ng user na naglunsad dito. Gumamit ng pansamantalang folder,
  siyasatin ang anumang server bago ito patakbuhin, at gumamit ng paghihiwalay sa antas ng OS kung kinakailangan.
- Ang fixture na ito ay nagbabasa lamang ng `example.py` at hindi gumagawa ng index o cache.
  Maaaring magsulat ng mga index o cache ang ibang lokal na server para sa paghahanap ng code. `git init`
  Ang mismong `.git` direktoryo ang isinusulat nito.
- Hindi kumokonekta ang client na ito sa isang modelo. Maaaring ipadala ng client na konektado sa modelo ang
  ibinalik na mga linya ng source sa provider nito. Suriin ang datos at mga pahintulot bago
  paganahin ang gayong integration; huwag magpadala ng mga lihim.
- Pinoproseso ng tool ang syntax ng Python nang hindi pinapatakbo ang file. Iniuulat nito ang mga direktang pagtawag sa
  pangalan, hindi ang kumpleto o beripikadong call graph: nangangailangan ng hiwalay na pagsusuri ang mga alias, method,
  dinamikong pagtawag, import, at gawi sa runtime.
  Iniuugnay ang mga pagtawag sa mga decorator at default ng function sa nakapaloob na
  function, o sa saklaw ng module kung walang ganoon. Nagbabasa ito ng hanggang 64 KiB
  at tinatanggihan ang naka-symlink na `example.py`.

Patakbuhin ang [pinagsasaluhang mga Python test para sa Module 03](../../../../tests/python/README.md)
upang subukan ang pagtuklas, mga pagtawag, at paghawak ng error. Bilang halimbawa mula sa komunidad,
[Sem](https://github.com/Ataraxy-Labs/sem) ay isang open-source na server para sa paghahanap ng code
na gumagamit ng mga kaugnay na ideya sa mga totoong repository. Hindi ito kailangan o
ineendorso ng pagsasanay na ito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->