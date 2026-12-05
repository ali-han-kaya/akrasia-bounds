# Künye Doğrulama Kaydı — 5 Ağustos 2026

**Sonuç: el yazmasının kaynakçasında hata yok. 32 künyenin 32'si doğru.**
Bu iş bitti. Akrasia'da kalan tek engel OSF DOI.

Doğrulanan dosya: `eleştiri sonrası/Manuscript_Akrasia_Bounds.md` (+ `.tex`)

---

## Yöntem — hangi iddia nasıl doğrulandı

**Y1 — DOI ile bağımsız kayıt çekme (25 künye).**
Her DOI için OpenAlex API'sinden tek tek kayıt çekildi
(`api.openalex.org/works/doi:<DOI>`). OpenAlex künyeyi CrossRef'ten alır —
yani yayıncının kendi beyanı. Karşılaştırılan alanlar: **başlık, yıl, cilt,
sayı, ilk sayfa, son sayfa.** Başlık uyuşmuyorsa DOI yanlıştır ve hemen
görünür.

**Y2 — Yayıncı/repository sayfasından arama (7 künye).**
DOI'si olmayan kitap ve bölümler için web araması: yayınevi, yıl, sayfa
aralığı. Kaynaklar aşağıda tek tek yazılı.

**Ne yapılmadı:** Yazar adlarının açılımı ve sırası yalnızca başlık eşleşmesi
üzerinden dolaylı doğrulandı, alan alan karşılaştırılmadı. Başlık + cilt +
sayı + sayfa dördü birden tutuyorsa yanlış makale olma ihtimali yok denecek
kadar düşük; ama bunu "yazar listesi tek tek denetlendi" diye okuma.

---

## Y1 — DOI ile doğrulananlar (25/25 doğru)

| Künye | El yazması | Bağımsız kayıt | Sonuç |
|---|---|---|---|
| Ainslie 1975 | Psych Bull 82(4) 463–496 | aynı | ✅ |
| Andreoni & Sprenger 2012 | AER 102(7) 3333–3356 | aynı | ✅ |
| Blavatskyy 2008 | JME 44(11) 1049–1056 | aynı | ✅ |
| Bogacz+ 2006 | Psych Rev 113(4) 700–765 | aynı | ✅ |
| Debreu 1958 | Econometrica 26(3) 440–444 | 26(3) 440–[?] | ✅ ¹ |
| Drugowitsch+ 2016 | Neuron 92(6) 1398–1411 | aynı | ✅ |
| Findling+ 2019 | Nat Neurosci 22(12) 2066–2077 | aynı | ✅ |
| Frederick+ 2002 | JEL 40(2) 351–401 | aynı | ✅ |
| Green & Myerson 2004 | Psych Bull 130(5) 769–792 | aynı | ✅ |
| Green, Myerson & Ostaszewski 1999 | JEP:LMC 25(2) 418–427 | aynı | ✅ |
| Kable & Glimcher 2007 | Nat Neurosci 10(12) 1625–1633 | aynı | ✅ |
| Kriegeskorte+ 2009 | Nat Neurosci 12(5) 535–540 | aynı | ✅ |
| Laibson 1997 | QJE 112(2) 443–477 | 443–477 / 443–478 | ✅ ² |
| McClure+ 2004 | Science 306(5695) 503–507 | aynı | ✅ |
| Myung 2003 | JMP 47(1) 90–100 | aynı | ✅ |
| Myung & Pitt 2009 | Psych Rev 116(3) 499–518 | aynı | ✅ |
| Navarro 2019 | CBB 2(1) 28–34 | 2(1) 28–34, yıl 2018/2019 | ✅ ³ |
| O'Donoghue & Rabin 1999 | AER 89(1) 103–124 | aynı | ✅ |
| Pitt & Myung 2002 | TICS 6(10) 421–425 | aynı | ✅ |
| Ratcliff 1978 | Psych Rev 85(2) 59–108 | aynı | ✅ |
| Roberts & Pashler 2000 | Psych Rev 107(2) 358–367 | aynı | ✅ |
| Self & Liang 1987 | JASA 82(398) 605–610 | aynı | ✅ |
| Thurstone 1927 | Psych Rev 34(4) 273–286 | aynı | ✅ |
| Vul+ 2009 | PPS 4(3) 274–290 | aynı | ✅ |
| Wilson & Collins 2019 | eLife 8, e49547 | cilt 8, makale no | ✅ ⁴ |

**¹ Debreu.** OpenAlex son sayfayı boş bırakıyor (JSTOR kayıtlarında sık).
Yaygın künye 440–444. **Eksik veri, hata değil** — el yazmasını değiştirme.

