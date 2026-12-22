# M, X, W dizileri (Oxford MAT 2009, Soru 7)

![M, X, W dizileri](output/oxford-mat-2009-q7.png)

Kaynak: University of Oxford, Mathematics Admissions Test (MAT), 4 Kasım 2009, Soru 7 (yalnızca Bilgisayar Bilimleri adaylarına). MAT Oxford'un Matematik ve Bilgisayar Bilimleri bölümlerine 2007–2025 arasında uyguladığı giriş sınavıdır. Soru aşağıda kendi cümlelerimizle yeniden yazılmıştır. Orijinal soru kitapçığı ve resmi çözümler Oxford'un [MAT sayfasında](https://www.maths.ox.ac.uk/r/mat) yer alır.

## Problem

M, X ve W harflerinden oluşan dizilerde M ile W hiçbir yerde yan yana gelemiyorsa diziye geçerli (valid) denir. Örneğin M, XMXW ve XMMXW geçerlidir, MW ve XWMX geçerli değildir.

(i) Uzunluğu 1 olan 3 geçerli dizi vardır. Uzunluğu 2 olan tüm geçerli dizileri listeleyin.

(ii) g(n) uzunluğu n olan geçerli dizilerin sayısı olsun. m(n), x(n), w(n) sırasıyla M, X, W ile başlayan, uzunluğu n olan geçerli dizilerin sayısıdır. Şunları gerekçelendirin:

$$m(n) = w(n), \qquad m(n) = m(n-1) + x(n-1), \qquad x(n) = 2m(n-1) + x(n-1) \qquad (n > 1)$$

g(n)'yi m(n) ve x(n) cinsinden yazın, g(3)'ü hesaplayın ve g(4) = 41 olduğunu doğrulayın.

(iii) Bir dizi ters çevrilip içindeki M'ler W'ye, W'ler M'ye çevrildiğinde aynı kalıyorsa diziye yansımalı (reflexive) denir. Örneğin MXW, WXXM ve XWXMX yansımalıdır, MXM ve XMXX değildir. r(n) uzunluğu n olan geçerli ve yansımalı dizilerin sayısıdır. Uzunluğu tek olan yansımalı bir dizinin ortadaki harfi ne olmalıdır? Gerekçelendirin. Buradan

$$r(n) = \begin{cases} x\left(\frac{n+1}{2}\right) & n \text{ tek} \cr x\left(\frac{n}{2}\right) & n \text{ çift} \end{cases}$$

olduğunu gösterin.

## Çözüm

### (i)

3 × 3 = 9 iki harfli dizi vardır. Bunlardan yalnızca MW ve WM geçersizdir. Geçerli 7 dizi: MM, MX, XM, XX, XW, WX, WW.

### (ii)

**m(n) = w(n):** Geçerli bir dizide bütün M'leri W'ye, W'leri M'ye çevirmek yine geçerli bir dizi verir: M–W ve W–M komşulukları yalnızca birbirine dönüşür, başka hiçbir harf çifti bunlara dönüşmez. Bu çevirme kendi kendisinin tersidir, dolayısıyla M ile başlayan geçerli diziler ile W ile başlayan geçerli diziler arasında birebir ve örten bir eşleme (bijection) kurar.

**m(n) = m(n−1) + x(n−1):** M ile başlayan bir dizide ikinci harf W olamaz, yani M veya X olur. İlk harf çıkarılınca geriye M veya X ile başlayan n−1 uzunluklu geçerli bir dizi kalır. Tersine böyle bir dizinin başına M eklemek her zaman geçerli bir dizi verir.

**x(n) = 2m(n−1) + x(n−1):** X her harfin yanına gelebilir. X'ten sonra n−1 uzunluklu herhangi bir geçerli dizi gelebilir: m(n−1) + x(n−1) + w(n−1) = 2m(n−1) + x(n−1).

**g(n):** Her dizi tam olarak bir harfle başlar: g(n) = m(n) + x(n) + w(n) = 2m(n) + x(n).

n ≥ 2 için x(n) = 2m(n−1) + x(n−1) = g(n−1). Yani X ile başlayan dizilerin sayısı, uzunluğu bir eksik olan bütün geçerli dizilerin sayısıdır.

| n | m(n) | x(n) | g(n) = 2m(n) + x(n) |
|---|---|---|---|
| 1 | 1 | 1 | 3 |
| 2 | 1 + 1 = 2 | 2·1 + 1 = 3 | 7 |
| 3 | 2 + 3 = 5 | 2·2 + 3 = 7 | 17 |
| 4 | 5 + 7 = 12 | 2·5 + 7 = 17 | 41 |

g(3) = 17 ve g(4) = 2·12 + 17 = 41.

### (iii)

**Ortadaki harf:** Tek uzunluklu bir dizi ters çevrildiğinde ortadaki harf yerinde kalır, sonra M ile W yer değiştirir. Dizinin değişmemesi için ortadaki harfin bu değişimde aynı kalması gerekir. Bu yalnızca X için doğrudur.

**Çift uzunluk, n = 2k:** Yansımalı bir dizi ikinci yarısıyla belirlenir. Tüm dizi geçerli olduğundan ikinci yarı da geçerlidir. İlk yarı, ikinci yarının ters çevrilip M–W değiştirilmiş halidir. Ortada yan yana gelen iki harf, ikinci yarının ilk harfi h ve onun dönüştürülmüş hali h' olur. h = M ise h' = W ve tersi, bu durumda dizi geçersizdir. Dolayısıyla ikinci yarı X ile başlamak zorundadır. Tersine X ile başlayan k uzunluklu geçerli bir diziyi ikinci yarı yapıp ilk yarıyı onun ters çevrilip M–W değiştirilmiş hali olarak kurarsak dizi yansımalıdır, çünkü bu dönüşüm kendi kendisinin tersidir. Dizi geçerlidir de: İlk yarı da geçerlidir ve ortada XX vardır. Sayı: r(2k) = x(k).

**Tek uzunluk, n = 2k − 1:** Ortadaki harf X'tir. Ortadaki X ile birlikte sağ taraf X ile başlayan k uzunluklu bir dizidir. Sol taraf ortadaki X ile birlikte, sağ tarafın ters çevrilip M–W değiştirilmiş halidir, dolayısıyla sağ taraf geçerliyse sol taraf da geçerlidir. Her yan yana harf çifti ya sol tarafta ya sağ tarafta yer alır, yani tüm dizinin geçerliliği sağ tarafın geçerliliğine denktir. Sayı: r(2k − 1) = x(k), yani r(n) = x((n+1)/2).

## Ek: dizilerin içinden çıkan √2

### Tek diziye indirgenmiş yineleme bağıntısı

Yineleme bağıntısı (recurrence relation) tek bir sayı dizisine indirgenebilir. x(n) = g(n−1) olduğundan, n ≥ 3 için 2m(n−1) = g(n−1) − g(n−2) ve:

$$g(n) = 2m(n-1) + 2g(n-2) + g(n-1) = 2g(n-1) + g(n-2), \qquad g(1) = 3,\ g(2) = 7$$

Aynı yineleme m(n) için de geçerlidir (n ≥ 3): (ii)'deki bağıntılardan x(n−2) = m(n−1) − m(n−2), buradan m(n) = 2m(n−1) + m(n−2), m(1) = 1, m(2) = 2. Sayı dizileri: g = 3, 7, 17, 41, 99, 239, …; m = 1, 2, 5, 12, 29, 70, … (Pell sayıları).

### Kapalı form

Kapalı form (closed form) için karakteristik denklem (characteristic equation) t² = 2t + 1'dir, kökleri 1 ± √2'dir. Başlangıç değerleriyle, n ≥ 1 için:

$$g(n) = \frac{(1+\sqrt{2})^{n+1} + (1-\sqrt{2})^{n+1}}{2}, \qquad m(n) = \frac{(1+\sqrt{2})^{n} - (1-\sqrt{2})^{n}}{2\sqrt{2}}$$

### Pell özdeşliği ve √2 yaklaşımları

(1+√2)(1−√2) = −1 kullanılarak n ≥ 1 için:

$$g(n)^2 - 2\thinspace m(n+1)^2 = (-1)^{n+1}$$

Bu ifade n tek iken Pell denklemi (x² − 2y² = 1), n çift iken negatif Pell denklemi (x² − 2y² = −1) biçimindedir. Her iki tarafı m(n+1)² ile bölünce:

$$\left|\frac{g(n)}{m(n+1)} - \sqrt{2}\right| = \frac{1}{m(n+1)^2 \left(\frac{g(n)}{m(n+1)} + \sqrt{2}\right)} \to 0$$

g(n)/m(n+1) = 3/2, 7/5, 17/12, 41/29, 99/70, … √2'nin sürekli kesir yakınsaklarıdır (continued fraction convergents; √2 = [1; 2, 2, 2, …]). Bu yakınsakların pay ve paydaları pₖ = 2pₖ₋₁ + pₖ₋₂, qₖ = 2qₖ₋₁ + qₖ₋₂ yinelemelerini p₀ = 1, p₁ = 3, q₀ = 1, q₁ = 2 başlangıcıyla sağlar; buradan p₂ = 7, q₂ = 5. p₁, p₂ ve q₁, q₂ değerleri g(1), g(2) ve m(2), m(3) ile örtüştüğü ve yineleme bağıntıları aynı olduğu için n ≥ 1'de g(n)/m(n+1) = pₙ/qₙ olur. İlk yakınsak p₀/q₀ = 1/1 listede 3/2'den önce gelir.

### Aynı seviyede okunuş

n ≥ 2 için x(n) = g(n−1) olduğundan g(n−1)/m(n) = x(n)/m(n). Özdeşlik n yerine n−1 yazılarak x(n)² − 2m(n)² = (−1)ⁿ biçimini alır (n = 1'de doğrudan 1 − 2 = −1). Yani n uzunluklu dizilerde X ile başlayanların sayısının M ile başlayanların sayısına oranı √2'ye gider: 1/1, 3/2, 7/5, 17/12, 41/29, 99/70, …

## Animasyon

Ağaç her seviyede geçerli dizileri dallandırır. Yasak dallar (MW, WM) kırmızı kesik çizgiyle görünüp söner. M ile ve X ile başlayan alt ağaçlar hafif tonla ayrılır, en alt satırdaki yapraklar köşeli parantezle sayılır: m(n) ve x(n). Ağaç n = 4'te durur (41 yaprak). Ardından aynı seviyedeki x(n)/m(n) kesirleri sayı doğrusuna iner. Kesirler √2'nin bir sağına bir soluna düşer, bu özdeşlikteki (−1)ⁿ işaretidir. Kesirler yaklaştıkça kamera √2 çevresine ×500'e kadar yakınlaşır. 41/29 ve 99/70 ağaçta değil, yineleme bağıntısından gelir.

Animasyon soruyu ekranda yazılı olarak verir, (i) ve (ii) şıklarına ve √2 bağlantısına odaklanır. (iii) şıkkı yalnızca yukarıdaki yazılı çözümde yer alır.

![Animasyon](output/oxford-mat-2009-q7.gif)

## Sayısal kontrol

`solve.py` sayıları iki ayrı yoldan hesaplar: n = 8'e kadar 3ⁿ dizinin hepsini tek tek sayarak ve yineleme bağıntılarıyla. İkisi uyuşmazsa veya Pell özdeşliği n = 11'e kadar sağlanmazsa görsel üretilmez.

```
 n      g      m      x   tam sayim (g,m,x,w)
 1      3      1      1   (3, 1, 1, 1)
 2      7      2      3   (7, 2, 3, 2)
 3     17      5      7   (17, 5, 7, 5)
 4     41     12     17   (41, 12, 17, 12)
 5     99     29     41   (99, 29, 41, 29)
 6    239     70     99   (239, 70, 99, 70)
 7    577    169    239   (577, 169, 239, 169)
 8   1393    408    577   (1393, 408, 577, 408)
```

## Biçimsel ispat (Lean 4, `lean/MatQ7.lean`)

Biçimsel ispat (formal proof), bilgisayarın her adımını denetlediği ispattır. Lean'de indis 0'dan başlar: Lean'deki n, problemdeki n + 1 uzunluğuna karşılık gelir. m, x ve g (ii)'deki yinelemelerle tanımlanır, diziler `Fin (n + 1) → Harf` fonksiyonlarıdır.

```lean
theorem count_g (n : ℕ) :
    (Finset.univ.filter (fun w : Fin (n + 1) → Harf => gecerli w)).card = g n

theorem count_m (n : ℕ) :
    (Finset.univ.filter (fun w : Fin (n + 1) → Harf =>
        gecerli w ∧ w 0 = .M)).card = m n

theorem g_rec (n : ℕ) : g (n + 2) = 2 * g (n + 1) + g n
theorem m_rec (n : ℕ) : m (n + 2) = 2 * m (n + 1) + m n
theorem x_eq_g (n : ℕ) : x (n + 1) = g n
theorem pell (n : ℕ) : (x n : ℤ) ^ 2 - 2 * (m n : ℤ) ^ 2 = (-1) ^ (n + 1)

theorem ratio_tendsto :
    Filter.Tendsto (fun n => (x n : ℝ) / (m n : ℝ)) Filter.atTop
      (nhds (Real.sqrt 2))
```

`count_g` ve `count_m` her n için geçerli dizileri tek tek sayan kümenin büyüklüğünün yinelemeyle tanımlanan sayıya eşit olduğunu ispatlar. Yani (ii) şıkkındaki sayma, yalnızca küçük n'ler için hesaplanarak değil, bütün uzunluklar için biçimsel olarak ispatlanmıştır. `pell` ve `ratio_tendsto` √2 bölümünü kapsar.

Bütün teoremler yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. İspatlanmayanlar: (iii) şıkkındaki yansımalı dizilerin sayısı, kapalı form ve kesirlerin sürekli kesir yakınsakları olduğu iddiası. Bunlar yalnızca yukarıdaki yazılı çözümde yer alır.

Sürümler: Lean 4.36.0, Mathlib v4.36.0.

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG

cd lean && lake exe cache get && lake build
```

---

**English.** Oxford MAT 2009, Question 7 (Computer Science applicants), restated in our own words: count sequences of the letters M, X, W in which M and W are never adjacent. With g(n) the number of valid sequences of length n and m(n), x(n) those starting with M, X, the recurrences m(n) = m(n−1) + x(n−1), x(n) = g(n−1), g(n) = 2m(n) + x(n) give g = 3, 7, 17, 41, 99, … and g(n) = 2g(n−1) + g(n−2). The ratio x(n)/m(n) runs through the continued fraction convergents of √2 (1/1, 3/2, 7/5, 17/12, 41/29, …) because x(n)² − 2m(n)² = (−1)ⁿ. `solve.py` checks the counts by exhaustive enumeration and animates the counting tree and the convergents. `lean/MatQ7.lean` formally proves, for every length, that the number of valid sequences equals g and that those starting with M number m, together with the recurrences, the Pell identity and the limit x(n)/m(n) → √2. Part (iii) (reflexive sequences) is solved in the text only.
