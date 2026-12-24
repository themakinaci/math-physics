# Sıcaklık geri beslemesi: reaktör gücünü kendisi nasıl sınırlar?

![Sıcaklık geri beslemesi](output/temperature-feedback.png)

Reaktör dinamiği dizisinin üçüncü problemi. [Nokta reaktör kinetiği](../point-kinetics) ile [yakıt çubuğunda sıcaklık](https://github.com/themakinaci/fuel-rod-thermal-stress-fea) çözümünü birleştirir.

## Soru
Kritik ve durağan bir basınçlı su reaktörü (PWR) 20 kW/m doğrusal güçte çalışırken t = 0 anında sabit ρ₀ = 0.001 reaktivitesi verilir. Yakıt ısındıkça reaktivite azalır.

- (a) Güç nerede durur, yakıt kaç derece ısınır?
- (b) Bu denge küçük sapmalara karşı kararlı mıdır? Kararlılık hangi sabitlere bağlıdır?
- (c) Güç dengeye nasıl yaklaşır, salınım olur mu?

## 1. Neden geri besleme var?
Yakıtın büyük kısmı U-238'dir. U-238 bazı enerjilerdeki (rezonans) nötronları güçlü biçimde yutar. Yakıt ısınınca çekirdeklerin ısıl hareketi artar, rezonans tepeleri alçalıp genişler (Doppler genişlemesi). Tepenin altındaki alan yaklaşık aynı kalır; seyreltik bir ortamda bu yüzden toplam yutulma pek değişmezdi. Yakıtta ise tepe enerjisindeki nötronlar o kadar güçlü yutulur ki akı bu enerjide çöker; pelette kalanlar da yüzeye yakın yutulur ve içeriye ulaşamaz (öz perdeleme). Tepe alçalınca bu nötronlar yine yutulur, genişleyen kanatlar ise yeni enerjilerdeki nötronları da yutmaya başlar. Toplam yutulma artar, reaktivite düşer. Düşük zenginlikli yakıtta U-238'in bu etkisi, U-235 rezonanslarının katkısına baskındır.

Etki yakıt sıcaklığını anında izler, ısının suya geçmesini beklemez. Güce göre gecikmesi yalnız yakıtın ısınma süresidir (Bölüm 4).

## 2. Model
n: başlangıç değerine oranlanmış güç, C: gecikmiş nötron öncüllerinin nüfusu (kısaca öncüller), T: yakıtın hacim ortalama sıcaklığı.

    dn/dt = ((ρ − β)/Λ) n + λC                          (1)
    dC/dt = (β/Λ) n − λC                                 (2)
    m′c dT/dt = q′₀ n − Q(T)                             (3)
    ρ = ρ₀ − α (T − T₀),   α > 0                         (4)

- q′₀ = 20 kW/m : başlangıçtaki doğrusal güç
- m′c : yakıtın birim uzunluğunun ısı sığası
- Q(T) : ortalama sıcaklığı T olan yakıttan suya birim uzunlukta geçen ısı
- Λ : ortalama nötron üretim süresi; kritik yakınında ani nötron ömrüne eşit alınır
- α : Doppler katsayısının büyüklüğü (katsayının kendisi −α)

(3): yakıtta biriken ısı = üretilen − suya geçen.

Varsayımlar: Akının biçimi değişmez. Isının tamamı fisyonla anında ve yakıtta üretilir (bozunma ısısı ayrılmaz). Su sıcaklığı 300 °C'de sabittir; moderatör geri beslemesi hesaba katılmaz. α sabittir. Yakıt tek sıcaklıkla temsil edilir ve suya geçen ısı her an durağan T(q′) eğrisinden bulunur; bu varsayım Bölüm 8'de sınanır. Kılıfın ısı sığası katılmaz.

### Sayılar
| Büyüklük | Değer | Kaynak |
|---|---|---|
| β, Λ, λ | 0.0065, 10⁻⁴ s, 0.08 s⁻¹ | önceki problemle aynı |
| α | 3.0×10⁻⁵ K⁻¹ (3 pcm/K) | AP1000 DCD Tablo 4.3-2, en iyi kestirim aralığı 1.3–2.1 pcm/°F = 2.34–3.78 pcm/K |
| yakıtın ısı sığası | 162.7 J/(m·K) | m′ = 0.5235 kg/m (%95 yoğunluk, 4 mm yarıçap), c = 310.8 J/(kg·K), 695.5 °C'de, Fink bağıntısı |
| T(q′) | aşağıdaki tablo | yakıt çubuğu çözümü |

Λ önceki problemle süreklilik için 10⁻⁴ s alındı; AP1000 DCD'deki ani nötron ömrü 19.8 µs'dir, yani yaklaşık beşte biri. Bu seçim dengeyi ve yavaş davranışı değiştirmez; ilk sıçramanın hızını (Bölüm 7), 9.3'teki üst eşiği ve 9.5'teki darbeyi etkiler.

| q′ (kW/m) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|
| ortalama T (°C) | 300.0 | 387.5 | 481.9 | 584.2 | 695.5 | 817.0 | 949.8 |
| merkez T (°C) | 300.0 | 429.5 | 576.1 | 743.0 | 933.9 | 1152.9 | 1401.6 |

Q(T), bu eğrinin tersidir. T(q′)'nin 20 kW/m'deki eğimi 0.02324 K·m/W'dir: güç %1 artarsa denge sıcaklığı 4.65 K artar.

## 3. Yeni denge (a)
Durağan durumda (2)'den λC = (β/Λ) n. (1)'e konur:

    0 = ((ρ − β)/Λ) n + (β/Λ) n = (ρ/Λ) n

n > 0 olan bir denge için ρ = 0 gerekir. (4)'ten

    T∞ − T₀ = ρ₀/α = 0.001 / (3.0×10⁻⁵ K⁻¹) = 33.3 K

Bu denge ρ₀ > −α(T₀ − T_su) = −0.0119 iken vardır. Daha büyük negatif reaktivitede T∞ su sıcaklığının altına düşerdi; o durumda güç sıfıra iner ve yakıt su sıcaklığına yaklaşır.

Sıcaklık artışı yalnız ρ₀ ve α'ya bağlıdır; β, Λ, λ, ısı sığası ve başlangıç gücü girmez. Kinetik, dengenin yerini değil ona nasıl varıldığını belirler.

Güç, bu sıcaklığı besleyen güçtür: T(q′₀n∞) = 695.52 + 33.33 = 728.85 °C. Yakıt eğrisinden

    n∞ = 1.0708,   q′ = 21.4 kW/m,   merkez 992.9 °C

Eğri 20 kW/m'deki teğetiyle değiştirilirse sıcaklık artışı 0.02324 × 20000 × (n∞ − 1) = 464.8 (n∞ − 1) K olur ve n∞ ≈ 1 + 33.33/464.8 = 1.0717 çıkar.

Geri besleme olmasaydı güç sınırsız büyürdü; 60 s sonunda n = 2.82 olurdu. Geri beslemeyle aynı anda n = 1.0704'tür.

| ρ₀ | T∞ − T₀ | n∞ | merkez |
|---|---|---|---|
| −0.001 | −33.3 K | 0.9274 | 875.7 °C |
| 0.0005 | 16.7 K | 1.0356 | 963.3 °C |
| 0.001 | 33.3 K | 1.0708 | 992.9 °C |
| 0.003 | 100 K | 1.2073 | 1113.4 °C |

## 4. Doğrusallaştırma
Kararlılık için denge (n∞, T∞) yakınında küçük sapmalara bakılır. Dengede ρ = 0'dır. n = n∞(1 + x), C = (β/(λΛ)) n∞(1 + y), T = T∞ + z yazılır; o zaman ρ = −αz. ρx ikinci dereceden küçük olduğu için atılır:

    x′ = (−βx + βy − αz)/Λ
    y′ = λ (x − y)
    τ z′ = K x − z

    R = dT/dq′,   K = q′₀ n∞ R,   τ = m′c R      (hepsi dengede)

Üçüncü denklem (3)'ten gelir: Q(T∞ + z) ≈ q′₀n∞ + z/R; iki yan R ile çarpılır. τ yakıtın ısıl zaman sabitidir. K, gücün iki katına çıkmasına doğrusal modelde karşılık gelen sıcaklık artışıdır.

| denge | R (K·m/W) | K (K) | τ (s) |
|---|---|---|---|
| n = 1 (ρ₀ → 0) | 0.02324 | 464.8 | 3.78 |
| n = 1.0708 (ρ₀ = 0.001) | 0.02383 | 510.3 | 3.88 |

Aşağıdaki sayılar aksi yazılmadıkça ilk satır içindir; ikincisiyle farkı Bölüm 7'de verilir.

## 5. Karakteristik denklem
x, y, z ~ exp(st). s ≠ −λ ve s ≠ −1/τ için ikinci ve üçüncü denklemden

    y = λx/(s + λ),   z = Kx/(1 + τs)

Birinciye konur:

    Λs = −β + βλ/(s + λ) − αK/(1 + τs)
    s [Λ + β/(s + λ)] = −a/(1 + τs),      a = αK = 0.01394

Paydalar temizlenir:

    s (Λs + Λλ + β)(1 + τs) + a (s + λ) = 0

    Λτ s³ + [Λ + (β + Λλ)τ] s² + (β + Λλ + a) s + aλ = 0      (5)

(5), sistem matrisinin karakteristik denklemidir (sol yan, karakteristik polinomun Λτ katı); paydalar temizlendikten sonra her s için geçerlidir. a, gücün iki katına çıkmasına doğrusal modelde karşılık gelen negatif reaktivitedir. β cinsinden a/β = 2.15.

## 6. Kararlılık (b)
Güç ve R pozitif olduğundan α > 0 iken a > 0'dır ve (5)'in dört katsayısı da pozitiftir. Üçüncü derecede Routh–Hurwitz ölçütü ayrıca c₂c₁ > c₃c₀ ister. B = β + Λλ olsun:

    c₂c₁ = (Λ + Bτ)(B + a) > Bτa
    c₃c₀ = Λτaλ
    Bτa − Λλτa = βτa > 0

Demek ki c₂c₁ > c₃c₀ her zaman sağlanır. Bütün köklerin gerçel kısmı negatiftir.

**Sonuç: Negatif geri beslemeli denge, β, Λ, λ, τ ve a'nın bütün pozitif değerlerinde küçük sapmalara karşı kararlıdır.** Geri besleme ne kadar güçlü, yakıt ne kadar yavaş olursa olsun bu sonuç değişmez. İspat yerel kararlılık içindir; büyük sapmalardan dönüş burada ispatlanmadı, Bölüm 7 ve 9.5'teki sayısal çözümlerde görülür.

α < 0 olsaydı (ısındıkça reaktivite artan reaktör) (5)'te sabit terim aλ negatif olurdu. Polinom s = 0'da negatif, s → ∞'da pozitif olduğundan pozitif bir kök vardır: denge her zaman kararsızdır. Kararlılık sınırı α = 0'dır ve kinetik sabitlere bağlı değildir. Önceki problemde sınır ρ = 0'dı ve yine β'ya bağlı değildi.

## 7. Dengeye yaklaşma (c)

![Gücün ve yakıt sıcaklığının dengeye yaklaşması](output/temperature-feedback.gif)

Örnek değerlerle (5)'in kökleri:

    s₁ = −64.5 s⁻¹    (0.016 s)   ani nötronlar
    s₂ = −0.779 s⁻¹   (1.28 s)    yakıtın ısınması, geri beslemeyle hızlanmış (τ = 3.78 s'den kısa)
    s₃ = −0.0587 s⁻¹  (17.0 s)    gecikmiş nötron öncülleri

Üçü de gerçektir, salınım yoktur. ρ₀ = 0.001'in ulaştığı denge etrafında kökler −64.5, −0.810, −0.0604 s⁻¹ olur (yavaş iki kökte %3–4 fark). Λ = 2×10⁻⁵ s alınırsa yalnız s₁ belirgin değişir: −325 s⁻¹. Tam (doğrusal olmayan) denklemlerin sayısal çözümü:

| t (s) | n | ortalama T (°C) | ρ |
|---|---|---|---|
| 0 | 1 | 695.5 | 0.001000 |
| 0.08 | 1.174 (tepe) | | |
| 1 | 1.107 | 710.1 | 0.000563 |
| 6.0 | 1.0614 (yerel en küçük) | | |
| 30 | 1.0685 | 727.4 | 0.000044 |
| 60 | 1.0704 | 728.6 | 0.000007 |
| ∞ | 1.0708 | 728.9 | 0 |

1. **Sıçrama.** İlk 0.1 s'de güç, önceki problemdeki β/(β − ρ₀) = 1.18 katına yaklaşır. Yakıt bu sürede ancak 1.8 K ısınır. Λ = 2×10⁻⁵ s ile tepe 0.022 s'de 1.180 olur; yerel en küçük değer ve sonrası aynı kalır.
2. **Frenleme.** Birkaç saniyede yakıt ısınır, ρ düşer, güç geri çekilir ve son değerinin biraz altına iner (1.061).
3. **Yavaş yaklaşma.** Öncüller yeni gücün denge değerine ulaşana kadar ρ küçük ama pozitif kalır; güç son değerine alttan yaklaşır.

Gücün önce aşıp sonra alttan yaklaşması salınım değildir: üç kök de gerçektir, bu davranış üç üstelin toplamından doğar. Sıcaklık bu örnekte son değerini aşmadan tekdüze artar.

## 8. Yakıtı tek sıcaklıkla temsil etmek yeterli mi?
Pelet eşit hacimli 60 halkaya bölünüp ısı denklemi (k(T) ve c(T) ile) nokta kinetiğiyle birlikte çözüldü. k(T) ve sınır koşulu yakıt çubuğu çözümündekiyle aynıdır (IAEA-TECDOC-1496; pelet yüzeyinden suya gaz aralığı, kılıf ve su dirençleri, durağan). Geri besleme halkaların hacim ortalama sıcaklığından alınır.

| t (s) | n, halkalı | n, tek sıcaklık | T, halkalı (°C) | T, tek sıcaklık (°C) |
|---|---|---|---|---|
| 0.1 | 1.1733 | 1.1732 | 697.3 | 697.3 |
| 1 | 1.1109 | 1.1070 | 709.4 | 710.1 |
| 5 | 1.0641 | 1.0617 | 721.6 | 721.8 |
| 30 | 1.0687 | 1.0685 | 727.4 | 727.4 |
| 120 | 1.0708 | 1.0708 | 728.8 | 728.8 |

Güçteki en büyük fark 0.005'tir (1.9 s'de). %1'lik bir güç basamağına sıcaklık yanıtının ortalama gecikmesi halkalı modelde 4.26 s, tek sıcaklıkta 3.78 s'dir.

Yakınsama (`rings.py`, çıktısı [output/rings.txt](output/rings.txt)); halka sayısı ve çözücünün bağıl toleransı ayrı ayrı değiştirildi:

| halka | tolerans | n(0.1 s) | n(2 s) | n(120 s) |
|---|---|---|---|---|
| 15 | 10⁻⁸ | 1.173283 | 1.083717 | 1.070830 |
| 30 | 10⁻⁸ | 1.173284 | 1.083729 | 1.070820 |
| 60 | 10⁻⁸ | 1.173284 | 1.083732 | 1.070818 |
| 120 | 10⁻⁸ | 1.173284 | 1.083733 | 1.070817 |
| 60 | 10⁻⁵ | 1.173301 | 1.083738 | 1.070819 |
| 60 | 10⁻¹⁰ | 1.173284 | 1.083732 | 1.070818 |

İki model arasındaki 0.005'lik fark, sayısal hatanın yüz katından büyüktür.

## 9. Sorunun ötesi
Bilinen modelden çıkarılan ek sonuçlardır; ilk kez bulunmuş sonuçlar değildir.

### 9.1 Kararlılık öncül grubu sayısından bağımsızdır
m ≥ 1 grup için (βᵢ > 0, λᵢ > 0, β = Σβᵢ) Bölüm 5'teki işlem

    H(s)(1 + τs) = −a,      H(s) = Λs + Σ βᵢ s/(s + λᵢ)       (6)

verir. Re s ≥ 0'da s + λᵢ ve 1 + τs sıfır olamaz; bu yüzden x = 0 olsaydı bütün yᵢ'ler ve z de sıfır çıkardı. Demek ki bu bölgede (6), özdeğer problemine denktir.

**İddia:** a > 0 ise (6)'nın Re s ≥ 0 bölgesinde kökü yoktur.

*İspat.* Katsayılar gerçek olduğundan Im s ≥ 0 almak yeterlidir.

- Im s = 0, s ≥ 0: sol yan ≥ 0, sağ yan < 0. Kök olamaz.
- Im s > 0, Re s ≥ 0: 0 < arg s ≤ π/2. λᵢ eklemek noktayı sağa kaydırır, 0 < arg(s + λᵢ) < arg s. Bu yüzden 0 < arg[s/(s + λᵢ)] < π/2. Λs'nin argümanı (0, π/2] aralığındadır. En az bir öncül grubu bulunduğundan toplamın gerçel ve sanal kısmı kesin pozitiftir: 0 < arg H < π/2. Ayrıca Re(1 + τs) ≥ 1 ve Im(1 + τs) > 0 olduğundan 0 < arg(1 + τs) < π/2. Çarpımın argümanı 0 ile π arasında kalır, yani sanal kısmı pozitiftir; −a gerçek olduğu için eşitlik sağlanamaz. ∎

Fiziksel okuma: nötron kinetiği ve yakıt sıcaklığı, geri beslemenin fazını 90'ar dereceden az geciktirir. Toplam gecikme 180 dereceye ulaşmadığı için geri besleme kendisini desteklemeye başlayamaz. Araya üçüncü bir gecikme girerse (ısının suya geçmesi, suyun dolaşım süresi) bu ispat geçerliliğini yitirir; gerçek reaktörlerde güç salınımları bu tür ek gecikmelerle ortaya çıkabilir.

a < 0 ise H(s)(1 + τs), s ≥ 0'da 0'dan ∞'a kesin artar ve |a| değerini tam bir kez alır: her grup sayısı için tam bir pozitif gerçek kök vardır.

![Kararlılık ve salınım](output/stability-map.png)

### 9.2 En yavaş yaklaşmayı öncüller belirler
(5)'in polinomu p(s) ise

    p(0) = aλ > 0,      p(−λ) = −λβ (1 − λτ)

λτ < 1 iken p(−λ) < 0 olur ve (−λ, 0) aralığında en az bir kök vardır. Geri besleme ne kadar güçlü olursa olsun en yavaş kip e^(−λt)'den daha yavaş söner: zaman sabiti 1/λ = 12.5 s'den uzundur. Örnekte λτ = 0.302 ve 1/|s₃| = 17.0 s.

Bu, dengeye varış süresinin alt sınırı değildir. Geri besleme güçlendikçe yavaş kipin ağırlığı azalır ve güç, hızlı kiplerle dengenin çok yakınına gelir (küçük ρ₀ basamağına yanıt):

| a/β | yavaş kipin zaman sabiti | son değişime göre ağırlığı (mutlak değer) | güç değişiminin %5 yakınına varış |
|---|---|---|---|
| 2.15 | 17.0 s | 0.224 | 25.6 s |
| 10 | 13.4 s | 0.049 | 1.6 s |
| 50 | 12.7 s | 0.010 | 0.4 s |

İkinci satırdaki ani düşüş, ağırlığın %5 sınırının altına inmesindendir; %2 sınırıyla aynı satır yaklaşık 12 s verir.

Sonuç tek öncül grubu içindir; altı grupta en uzun ömürlü öncül için 1/λ₁ ≈ 81 s'dir.

### 9.3 Salınımın koşulu
Ani nötron kipi çok hızlı olduğundan Λ → 0 alınır (ani sıçrama yaklaşımı). (5) ikinci dereceye iner:

    βτ s² + (β + a) s + aλ = 0

Örnekte kökleri −0.773 ve −0.0587; tam denklemle uyumludur. u = a/β, θ = λτ ile diskriminant negatif olur ancak ve ancak

    (1 + u)² < 4θu

Aritmetik–geometrik ortalama eşitsizliğinden (1 + u)² ≥ 4u. Demek ki θ ≤ 1 ise salınım hiçbir geri besleme gücünde olamaz. θ > 1 ise salınım şu aralıktadır:

    √θ − √(θ − 1) < √u < √θ + √(θ − 1)

**Bu yaklaşımda salınım için yakıtın ısıl zaman sabiti öncüllerin ömründen uzun olmalıdır: τ > 1/λ = 12.5 s.** İncelenen çubukta τ ≈ 4 s olduğundan koşul sağlanmaz.

Sınır: Λ → 0 yaklaşımı çok güçlü geri beslemede bozulur. Tam denklemde u yaklaşık βτ/(4Λ)'yı aşınca ani nötron kipi ile sıcaklık kipi birleşip karmaşık olur (hızlı sönen salınım). θ = 0.302 iken bu eşik Λ = 10⁻⁴ s'de u = 61, Λ = 2×10⁻⁵ s'de 307'dir. Örnekte u = 2.15'tir.

### 9.4 Sıfır güçten tam güce reaktivite farkı (power defect)
Reaktörü 300 °C'deki sıfır güçten 20 kW/m'ye çıkarmak için geri beslemenin götürdüğü reaktiviteyi telafi etmek gerekir:

    α (695.5 − 300) = 0.0119 = 1.83 β

Geri beslemesiz modelde bu değer sıfırdı: kritik reaktör her güçte kritikti. Şimdi her güce ayrı bir kontrol çubuğu konumu karşılık gelir. α gerçekte sıcaklıkla azaldığı için bu değer mertebe göstergesidir.

### 9.5 Ani kritikliğin üstü: Nordheim–Fuchs darbesi
Geri beslemesiz modelde ρ₀ > β, gücü saniyenin kesirlerinde katlar. Reaktör sıfır güçte (300 °C) iken ρ₀ > β verilsin; ρₚ = ρ₀ − β. Darbe öncüllerin bozunmasından ve ısının peletten çıkmasından çok kısa sürer; ikisi de atılır:

    n′ = ((ρₚ − αz)/Λ) n,      z′ = κ n,      κ = q′₀/(m′c)

Birinci ikinciye bölünür: dn/dz = (ρₚ − αz)/(Λκ). Başlangıç gücü ihmal edilerek

    n = (ρₚ z − αz²/2)/(Λκ)

- Güç z = ρₚ/α'da en büyüktür: n_max = ρₚ²/(2Λακ).
- Bu modelde darbe n = 0'a dönünce biter: z_son = 2ρₚ/α.

κ, başlangıç sıcaklığındaki ısı sığasıyla hesaplanır: 300 °C'de c = 290.3 J/(kg·K), m′c = 152.0 J/(m·K), κ = 131.6 K/s.

Gerçekte güç sıfıra inmez. Darbe sonunda reaktivite ρ₀ − 2ρₚ = β − ρₚ olur; ρ₀ < 2β ise bu hala pozitiftir. Güç, darbede oluşan öncüllerin beslediği bir kuyruğa geçer ve reaktör ρ = 0 olan yeni dengesine, T∞ = 300 °C + ρ₀/α'ya, yavaşça gider (ρ₀ = 1.2β için 560 °C, 1.5β için 625 °C). Formül yalnız ani darbeyi anlatır.

![Kendini söndüren darbe](output/prompt-pulse.png)

Darbenin ısınması Λ'ya bağlı değildir. Λ yalnız darbenin yüksekliğini ve süresini belirler.

| Λ (s) | ρ₀/β | n_max, formül | n_max, sayısal | ısınma, formül (K) | ısınma, sayısal (K) |
|---|---|---|---|---|---|
| 10⁻⁴ | 1.2 | 2.14 | 2.42 | 86.7 | 91.7 |
| 10⁻⁴ | 1.5 | 13.4 | 13.9 | 216.7 | 206.4 |
| 2×10⁻⁵ | 1.2 | 10.7 | 11.0 | 86.7 | 87.2 |
| 2×10⁻⁵ | 1.5 | 66.9 | 68.0 | 216.7 | 213.1 |

n, 20 kW/m'ye oranlanmıştır. Sayısal çözüm öncülleri, ısı kaybını ve c(T)'yi içerir; n = 10⁻⁶'dan, öncüller bu güçle dengedeyken başlatıldı. Isınma, darbeyi kuyruktan ayırmak için tepeden üç yarı yükseklik genişliği sonra okundu. Bu bir seçimdir: ilk satırda beş genişlik sonra 95.6 K, ikincide 200.0 K okunur. 2×10⁻⁵ s, AP1000 DCD'deki 19.8 µs'lik ani nötron ömrüne yakındır.

## 10. Belirsizlik ve sınırlar
- **α:** 2.34–3.78 pcm/K aralığında T∞ − T₀ = 42.7–26.5 K, n∞ = 1.090–1.056. Üç kök de gerçek kalır.
- **α sabit değildir;** sıcaklık arttıkça küçülür. Küçük ρ₀'da etkisi sınırlıdır, 9.4 ve 9.5'te önemlidir.
- **Etkin sıcaklık.** Rezonans yutulması yüzeye yakın bölgede daha yoğundur; Doppler etkisini belirleyen etkin sıcaklık hacim ortalamasından biraz farklıdır.
- **Su sıcaklığı sabit alındı.** PWR'de moderatör geri beslemesi de çalışma gücünde negatiftir (AP1000: en iyi kestirim 0 ile −35 pcm/°F, yani 0 ile −63 pcm/K) ve gecikmelidir. 9.1'deki ispat onu kapsamaz.
- **Gaz aralığı sabit katsayıyla** (5700 W/(m²·K)) ve taze yakıtla alındı.
- **Bozunma ısısı** gücün küçük bir bölümünü (uzun süreli çalışmada yaklaşık %6–7) saniyelerden günlere yayılan bir gecikmeyle verir; modelde yoktur ve sıçrama ile sonrasındaki sıcaklığı biraz değiştirir.
- **Darbe (9.5)** yalnız mertebe gösterir: yerel güç çok yükselir, peletin ısınması düzgün kalmaz, gaz aralığı değişir ve kılıf yüzeyinde kaynama krizi oluşabilir. Bunların hiçbiri modelde yoktur.
- **Tek öncül grubu** sürelerde yaklaşıktır; 9.1'deki kararlılık sonucu bütün gruplar için geçerlidir.

## 11. Sayısal denetim
`solve.py` her çalıştırmada şunları sınar:
- Sayısal çözümün 400 s sonunda Bölüm 3'teki dengeye vardığı.
- 9.1: 1–8 öncül grubuyla 5000 rastgele parametre takımında sistem matrisinin özdeğerleri. Negatif geri beslemede hepsi kararlı, işaret çevrilince hepsi kararsızdır.
- 9.3: salınım koşulu, 20000 rastgele (θ, u) noktasında ikinci derece denklemin kökleriyle.
- 9.5: dört darbenin formülü ve sayısal çözümü.

Metindeki öteki sayılar da (T(q′) tablosu, Bölüm 7'nin zaman tablosu, Λ = 2×10⁻⁵ s değerleri, 9.2–9.5 ve Bölüm 10) aynı çalıştırmada yazdırılır.

Doğrusal olmayan denklemler örtük Runge–Kutta (Radau) ile çözülür, bağıl tolerans 10⁻⁹. Bölüm 8'in karşılaştırması `rings.py` içindedir.

**Doğrulama düzeyi.** Sonuçlar elle türetme ve sayısal hesapla sınandı; ana sonuçlar ayrıca Lean'de ispatlandı. Deney verisiyle karşılaştırma yapılmadı; malzeme bağıntıları ve α yayımlanmış kaynaklardan alındı.

## Biçimsel ispat (Lean 4, `lean/Feedback.lean`)

Biçimsel ispat (formal proof), bilgisayarın her adımını denetlediği ispattır. Dosyada b = β, L = Λ, l = λ, k = α, r0 = ρ₀, th = θ yazılır.

```lean
-- Bölüm 3: yeni denge
theorem equilibrium {b L l k r0 T0 T n C : ℝ} (hL : 0 < L) (hk : 0 < k)
    (hn : 0 < n)
    (h1 : (r0 - k * (T - T0) - b) / L * n + l * C = 0)
    (h2 : b / L * n - l * C = 0) : T - T0 = r0 / k

-- Bölüm 9.1: sonlu sayıda öncül grubu, Re s ≥ 0'da kök yok
noncomputable def H {ι : Type*} [Fintype ι] (L : ℝ) (b l : ι → ℝ) (s : ℂ) : ℂ :=
  L * s + ∑ i, (b i : ℂ) * s / (s + l i)
theorem char_no_root {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) {tau a : ℝ}
    (ht : 0 < tau) (ha : 0 < a) {s : ℂ} (hs : 0 ≤ s.re) :
    H L b l s * (1 + tau * s) ≠ -a

-- Doğrusal sistemin kendisi: her özdeğerin gerçel kısmı negatif
theorem eigen_stable {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) {tau k K : ℝ}
    (ht : 0 < tau) (hk : 0 < k) (hK : 0 < K)
    {s x z : ℂ} {y : ι → ℂ}
    (hne : ¬ (x = 0 ∧ z = 0 ∧ ∀ i, y i = 0))
    (e1 : L * s * x = -(∑ i, (b i : ℂ)) * x + ∑ i, (b i : ℂ) * y i - k * z)
    (e2 : ∀ i, s * y i = l i * (x - y i))
    (e3 : tau * s * z = K * x - z) : s.re < 0

-- Pozitif geri besleme: tam bir pozitif gerçek kök
theorem unstable_of_neg {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) {tau a : ℝ}
    (ht : 0 < tau) (ha : a < 0) :
    ∃! w : ℝ, 0 < w ∧
      (L * w + ∑ i, b i * w / (w + l i)) * (1 + tau * w) = -a

-- Bölüm 9.2: tek grup, (−λ, 0) aralığında kök
def P (b L l tau a w : ℝ) : ℝ :=
  L * tau * w ^ 3 + (L + (b + L * l) * tau) * w ^ 2 + (b + L * l + a) * w + a * l
theorem P_at_neg_l (b L l tau a : ℝ) : P b L l tau a (-l) = -(l * b * (1 - l * tau))
theorem slow_root {b L l tau a : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (ht : 0 < tau) (ha : 0 < a) (h : l * tau < 1) :
    ∃ w, -l < w ∧ w < 0 ∧ P b L l tau a w = 0

-- Bölüm 9.3: salınım koşulu (Λ → 0)
theorem osc_iff {b : ℝ} (hb : 0 < b) (a l tau : ℝ) :
    (b + a) ^ 2 - 4 * (b * tau) * (a * l) < 0 ↔
      (1 + a / b) ^ 2 < 4 * (l * tau) * (a / b)
theorem no_osc {th u : ℝ} (hu : 0 < u) (h : th ≤ 1) :
    ¬ (1 + u) ^ 2 < 4 * th * u
theorem osc_range {th u : ℝ} (hu : 0 < u) (h : 1 < th) :
    (1 + u) ^ 2 < 4 * th * u ↔
      Real.sqrt th - Real.sqrt (th - 1) < Real.sqrt u ∧
      Real.sqrt u < Real.sqrt th + Real.sqrt (th - 1)

-- Bölüm 9.5: Nordheim–Fuchs darbesinin açık çözümü (p = ρ₀ − β, c = κ)
noncomputable def z (p L k t : ℝ) : ℝ := p / k * (1 + Real.tanh (p * t / (2 * L)))
noncomputable def n (p L k c t : ℝ) : ℝ :=
  p ^ 2 / (2 * L * k * c) / Real.cosh (p * t / (2 * L)) ^ 2
theorem pulse_n {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) (t : ℝ) :
    HasDerivAt (n p L k c) ((p - k * z p L k t) / L * n p L k c t) t
theorem pulse_z {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) (t : ℝ) :
    HasDerivAt (z p L k) (c * n p L k c t) t
theorem pulse_max {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) (t : ℝ) :
    n p L k c t ≤ p ^ 2 / (2 * L * k * c)
theorem pulse_max_at_zero {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) :
    n p L k c 0 = p ^ 2 / (2 * L * k * c)
theorem pulse_start {p L k : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) :
    Filter.Tendsto (z p L k) Filter.atBot (nhds 0)
theorem pulse_end {p L k : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) :
    Filter.Tendsto (z p L k) Filter.atTop (nhds (2 * p / k))
```

9.5'teki n(z) bağıntısının zamana bağlı açık çözümü, tepe t = 0'a alınarak

    z(t) = (ρₚ/α) (1 + tanh(ρₚt/(2Λ))),      n(t) = n_max / cosh²(ρₚt/(2Λ))

biçimindedir; `pulse_n` ve `pulse_z` bunun iki denklemi sağladığını gösterir.

**Kapsam.** Lean dosyası fiziksel modelin türetilmesini değil, modelden çıkan sonuçları ispatlar:

- `eigen_stable` Bölüm 4'teki doğrusal sistemin çok gruplu hali içindir. Doğrusallaştırma adımı Lean'de yoktur; sonuç yerel kararlılıktır.
- `slow_root` kökün varlığını gösterir; tek grup içindir ve doğrudan (5) polinomu üzerinden ispatlanır. (5)'in doğrusal sistemden türetilmesi Bölüm 5'tedir.
- `unstable_of_neg` pozitif kökü karakteristik denklem (6) düzeyinde gösterir; bu köke karşılık gelen özvektör Lean'de kurulmaz.
- `osc_iff`, Λ → 0'daki ikinci derece denklemin diskriminantı içindir. Bu yaklaşımın hatası ve 9.3'teki ikinci eşik Lean'de yoktur.
- `pulse_*` teoremleri öncüllerin ve ısı kaybının atıldığı model içindir. Verilen z(t) ve n(t)'nin denklemleri sağladığını, tepe değerini ve sıcaklığın iki uçtaki limitini gösterir; çözümün tekliğini göstermez.
- Sayısal değerler, yakıt çubuğu eğrisi ve Bölüm 8 Lean'de yoktur.

Bütün teoremler yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. Sürümler: Lean 4.36.0, Mathlib v4.36.0.

## Çalıştırma

```
python solve.py            # PNG'ler + GIF
python solve.py --no-gif   # yalnızca PNG'ler
python rings.py            # Bölüm 8: halkalı model ve yakınsama

cd lean && lake exe cache get && lake build
```

Gerekenler: numpy, scipy, matplotlib. Klasör ayrı indirilirse depo kökündeki `common/` de gerekir. T(q′) eğrisi `solve.py` içinde yeniden hesaplanır, yakıt çubuğu deposu gerekmez.

## Kaynaklar
- AP1000 Design Control Document, Rev. 16, Tablo 4.3-2 (Doppler ve moderatör katsayıları, ani nötron ömrü). https://www.nrc.gov/docs/ml0715/ml071580897.pdf
- NRC HRTD, Westinghouse Technology Systems Manual, Bölüm 2.1 (yakıt sıcaklık katsayısı). https://www.nrc.gov/docs/ml1122/ml11223a207.pdf
- J. K. Fink, "Thermophysical properties of uranium dioxide", Journal of Nuclear Materials 279 (2000) 1–18 (ısı sığası bağıntısı).
- IAEA-TECDOC-1496, *Thermophysical properties database of materials for light water reactors and heavy water reactors* (UO₂ iletkenliği). https://www-pub.iaea.org/MTCD/Publications/PDF/te_1496_web.pdf
- PNNL-29728, *MatLib-1.0: Nuclear Material Properties Library* (kılıf iletkenliği). https://www.nrc.gov/docs/ML2009/ML20099A090.pdf
- themakinaci, fuel-rod-thermal-stress-fea (T(q′) eğrisi) ve math-physics/physics/nuclear/point-kinetics.

---

**English summary.** Point reactor kinetics coupled to a lumped fuel temperature with Doppler feedback ρ = ρ₀ − α(T − T₀). For a PWR fuel rod at 20 kW/m and a step ρ₀ = 0.001, the fuel settles ρ₀/α = 33.3 K higher and the power at 1.071 times its initial value, after a peak of 1.174. The equilibrium is locally stable for all positive parameters and any number of delayed-neutron groups; with positive feedback it is always unstable. In the prompt-jump limit, damped oscillation requires a fuel time constant longer than the precursor lifetime, which the rod studied here does not have. The Nordheim–Fuchs pulse is compared with the numerical solution. The lumped fuel model is checked against a 60-ring heat conduction model (largest difference in power 0.005). Coolant temperature is fixed, so moderator feedback is not included. The equilibrium, the stability result for any number of groups, the instability with positive feedback, the slow root, the oscillation condition and the pulse solution are formally proved in Lean 4 with Mathlib. No comparison with experiment is made. License: code MIT, other content CC BY 4.0.