**² Laibson.** Kaynaklar ikiye bölünüyor: Harvard DASH ve SciRP **443–477**,
RePEc (OUP metadata) **443–478**. El yazmasındaki 443–477 baskın kullanım.
**Değiştirme.** Hakem bunu hata saymaz.

**³ Navarro.** OpenAlex 2018 diyor (online-first, 20 Eylül 2018), basılı sayı
2019. Navarro'nun kendi yayın listesi 2019 kullanıyor. **El yazması doğru.**

**⁴ Wilson & Collins.** eLife sayfa numarası kullanmaz, makale numarası
(e49547) kullanır. El yazmasındaki biçim doğru.

---

## Y2 — DOI'siz klasikler (7/7 doğru)

| Künye | Doğrulama |
|---|---|
| Fechner 1860, *Elemente der Psychophysik*, Breitkopf und Härtel | e-rara.ch dijital tıpkıbasım künyesi (Leipzig, 1860) ✅ |
| Luce 1959, *Individual Choice Behavior*, Wiley | HathiTrust + Internet Archive katalog kaydı ✅ |
| Luce & Suppes 1965, Handbook of Math. Psych. Vol. 3, 249–410, Wiley | Suppes Corpus resmi bibliyografyası ✅ |
| Mazur 1987, Quantitative Analyses of Behavior Vol. 5, 55–73, Erlbaum | Çoklu kaynak, sayfa aralığı birebir ✅ |
| McFadden 1974, *Frontiers in Econometrics*, 105–142, Academic Press | Zarembka (ed.), sayfa aralığı doğrulandı ✅ ⁵ |
| Davidson 1970, *Moral Concepts* (Feinberg ed.), 93–113, Oxford UP | PhilPapers kaydı ✅ ⁶ |
| Holton 2009, *Willing, Wanting, Waiting*, Oxford UP | OUP Academic + NDPR incelemesi ✅ |

**⁵ McFadden.** Bir agregatör kitabı yanlışlıkla "Economic Theory and
Mathematical Economics" diye veriyor. Doğrusu *Frontiers in Econometrics*.
El yazması doğru.

**⁶ Davidson.** Bazı kaynaklar 1969 veriyor. 1970 baskın ve kabul edilmiş
kullanım. Değiştirme.

---

## Bulunan tek gerçek hata — el yazmasında değil, rehberde

`A-tez_akrasia_kaya/ZOTERO_ADIMLARI.md` dosyasındaki DOI listesinde
**Blavatskyy 2008 için verilen DOI yanlış:**

| | |
|---|---|
| Rehberdeki DOI | `10.1016/j.jmateco.2007.09.002` |
| Gerçekte gittiği yer | François & Morellec, *Closed-form solutions to stochastic process switching problems*, JME 44(11) 1072–1083 |
| **Doğru DOI** | **`10.1016/j.jmateco.2007.12.005`** |

Bu DOI'yi Zotero'ya yapıştırsaydın, kütüphanene tamamen alakasız bir finans
makalesi inerdi. El yazmasındaki künye (44(11) 1049–1056) **doğru** — sadece
rehberin DOI listesi bozuk.

---

## Rehberin ayrıca eskimiş olduğu yerler

`ZOTERO_ADIMLARI.md` 21 Temmuz 15:47'de yazıldı; el yazması 17:36'da
değişti. Aradaki fark:

- Rehberde **Ratcliff & McKoon 2008** var — el yazmasında **artık yok**.
- Rehberde **hiç geçmeyen 5 kaynak** el yazmasına sonradan girdi:
  Andreoni & Sprenger 2012 · Green, Myerson & Ostaszewski 1999 ·
  Kable & Glimcher 2007 · Kriegeskorte+ 2009 · Vul+ 2009.
- `GOREVLER.md` "5 künye" diyordu; gerçekte **12 künye** hiç
  doğrulanmamıştı. Şimdi **0**.

**Vaka D gereği:** `ZOTERO_ADIMLARI.md` artık kirli kayıt. Bu dosya onun
yerini alıyor. Eskisini `09-arsiv/`'e çek.

---

## Yapısal kontrol (programatik)

`Manuscript_Akrasia_Bounds.md` ve `.tex` kaynakçaları normalize edilip
karşılaştırıldı:

- Her iki dosyada **32 künye**, **fark yok**
- Kaynakçadaki her künye metinde en az bir kez anılıyor — **sıfır yetim kayıt**
- Metinde anılıp kaynakçada olmayan yok

PDF'i yeniden üretmeye **gerek yok** — hiçbir künye değişmedi.

---

## Doğrulama betiği onarımı — 5 Ağustos

**Sorun:** Makalenin 232. satırı `verify_manuscript.py`'nin "buradaki her
sayının çıktıyla eşleştiğini doğruladığını" söylüyordu. Temiz makinede
çalıştırınca **65 kontrolden 11'i kalıyordu, exit=1.** Hakem paketi indirip
bu betiği çalıştırsa sayılar tutmuyormuş gibi görünecekti.

