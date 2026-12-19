# Tengeneza utafutaji wa wakati halisi unaozingatia muktadha

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17** na `mcp` **2.3.0**. Tafuta `httpx` toleo katika
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Dakika 60–120 zinazokadiriwa**, bila kujumuisha usanidi, upakuaji,
na utoaji wa huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na [somo la utafutaji kwenye wavuti](../web-search-mcp/README.md). Utafutaji wa moja kwa moja unahitaji
akaunti ya SerpAPI; majaribio yake ya kuiga hayahitaji.
Upangaji wa kisemantiki hulinganisha maana; upangaji mseto huchanganya ishara za kisemantiki na
za maneno muhimu.
Ughushi wa ombi la upande wa seva (SSRF) husababisha seva kuleta
lengwa la mtandao lisilokusudiwa.

## Malengo ya kujifunza

- Unganisha mtoa huduma wa utafutaji kupitia zana za sasa za MCP.
- Tofautisha muda wa swali, muda wa uchapishaji, ucheleweshaji wa uorodheshaji na mamlaka ya chanzo.
- Unda utafutaji wa hatua kwa hatua unaozingatia muktadha, ukiwa na vigezo vilivyo wazi.
- Tathmini muda wa kusubiri, ufunikaji, asili ya taarifa, gharama na ustahimilivu dhidi ya udungaji.

## Endesha mfano

Tumia [seva ya utafutaji wa wavuti](../../../../05-AdvancedTopics/web-search-mcp/server.py) na
[mteja](../../../../05-AdvancedTopics/web-search-mcp/client.py) badala yake. Huhifadhi uwezo wa kupata taarifa za jumla, habari,
bidhaa na ushahidi wa majibu kupitia SerpAPI huku zikitumia mbinu za kisasa za
ugunduzi na SDK rasmi ya MCP.

