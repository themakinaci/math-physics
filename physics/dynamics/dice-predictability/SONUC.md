# Bardakta zar: asıl koşu sonuçları (18.12.2026)

Kod (sim/ klasöründe): `model.py` (MJCF üretici), `kosucu2.c` (C koşucusu), `ortak.py` (ortak yardımcılar), `kalibre2.py` (temas ayarı, çıktısı `sonuc/kalibre2.txt`), `ana.py` (asıl koşu), `analiz.py` (özet), `ucus.py` (ayrışma, Bölüm 4), `kopru2.py` (kopya testleri, Bölüm 4b–4c). Ham çıktılar `sonuc/*.txt`. Ondalık ayırıcı nokta.

## Sabitler
Zar a = 16 mm, r = 1.5 mm, m = 4.72 g. Bardak R = 40 mm, silindir 50 mm + yarım küre kubbe, 64 duvar bloğu. Temas timeconst 1 ms, condim 3. dt = 0.015625 ms. Sallama: kaldırma 0.3 s (5 cm), sallama T_s (x: 20 mm, 4 Hz; z: B, 4 Hz, faz 60°; eğim 10°, faz 90°; C² zarf, 0.15 s), bırakma 0.3 s, durulma en çok 3 s. Taban değerler e = 0.5, μ = 0.3. Başlangıç: zar tabanda oturtulmuş, üst yüz y₀, yaw ve konum (r ≤ 18 mm) rastgele.

