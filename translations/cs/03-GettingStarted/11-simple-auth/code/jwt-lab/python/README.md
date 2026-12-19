# Podepsané claimy JWT

Tato lekce se vztahuje ke [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Podepište a ověřte lokální výukový token, aniž byste spouštěli server MCP.

## Co se naučíte

Rozpoznat běžné claimy JWT a vysvětlit, co ověřuje podpis.

## Předpoklady

Použijte CPython **3.13.17** a **PyJWT[crypto]==2.15.1**.
Ukázky MCP v okolí používají **mcp==2.3.0**; tato předběžná laboratorní úloha však
neslouží jako koncový bod MCP.

## Nastavení a spuštění

V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

V systému macOS nebo Linux aktivujte prostředí pomocí `source .venv/bin/activate`.
Program vygeneruje dočasný klíč RSA, podepíše pětiminutový JWT pomocí RS256
a před výpisem claimů ověří podpis, vydavatele, cílovou skupinu a dobu platnosti.
Klíč ani token se neukládají na disk.

Výstupem je slovník Pythonu obsahující `iss` (vydavatele), `aud` (zamýšlené
publikum), `sub` (subjekt), `client_id`, `scope`, `iat` (čas vydání), a
`exp` (doba platnosti). Časy se při každém spuštění mění.

## Co se naučíte

JSON Web Tokeny (JWT) obsahují claimy: tvrzení, například kdo token vydal a
komu je určen. RS256 je algoritmus podpisu, který používá soukromý klíč
k podepisování a veřejný klíč k ověřování. JWKS je zveřejněná sada veřejných klíčů, kterou
ověřovatel může použít ke kontrole podpisů.

Podepisování JWT dokládá integritu, nikoli přihlášení OAuth ani autorizační
server. Vygenerovaný klíč v ukázce slouží pouze k výuce; nepoužívejte tuto laboratorní úlohu
k vytváření tokenů pro chráněný server.
Místo toho [základní server MCP](../../basic/python/README.md) důvěřuje
JWKS externího vydavatele a vyžaduje přístupový token vázaný na prostředek.

Spusťte [sdílené testy Pythonu](../../../../tests/python/README.md) z
kořene repozitáře pro laboratorní úlohu a případy selhání skutečného HTTP ověřovače.
Interaktivní přihlášení a PKCE nejsou v této laboratorní úloze implementovány.

Odkaz: [Použití PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Řešení problémů

Pokud Python nedokáže importovat `jwt` nebo `cryptography`, aktivujte virtuální prostředí
a znovu spusťte `python -m pip install -r requirements.txt` z tohoto adresáře.

## Ověřte, že jste porozuměli

Implementuje podepsání JWT přihlášení OAuth? Ne. Podepisování dokládá integritu;
přihlášení a autorizace vyžadují další mechanismy.

## Shrnutí

Podpis JWT chrání claimy před nezjištěnými změnami; neimplementuje
přihlášení.

## Co dál

Pokračujte se [základním serverem MCP](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->