**Teşhis:** Betik 21.07 **14:52**'de yazıldı, makale **17:36**'da yeniden
çerçevelendi. Kalan 11 kontrolün hepsi, yeniden yazılan cümleleri birebir
metin olarak arıyordu. **Matematikte, atıflarda veya dürüstlük beyanlarında
kayıp yoktu.** Örnek: betik `"I claim no novelty for it whatsoever"` arıyordu,
makalede `"I claim no novelty for it."` yazıyor.

**Ne yapıldı — 11 kontrolün her biri, tek tek:**

| Kontrol | Eski aradığı | Şimdi aradığı |
|---|---|---|
| R1 atıf | `Luce & Suppes`, `...whatsoever` | Fechner/Thurstone/Debreu/Luce **beşi birden** + `I claim no novelty for it` |
| R4 DDM | `reparameterisation of the diffusion model` | `diffusion equivalence is in Bogacz et al.` + `exactly (1) with` |
| R5 hücre | `\Delta V = 1/3 > 0` | `single cell inside the akrasia region` + `R_{B}=2` + `t=5` |
| BIAS LR 63.4 | sayı **ve** metinde alıntı | **sadece sayı** ¹ |
| BIAS p-değeri | sayı **ve** metinde alıntı | **sadece sayı** ¹ |
| HON veri yok | `reports no empirical data` | `No empirical data are reported` |
| HON yeni matematik yok | `It contains no new mathematics` | `Not new mathematics.` + dar yenilik iddiası |
| HON dairesellik | silinmiş başlık | `## 4. The absorption result` + `### 4.1 Three ways out` |
| HON faz geçişi yok | `no critical threshold` | `the surface is smooth throughout` + **yasaklı terim taraması** ² |
| HON kapsam | `the bound does not apply` | `akrasia is defined internally` + `the bound does not cover` |
| HON katkı | `worth the reader's time...` | `Every analytic ingredient is standard and attributed` + §8.1 |

**¹** Yeniden çerçeveleme LR istatistiğini ve p-değerini metinden çıkardı.
Sayılar `verified_numbers.json`'da duruyor ve **sayısal kontrol aynen korundu**;
sadece "metinde alıntılanmış olmalı" şartı düştü — çünkü makale artık öyle bir
iddiada bulunmuyor.

**² Güçlendirme:** Faz geçişi kontrolü artık sadece doğru cümlenin varlığını
değil, geri çekilen terimlerin (`phase transition`, `critical threshold`,
`critical tau`) metinde **hiç geçmediğini** de arıyor. Eskisinden sıkı.

**Hiçbir kontrol geçsin diye silinmedi.** Program karşılaştırmasıyla
doğrulandı: eski betiğin 59 kontrolünün tamamı korundu (biri yeniden
adlandırıldı), `verify_v2.py`'nin 28 kontrolü içeri katıldı (dördü zaten
mevcut kontrollerin kopyasıydı), bir yeni kontrol eklendi (*"eski hatalı
akıl yürütme sessizce düşürülmedi, açıkça geri çekildi"*).

**Sonuç:**

| | Önce | Sonra |
|---|---|---|
| Kontrol sayısı | 65 | **92** |
| Kalan | 11 | **0** |
| Çıkış kodu | 1 | **0** |

`verify_v2.py` artık gereksiz → `09-arsiv/ESKI-verify_v2-2026-07-21.py`.
Makalenin 232. satırındaki cümle **değiştirilmeden doğru hale geldi.**

---

## Temiz makine testi — 5 Ağustos

Boş bir Linux kabında, sadece `numpy` + `matplotlib` ile, dört betik de
sıfırdan çalıştırıldı:

| Betik | Çıkış |
|---|---|
| `akrasia_bounds.py` | 0 ✅ |
| `circularity_analysis.py` | 0 ✅ |
| `independent_audit.py` | 0 ✅ — *failures: 0* |
| `verify_manuscript.py` | 0 ✅ — *92 passed, 0 failed* |

**Determinizm iddian doğrulandı:** yeniden üretilen 5 figür ve 2 JSON,
depodakilerle **byte-byte aynı** (md5). Hakem indirip çalıştırırsa senin
gördüğünün aynısını görecek.

---

## Akrasia'da kalan iş

| İş | Kim | Süre |
|---|---|---|
| ~~5 künye Zotero doğrulaması~~ | — | ✅ bitti |
| ORCID kaydı | sen | 5 dk |
| OSF projesi + DOI | sen | 25 dk |
| CBB'ye gönderim | sen | 45 dk |

Künye tarafı temiz. **Gönderimi bekleten teknik engel kalmadı.**