Fuata [maelekezo ya usanidi wa utafutaji](../web-search-mcp/README.md) ili kutoa ufunguo wa mtoa huduma
bila kuuweka kwenye hifadhi ya msimbo. Kutoka `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Mwenyeji huzindua seva yake ya stdio. Haiiti `initialize()` au
kujifanya kuwa kipindi cha itifaki ya MCP huhifadhi muktadha wa utafiti wa mtumiaji.

## Mtiririko wa uchakataji wa utafutaji

Anza na swali la mtumiaji na vikwazo vilivyo wazi, kama vile mada, kipindi cha
tarehe na aina zinazokubalika za vyanzo. Ita zana inayofaa ya utafutaji iliyo kwenye orodha ya zinazoruhusiwa,
kagua ushahidi uliorejeshwa, na utoe swali lililoboreshwa tu ikiwa
seti ya kwanza ya matokeo inaacha pengo mahususi.

Weka rekodi ya swali, muda wa kupata taarifa, URL ya chanzo, tarehe ya uchapishaji ikiwa inapatikana,
na dai linaloungwa mkono na kila chanzo. Mpangilio wa matokeo ya utafutaji hauthibitishi
kuwa taarifa ni mpya au sahihi. Tarehe zisizopatikana zibaki hazijulikani, badala ya
kubadilishwa na muhuri wa muda wa kupata taarifa. Kisanduku cha majibu cha mtoa huduma ni ushahidi,
si jibu la mwisho lililothibitishwa kwa kujitegemea.

Kwa hali ya utafiti inayohusisha miito mingi, tumia hoja zilizo wazi au
[kitambulisho kilichoidhinishwa](../mcp-root-contexts/README.md). Hifadhi mapendeleo tu
kwa idhini na muda wa kuhifadhi unaofaa; MCP yenyewe haijifunzi kutoka kwa
mtumiaji wala kudumisha wasifu.

## Utendaji na utafutaji shirikishi

Weka kikomo kwa urefu wa swali, idadi ya matokeo, muda wa kusubiri wa ombi na jumla ya idadi ya
awamu za kuboresha. Tumia tena muunganisho wa mtoa huduma na onyesha hitilafu za kiwango cha matumizi
badala ya kubadilisha data kimyakimya kwa data ya zamani. Ukiongeza akiba, jumuisha
vigezo vya swali, sera ya uchangamfu wa data na idhini ya mpigaji katika ufunguo wake.

Utafutaji shirikishi unahitaji kusawazisha matokeo na kuondoa nakala rudufu kwa kutumia chanzo sanifu,
si kuunganisha tu viwango vya watoa huduma. Hifadhi utambulisho wa mtoa huduma na
mihuri ya muda. Mtoa huduma aliyechelewa au aliyeshindwa aripotiwe kama ufunikaji unaokosekana;
usimbadilishe kwa ushahidi uliobuniwa.

Tathmini upangaji wa kisemantiki au mseto kwa kutumia maswali yaliyo na lebo, yakiwemo
mifano hasi inayofanana kwa karibu. Linganisha ukumbukaji, usahihi wa marejeo, uchangamfu wa data, muda wa kusubiri,
na gharama. Jaribu mtiririko wa hatua nyingi dhidi ya seti ileile isiyobadilika ya data ili awamu
ya ziada ya utafutaji ithibitishe ugumu wake.

## Mpaka wa uaminifu

Chukulia vijisehemu na kurasa zilizounganishwa kama maudhui yasiyoaminika, ikiwemo maagizo
yanayomwomba wakala apuuze sera. Seva ya utafutaji huuliza tu
mwisho usiobadilika wa mtoa huduma; haileti URL za matokeo kiholela. Ukiongeza kichota kurasa,
tekeleza sera za ukubwa, aina ya MIME, uelekezaji upya, DNS na lengwa la mtandao
ili kuzuia SSRF.

Usiwahi kuweka kwenye kumbukumbu ufunguo wa mtoa huduma, URL kamili ya ombi iliyo na kitambulisho cha siri, au
hitilafu ghafi ya mtoa huduma. Usitume nyaraka za faragha za mtumiaji kwa mtoa huduma wa utafutaji
bila idhini iliyo wazi.

## Zoezi na ushahidi

```powershell
python -m pytest tests\test_search.py -q
```

Majaribio ya mtoa huduma wa kuiga hujaribu kila zana ya utafutaji kupitia mteja halisi wa MCP,
ikiwemo vikomo, majibu yenye hitilafu, muda wa kusubiri, vikomo vya kiwango cha matumizi na
ufichaji wa taarifa nyeti. Majaribio hayathibitishi matokeo ya moja kwa moja ya SerpAPI au
ubora wa upangaji na uchangamfu wa data katika hali halisi. Tathmini mambo hayo kwa kutumia vitambulisho vya ufikiaji na seti ya tathmini.

Ongeza kichujio cha tarehe kilichojaribiwa, fanya uchunguzi wa hatua mbili na urejelee vyanzo viwili
vinavyojitegemea. Eleza ni madai gani ambayo bado hayana uhakika hata baada ya
mwito wa zana kufanikiwa.

## Kagua na fanya muhtasari

Je, muhuri wa muda wa kupata taarifa unaweza kuchukua nafasi ya tarehe ya uchapishaji isiyopatikana? Hapana. Rekodi
tarehe ya uchapishaji kuwa haijulikani na hifadhi URL ya chanzo. Majaribio ya kuiga
hujaribu mpaka wa utafutaji wa MCP, si uchangamfu wa matokeo ya moja kwa moja.

## Kinachofuata

**Iliyotangulia:** [utiririshaji wa wakati halisi](../mcp-realtimestreaming/README.md) ·
**Inayofuata:** [ujumuishaji wa wakala wa Foundry](../mcp-foundry-agent-integration/README.md).
Ili kukumbusha kuhusu uidhinishaji, pitia tena [Hatua ya 3: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->