Ölçüt (kaçan ve belirsiz koşular paydadan çıkarılır; hücre n'i 298–400): son üst yüzün y₀'a göre sınıfı: aynı, karşı (toplam 7), yan (4 yüz). Tam karışmış zarda beklenen 1/6, 1/6, 4/6. Güven aralıkları: Bölüm 1–3b'deki oranlar için Wilson %95; Bölüm 1 ve 3b'deki eşleştirilmiş fark aralıkları normal yaklaşımla; Bölüm 4b–4c'de BK düzeyinde önyükleme ve Clopper–Pearson.

## 1. e = 0.8 için dt denetimi (B = 20 mm, T_s = 1.0 s, 300 BK)
| dt | aynı | karşı | yan | olay/s |
|---|---|---|---|---|
| 0.015625 ms | 0.197 [0.156, 0.245] | 0.163 | 0.640 | 22.5 |
| 0.0078125 ms | 0.154 [0.117, 0.199] | 0.164 | 0.682 | 22.1 |
Eşleştirilmiş McNemar (yüz değiştirme; BK numarasıyla eşleştirilmiş, geçersiz koşular hariç 299 çift): 40 / 53, p = 0.21. Fark 0.043, %95 GA yaklaşık [−0.020, +0.107]: yaklaşık 11 puana kadar bir dt yanlılığı dışlanamıyor (eşdeğerlik gösterilmedi). Kaotik ayrışma nedeniyle eşleştirme varyansı azaltmıyor. Bu belirsizlik karışma hızı sayılarını etkiler, ayrışma iddiasını etkilemez.

## 2. Karışma eğrisi (400 BK / hücre)
| B | T_s | aynı | karşı | yan | sınıf ki-kare p (1/6, 1/6, 4/6) | olay/s |
|---|---|---|---|---|---|---|
| 10 mm | 0.3 | 1.000 [0.990, 1.000] | 0.000 | 0.000 | ~0 | — |
| 10 mm | 0.5 | 0.983 [0.964, 0.991] | 0.000 | 0.018 | ~0 | — |
| 10 mm | 0.75 | 0.955 [0.930, 0.971] | 0.007 | 0.037 | ~0 | 11.8 |
| 10 mm | 1.0 | 0.917 [0.886, 0.941] | 0.013 | 0.070 | ~0 | 13.5 |
| 10 mm | 1.5 | 0.835 [0.795, 0.868] | 0.005 | 0.160 | ~0 | 14.2 |
| 10 mm | 2.5 | 0.693 [0.646, 0.736] | 0.018 | 0.290 | ~0 | 15.3 |
| 20 mm | 0.3 | 0.765 [0.721, 0.804] | 0.007 | 0.228 | ~0 | — |
| 20 mm | 0.5 | 0.268 [0.227, 0.314] | 0.138 | 0.594 | 3e-7 | — |
| 20 mm | 0.75 | 0.217 [0.180, 0.261] | 0.135 | 0.647 | 0.012 | 16.9 |
| 20 mm | 1.0 | 0.170 [0.137, 0.210] | 0.168 | 0.662 | 0.97 | 20.3 |
| 20 mm | 1.5 | 0.175 [0.141, 0.215] | 0.180 | 0.645 | 0.65 | 22.6 |
| 20 mm | 2.5 | 0.180 [0.146, 0.221] | 0.170 | 0.649 | 0.71 | 24.0 |
(olay hızı yalnızca T_s ≥ 0.75 s, plato T_s − 0.3 s)

- B = 20 mm: T_s ≥ 1 s'de sınıf dağılımı (1/6, 1/6, 4/6) ile tutarlı (test reddetmiyor; bu tam karışmanın kanıtı değil, "aynı" için %95 GA ~[0.14, 0.22] birkaç puanlık artık belleğe izin veriyor).
- B = 10 mm: karışma yavaş; 2.5 s sonunda zar %69 olasılıkla başladığı yüzde. Karşı yüze geçiş nadir (iki ardışık takla gerekir).
- Tek yüz dağılımı 12 hücrenin 11'inde tekdüze (p ≥ 0.18); B = 20 mm, T_s = 2.5 s'de p = 0.004 (yüz 4: 95 / 399, tekil z ≈ 3.8). Başlangıç koşulları birbirinden bağımsız olan diğer karışmış B = 20 mm hücrelerinde (T_s = 1.0 ve 1.5 s, duyarlılıkta e = 0.5, μ = 0.2) yüz 4 = 181 / 1099 = 0.165 (binom p = 0.90): fazlalık tekrarlanmıyor, sistematik yanlılık desteklenmiyor. Tek hücre dalgalanması olarak değerlendirildi; aynı hücre farklı tohumla yeniden koşulmadı.
- Tohum notu: (B = 10 mm, T_s = 1.5 s) ile (B = 20 mm, T_s = 0.5 s) ve (B = 10 mm, T_s = 2.5 s) ile (B = 20 mm, T_s = 1.5 s) aynı 400 başlangıç koşulunu kullanıyor (tohum formülü çakışması). Hücre içi tahminler etkilenmez; hücreler arası birleşik test yapılmadı.

## 3. Duyarlılık (T_s = 1.0 s, 300 BK)
| B | e | μ | aynı | karşı | yan | olay/s | not |
|---|---|---|---|---|---|---|---|
| 10 mm | 0.3 | 0.3 | 1.000 [0.987, 1.000] | 0.000 | 0.000 | 9.1 |  |
| 10 mm | 0.5 | 0.3 | 0.917 (ana koşu) | 0.013 | 0.070 | 13.5 |  |
| 10 mm | 0.8 | 0.3 | 0.217 [0.174, 0.267] | 0.090 | 0.693 | 20.6 |  |
| 10 mm | 0.5 | 0.2 | 0.990 [0.971, 0.997] | 0.003 | 0.007 | 13.3 |  |
| 10 mm | 0.5 | 0.5 | 0.677 [0.622, 0.727] | 0.053 | 0.270 | 10.8 |  |
| 20 mm | 0.3 | 0.3 | 0.285 [0.237, 0.339] | 0.091 | 0.624 | 15.7 |  |
| 20 mm | 0.5 | 0.3 | 0.170 (ana koşu) | 0.168 | 0.662 | 20.3 |  |
| 20 mm | 0.8 | 0.3 | 0.190 [0.150, 0.238] | 0.163 | 0.647 | 22.6 | (Bölüm 1'deki 0.197 ile aynı ayar, farklı tohumla ayrı 300 BK) |
| 20 mm | 0.5 | 0.2 | 0.173 [0.135, 0.220] | 0.183 | 0.643 | 22.5 |  |
| 20 mm | 0.5 | 0.5 | 0.181 [0.142, 0.229] | 0.144 | 0.674 | 17.7 |  |
- Karışma hızı e, μ ve sallama şiddetine güçlü biçimde bağlı: orta sallamada T_s = 1 s'de "aynı yüz" %22–100. Şiddetli sallamada e = 0.3 dışındaki hücreler sınıf testinde (1/6, 1/6, 4/6) ile tutarlı (p ≥ 0.52, n = 298–399); e = 0.3'te "aynı" 0.285, karışmamış. e = 0.3 için daha uzun T_s koşulmadı.
- Aynı B'deki dört duyarlılık hücresi aynı 300 başlangıç koşulunu kullanıyor (ortak rastgele sayılar); hücreler arasında bağımsızlık varsayılmadı.
- Videodaki bardağın e, μ ve hareketi bilinmediği için videonun hangi rejimde olduğu söylenemez.

## 3b. Duvar parçası denetimi (24.12.2026; T_s = 1.0 s, e = 0.5, μ = 0.3)
Bardağın silindir duvarı düz bloklardan oluşur; kubbedeki enlem halkalarının parça sayısı da duvarla birlikte artar. Kubbedeki halka sayısı (8) ve zarın ağı sabittir, yani bütün geometrinin değil yalnız bardağın çevresel çözünürlüğünün denetimidir. Blok sayısı 64'ten 128 ve 256'ya çıkarıldı, öteki ayarlar ve 400 başlangıç koşulu asıl koşuyla aynı tutuldu.

| B | blok | aynı | karşı | yan | olay/s |
|---|---|---|---|---|---|
| 10 mm | 64 | 0.917 [0.886, 0.941] | 0.013 | 0.070 | 13.5 |
| 10 mm | 128 | 0.897 [0.864, 0.924] | 0.013 | 0.090 | 13.6 |
| 10 mm | 256 | 0.895 [0.861, 0.921] | 0.007 | 0.098 | 13.6 |
| 20 mm | 64 | 0.170 [0.137, 0.210] | 0.168 | 0.662 | 20.3 |
| 20 mm | 128 | 0.170 [0.137, 0.210] | 0.185 | 0.644 | 20.3 |
| 20 mm | 256 | 0.158 [0.125, 0.197] | 0.148 | 0.694 | 20.1 |

64 → 256 blok farkı, BK numarasıyla eşleştirilmiş (B = 10 mm'de 400, B = 20 mm'de 398 ortak geçerli çift; fark ve %95 GA, McNemar p):

| B | aynı | karşı | yan |
|---|---|---|---|
| 10 mm | −0.022 [−0.059, +0.014], p = 0.29 | −0.005 [−0.019, +0.009], p = 0.73 | +0.028 [−0.007, +0.062], p = 0.16 |
| 20 mm | −0.015 [−0.065, +0.035], p = 0.62 | −0.020 [−0.072, +0.032], p = 0.50 | +0.035 [−0.031, +0.102], p = 0.34 |

Altı yüzün dağılımı da ayırt edilemiyor (eşleştirilmiş veri için Stuart–Maxwell marjinal homojenlik testi: p = 0.24 ve 0.50). Blok sayısının etkisi görülmedi; bu eşdeğerlik kanıtı değildir. Yalnız bu iki hücrede (T_s = 1 s, e = 0.5, μ = 0.3) ve 64 → 256 için, "aynı" oranında yaklaşık 6.5, "karşı" oranında 7, "yan" oranında 10 puana kadar bir etki dışlanamıyor. En büyük ara fark 128 → 256'da, B = 20 mm "yan" oranında: +0.053 [−0.010, +0.115].

128 ve 256 bloklu 1 600 yeni koşuda kaçan yok. İki koşu belirsiz (yaslanmış) bitti ve paydadan çıkarıldı (64 bloklu B = 20 mm hücresinde de asıl koşudan gelen bir belirsiz koşu vardır); yeni koşulardan biri (B = 20 mm, 128 blok) aynı zamanda 3 s içinde durmayan tek koşudur. Çarpma sayımı temas eden bloğun kimliğini kullandığı için blok sayısına bağlı olabilir; ölü süreler nedeniyle olay/s pratikte değişmedi. Özet: `python analiz.py duvar`.

## 3c. Temas modelinin denetimi (24.12.2026; `kalibre2.py`, dt = 0.015625 ms)
Karşılaştırma kuramladır, gerçek bir zarın ölçümüyle değil.

- **e:** Sönüm oranı 0.5 / 0.25 / 0.075 için e = 0.29 / 0.50 / 0.80 (0.3–2.0 m/s, düz yüz ve köşe, sapma en çok 0.011). Tablolarda "e = 0.3" diye geçen ayar 0.29'dur.
- **μ:** Eğik tabanda eşiğin 3° altında zar durur, 3° üstünde kayar. Kayma ivmesi μ = 0.2 / 0.3 / 0.5 için 0.524 / 0.536 / 0.631 m/s², kuram g(sin θ − μ cos θ) = 0.524 / 0.536 / 0.574 m/s². μ = 0.5'teki fark sürtünme kuvvetinin %1.3'üdür. Çözücü iterasyonu 1000'e çıkınca değişmez, adım yarıya inince ivme 0.621, piramit sürtünme konisiyle 0.575 m/s² olur; yani fark kullanılan koni türüne ve daha az ölçüde zaman adımına bağlıdır. Zar bu dört durumda da adımların %82'sinde temassızdır (mikro sıçrama), bu yüzden sıçrama tek başına farkı açıklamaz. Kesin neden ayrıştırılmadı.
- **Eğik çarpma (v_n = 1 m/s, düz yüz):** e = 0.5'te çarpma boyunca kayan durumlarda teğet hız katı cisim öngörüsüyle 0.003 m/s içinde uyumludur. Katı cisimde kaymanın durması gereken durumlarda (v_t = 0.3 m/s) ise yumuşak temas kaymayı bir anda durdurmaz: teğet hızın %26–28'i kalır. Bu iki durumun arasındaki μ = 0.5, v_t = 1 m/s durumunda sonuç 0.307 m/s, öngörü 0.246 m/s'dir. Zar bu çarpmalarda dönmez (|ω_y| ≤ 0.1 rad/s); sapma, sürtünmenin çarpma ortasında μN'nin altına inmesinden gelir.
- **Kalan kayma:** Düz yüzle çarpmada ve küçük teğet hızda (v_t = 0.1 m/s, μ = 0.5) kalan oran yaklaşık e²'dir: e = 0.29 / 0.50 / 0.80 için %9 / %25 / %64. Zaman sabiti 0.5–2 ms arasında değişince en çok 0.008 oynar. Nedeni, normal ve teğet kısıtların aynı sönüm katsayısını kullanması ve teğet kısıtta konum terimi olmamasıdır. Teğet hız büyüdükçe ya da μ küçüldükçe oran biraz yükselir. Köşe ve kenar çarpmaları için ölçülmedi.
- **Kayma hızının e'ye etkisi:** v_t = 2 m/s'de e_n 0.54–0.58'e çıkar (ayar değeri 0.50).

Son üç madde modelin sınırlarını gösterir: temas sırasında yapışma tam değildir ve e, teğet hızdan bütünüyle bağımsız değildir. Karışma hızı e ve μ'ye duyarlı olduğundan (Bölüm 3), karışma sayıları bu ölçüde modele bağlıdır.

## 4. Ayrışma (e = 0.5, μ = 0.3; T_s = 2.5 s; 30 BK; uçuşta bozma, t ≈ 0.5 s; 64 duvar bloklu model)
Bozma düzlem içi: yatayda rastgele yönde δ₀·L/√2 öteleme ve düşey eksen etrafında δ₀/√2 dönme (L = a/2 = 8 mm), zarın t ≈ 0.5 s'den sonraki ilk temassız anında; dönmeden sonra açısal hız dünya çerçevesinde korunur. Uzaklık d = √((Δx/L)² + Δφ² + (Δv/V)² + (Δω/Ω)²), V = 0.5 m/s, Ω = V/L; Δφ göreli dönme açısı (2·atan2 ile), Δω dünya çerçevesinde. d(0) = δ₀ (δ₀ = 1e-6 için 5.7 nm öteleme ve 0.71 μrad dönme). Ölçülen eşik d > 0.1.

d > 0.1 süresi, bozmadan itibaren, medyan (ms; ham değerler sim/sonuc/ayrisma_*.txt; 30 BK'nin medyanı iki ortanca değerin ortalaması olduğundan 0.05 ms çözünürlükte ve iki basamakla tam yazılır, yuvarlama farkı çıkmaz):
| ayar | B | 1e-2 | 1e-3 | 1e-4 | 1e-5 | 1e-6 | 1e-7 | 1e-9 |
|---|---|---|---|---|---|---|---|---|
| temel (dt 0.015625 ms, tol 1e-10) | 20 mm | 83.00 | 87.00 | 80.50 | 83.50 | 152.00 | 210.00 | 245.50 |
| tol 1e-13, 500 iterasyon | 20 mm | 83.00 | 80.45 | 83.00 | 83.00 | 100.50 | 204.45 | 233.45 |
| dt 0.0078125 ms | 20 mm | 84.50 | 90.50 | 89.45 | 83.00 | 101.00 | 208.50 | 252.45 |
| temel | 10 mm | 88.95 | 91.45 | 92.40 | 97.95 | 94.90 | 104.50 | 150.50 |
- Her ayar satırında 30 BK × 7 δ₀ = 210 koşunun hepsinde bozma tetiklendi, eşik aşıldı ve kaçan yok (toplam 840 / 840).
- B = 20 mm'de bozmadan sonraki ilk sert çarpma medyan 0.078 s (yalnız B = 20 mm'de ölçüldü). δ₀ = 1e-2…1e-5 için süre üç ayarda da 0.08–0.09 s; δ₀ = 1e-6 ayara göre 0.10–0.15 s (bir dirsek noktası; temel ayar daha sıkı çözücüden ve yarım adımdan yavaş, yani 1e-6 bu noktada çözücüden tam bağımsız değil). Bölüm 4b'deki t = 0.5 s, δ₀ = 1e-6 kopya testi temel ayarla yapıldı.
- B = 10 mm yalnız temel ayarla koşuldu.

## 4b–4c. Kopya testleri (B = 20 mm, T_s = 1.0 s, e = 0.5, μ = 0.3, 30 BK × 10 kopya)
Sallama 0.3–1.3 s (son 0.15 s genliğin C² sönümü), ardından 0.3 s bırakma. Her kopyada, verilen andan sonraki ilk temassız adımda 12 boyutlu tam durum bozması: rastgele birim yön u ∈ R¹², Δx = δ₀·L·u₁₋₃, dönme vektörü δ₀·u₄₋₆ (rad), Δv = δ₀·V·u₇₋₉, Δω = δ₀·Ω·u₁₀₋₁₂; d(0) = δ₀. (Örnek: δ₀ = 1e-3 bozma tümüyle konumda olsaydı 8 μm, tümüyle açıda olsaydı 1 mrad.) Ölçülen gerçek bozma anları, bozulan bütün kopyalarda nominal anın en çok 0.61 ms sonrasında. Referansı veya kopyası geçersiz (kaçan, belirsiz) olan karşılaştırmalar dışarıda bırakıldı (yalnız t = 1.1 s'de 2 kopya). Ölçüt: kopyanın son üst yüzünün referansınkiyle birebir aynı olması. Kopyalar BK içinde kümeli olduğundan belirsizlik yalnız BK düzeyinde verilir: önyükleme %95 aralığı (solve.py, tohum 0, 4 000 örnek) ve "10 kopyasının hepsi referansla aynı olan BK" oranı için Clopper–Pearson %95.

| bozma anı | δ₀ | geçerli ve bozulan kopya | kopya = referans | BK önyükleme | hepsi aynı BK | Clopper–Pearson |
|---|---|---|---|---|---|---|
| t = 0.5 s (sallamanın ilk kısmı) | 1e-6 | 300 | 0.137 | [0.097, 0.180] | 0 / 30 | [0.000, 0.116] |
| t = 0.9 s (bitişten 0.4 s önce) | 1e-3 | 300 | 0.170 | [0.130, 0.210] | 0 / 30 | [0.000, 0.116] |
| t = 1.1 s (0.2 s önce) | 1e-3 | 298 | 0.473 | [0.341, 0.609] | 7 / 30 | [0.099, 0.423] |
| t = 1.2 s (0.1 s önce) | 1e-3 | 300 | 0.657 | [0.533, 0.780] | 11 / 30 | [0.199, 0.561] |
| t = 1.3 s (bitiş) | 1e-3 | 300 | 0.980 | [0.947, 1.000]* | 28 / 30 | [0.779, 0.992] |
| t = 1.4 s (bırakma) | 1e-3 | 300 | 1.000 | tanımsız* | 30 / 30 | [0.884, 1.000] |

*Önyükleme sınırda çöküyor (t = 1.4 s'de bütün BK'ler 1.000, t = 1.3 s'de 30 BK'nin 28'i 1.000). Clopper–Pearson sütunu farklı bir büyüklüğün (10 kopyasının hepsi referansla aynı olan BK oranı) aralığıdır; ortalama kopya eşleşme oranı bundan küçük olamayacağı için, bu satırlarda ortalama oran için yalnız muhafazakar bir alt sınır verir (t = 1.3 s: ≥ 0.779; t = 1.4 s: ≥ 0.884). Üst sınır için ayrı bir aralık verilmez.

- Bağımsız çekim beklentisi, 6 yüz üzerinden ve 4 yan yüzü eşit sayarak: 0.170² + 0.168² + 4·(0.662/4)² ≈ 0.167 (Bölüm 2, B = 20 mm, T_s = 1.0 s). t = 0.5 s (1e-6) ve t = 0.9 s (1e-3) satırları bununla tutarlı; önyükleme üst sınırları (0.180, 0.210) sırasıyla yaklaşık 1 ve 4 puana kadar artık bir uyumu dışlamıyor.
- Önceki sürümde bozma yalnız düzlem içiydi (x, y, yaw); geç pencerede bu düz tabanda bir simetri olduğu için belirlenmişliği yapay olarak yükseltebilirdi. O protokol bırakıldı, sayıları burada kullanılmadı.
- Belirlenmişlik δ₀'a göre tanımlıdır: bu tablo yalnız δ₀ = 1e-3 (ve t = 0.5 s'de 1e-6) ve yalnız bu hücre içindir. δ₀ = 1e-3 ölçeğinde sonuç bitişten 0.4 s önce şanstan ayırt edilemiyor; 0.2 s önce kısmen (0.47), 0.1 s önce çoğunlukla (0.66) ve bitişte neredeyse tamamen (0.98) belirlenmiş durumda. Belirlenme, bitişten önceki son ~0.4 s içinde gerçekleşiyor; bırakma sonucu yalnız küçük ölçüde değiştiriyor (0.98 → 1.00). Bu pencere bardak hareketinin nasıl bittiğine bağlıdır (burada yumuşak C² sönüm); gerçek bir elde farklı olabilir.
- t = 0'da (tabanda) bozmanın uçuşa taşınıp taşınmadığı düz yüz dejenereliği nedeniyle (pilot koşularda görülen, tabana oturan yüzde yapışma–kayma sıçraması) ölçülmedi; iddialar sallama sırasındaki duruma aittir.

## 5. Anormal koşular
Bölüm 1–3'teki 7 800 koşuda 5 koşu (asıl 3, duyarlılık 1, dt denetimi 1) zarın duvar/kubbe bloğundan geçmesiyle (nüfuz 32–60 mm) "kaçan" olarak işaretlendi ve dışarıda bırakıldı (%0.06). Bunlar dışında 1 koşu 3 s içinde durmadı (B = 20 mm, μ = 0.5); sonucu sayıldı. Belirsiz (yaslanmış) 4.

## Kod denetimi düzeltmeleri (18.12)
Son kodun bağımsız denetiminde bulunan ve düzeltilen hatalar; Bölüm 4 ve 4b–4c bu düzeltmelerle yeniden koşuldu, Bölüm 1–3 etkilenmedi (yeniden sayımla doğrulandı).
- Bozmada yönelim değişince serbest eklemin gövde çerçevesindeki açısal hızı döndürülmüyordu (istenmeyen ek açısal hız bozması); düzeltildi. İz dosyalarında açısal hız artık dünya çerçevesinde.
- 12 boyutlu bozma yönünün tohumlanması ilk bileşeni sıkıştırıyordu; splitmix64 tohum ve ilk 5 çekimi atma ile düzeltildi.
- Kopya testleri ve ayrışma ölçümü 32 duvar bloklu eski model dosyasıyla koşulmuştu; asıl koşu 64 blokluydu. Hepsi 64 blokla yeniden koşuldu.
- d'deki kuaterniyon açısı arccos yerine atan2 ile (1e-8 altındaki çözünürlük kaybı giderildi).
- Kopya testlerinde geçersiz (kaçan, belirsiz) sonuçlar dışarıda bırakılıyor; McNemar BK numarasıyla eşleştiriliyor ve geçersiz çiftleri dışlıyor (sonuç değişmedi: 40 / 53, p = 0.21); olay hızı ve durmayan sayısı kaçan koşular hariç hesaplanıyor.
- Olay kuralı belgelendi: her sayılan olaydan sonra 15 ms sabit ölü süre (ses tepesi sayımıyla aynı kural); plato öncesindeki çarpmalar ölü süreyi başlatmıyor.
- ana.py: model dosyası her seferinde model.py ile karşılaştırılıyor, koşucu hata kodu ve eksik çıktı denetleniyor, yarım satırlar tamamlanmış sayılmıyor. Ham dosyalarda tekrar veya eksik satır olmadığı denetlendi.
- Uçuşta bozma tetikleyicisi bir önceki adımın temas listesine bakıyor (15.6 μs gecikme); ihmal edildi.
- İkinci kod denetimi (18.12): yukarıdaki düzeltmelerin hepsi doğru bulundu. Kalan sağlamlık eksikleri giderildi: ana.py'de model denetimi yalnız ilgili grubun bitmiş işlerine bakıyor; analiz.py eksik satırları atlıyor; kopru2.py model dosyasını model.py ile karşılaştırıyor, koşucu hata kodunu denetliyor, "hepsi aynı" sayımı 10 kopyanın hepsini istiyor (t = 1.1 s'de katı tanımla yeniden sayıldı: 7 / 30, değişmedi); ucus.py kaçan koşuları ve hata kodunu denetliyor, kullanılmayan büyüme hızı önyüklemesi kaldırıldı. Pilot betiği (pilot2.py) rapordan çıkarıldı; raporda kullanılan yardımcılar ortak.py'ye taşındı.

## Ek denetim düzeltmeleri (24.12)
Bölüm 3b ve temas denetimi, ikinci bir modelle (Gemini) denetlendi. Benzetim sonuçları değişmedi; analiz ve sınama kusurları giderildi.
- Altı yüz karşılaştırmasında bağımsız örneklem ki-karesi yerine eşleştirilmiş Stuart–Maxwell testi; "karşı" ve "yan" için de eşleştirilmiş aralık.
- Eğik taban sınamasında zar bardak duvarına çarpıyordu; ölçüm penceresi kısaltıldı ve ivme kuramla karşılaştırıldı.
- Eğik taban ve eğik çarpma, asıl koşunun zaman adımıyla ve ölçülen e ile koşuluyor.
- model.py'de blok sayısı genel değişken yerine parametre; üretilen model dosyası değişmedi.
- İkinci turda, kalan kaymanın e² ile gittiği ve zaman sabitine bağlı olmadığı bulundu; Bölüm 3c ve README buna göre düzeltildi.
- Üçüncü turda Gemini, Bölüm 3b'nin oranlarını, aralıklarını ve testlerini ham veriden kendi koduyla yeniden hesapladı. Yalnız iki p değeri farklıydı (0.505'in yeniden yuvarlanmasıyla 0.51 yazılmıştı, doğrusu 0.50); düzeltildi. Eğik tabandaki fark için kurulan kesin neden iddiası daraltıldı, ek ölçümler kalibre2.py'ye girdi.

## Sonuç (iddia sınırı)
Bütün maddeler bu modelle (ölçülmemiş e, μ ve bardak hareketi, yumuşak temas, çokyüzlü zar ağı) ve δ₀ ≥ 1e-6 için geçerlidir. Bölüm 1–3'teki koşu sayısı 7 800'dür; Bölüm 3b'deki 1 600 koşu ile Bölüm 4–4c'deki ayrışma ve kopya koşuları buna dahil değildir.
1. e = 0.5, μ = 0.3'te, sallama sırasında uçuştaki zarın durumuna verilen düzlem içi bozma, B = 20 mm'de δ₀ = 1e-2…1e-5 için d > 0.1 eşiğini medyan 0.08–0.09 s'de (üç çözücü ayarında; bozmadan sonraki ilk sert çarpmanın medyanı 0.078 s ile aynı mertebe), δ₀ = 1e-6 için 0.10–0.15 s'de aşıyor. B = 10 mm'de δ₀ = 1e-2…1e-6 için medyan süre 0.09–0.10 s (yalnız temel ayar). Ayrışma koşuları T_s = 2.5 s ile yapıldı (Bölüm 4).
2. B = 20 mm, e = 0.5, μ = 0.3, T_s = 1 s hücresinde: sallamanın ilk kısmındaki (t = 0.5 s) durum 1e-6 hassasiyetle bilinse bile sonuç, y₀'a koşullu karışma dağılımından bağımsız bir çekilişten ayırt edilemiyor (yaklaşık 1 puana kadar artık uyum dışlanamıyor). 1e-3 hassasiyetle bilinen durum bitişten 0.4 s önce şanstan ayırt edilemiyor (yaklaşık 4 puana kadar artık uyum dışlanamıyor); belirlenme bitişten önceki son ~0.4 s içinde gerçekleşiyor ve bitişte sonuç neredeyse tamamen belirlenmiş (0.980; BK düzeyinde muhafazakar alt sınır 0.779) (Bölüm 4c). Karışma dağılımı parametrelere bağlı (T_s = 1 s): şiddetli sallamada e = 0.5 (μ = 0.2, 0.3, 0.5) ve e = 0.8 (yalnız μ = 0.3; dt belirsizliği Bölüm 1) için (1/6, 1/6, 4/6) ile tutarlı, e = 0.3'te (yalnız μ = 0.3) değil (aynı 0.285); orta sallamada "aynı yüz" oranı e ve μ'ye göre 0.22–1.00.
3. Karşılaştırma tabanı, tahmincinin bildiği bilgiye koşullu tek bir yüz için en büyük olasılıktır. y₀ tekdüze rastgele seçilip tahminciden gizlenirse ve düzenekte yüz yanlılığı yoksa taban 1/6'dır; y₀ biliniyorsa ve yan yüzler eşit olasılıklıysa (düzenekte yüz yanlılığı yok, başlangıç yaw'ı tekdüze dağılımlı ve tahminciden gizli; bu çalışmadaki gibi) taban max(aynı, karşı, yan/4)'tür. Tek bir doğru tahmin bu tabanı aşmanın kanıtı değildir (1/6 tabanında olasılığı %16.7). Gereken deneme sayısı iddia edilen isabete bağlıdır: örneğin y₀ gizli kör düzenekte 10 denemede en az 5 isabetin şansla olma olasılığı P(X ≥ 5) ≈ 0.0155.
4. Ses kaydı için çıkarım. Ses fiziği modellenmedi; çıkarım yalnız, sesten kurulabilecek bir durum kestiriminin hassasiyeti üzerinden ve yalnız 2. maddedeki hücre için kurulur. Sallama sırasında, zar havadayken ve bitişten en az 0.4 s önceki bir anda (ölçülen anlar t = 0.5 ve 0.9 s) durum 1e-3'ten kaba bilinirse, sonuç için şanstan ayırt edilebilir bilgi elde edilmiyor (yaklaşık 4 puana kadar artık uyum dışlanamıyor). Tabandaki (t = 0) ve kaldırma sırasındaki durum için ölçüm yapılmadı (düz yüz dejenereliği). Daha kısa sallamalar ve zayıf karışan rejimler (ör. B = 10 mm, e = 0.3) için bu ifade kurulmuyor: orada sallama sırasındaki kaba bir yönelim kestirimi (o an hangi yüzün üstte olduğu) bile, kalan sürede takla olasılığı düşük olduğundan son yüz hakkında bilgi taşıyabilir. Bitişten önceki son ~0.4 s, bırakma ve durulmaya ait bilgiyi kullanan bir tahmincinin şanstan iyi olması bu sonuçlarla dışlanmaz; bitişte sonuç δ₀ = 1e-3 ölçeğinde zaten neredeyse tamamen belirlenmiş durumda. Modelde olmayan bilgi kanalları (ör. bardağı tutan elin hareketi) kapsam dışıdır.
