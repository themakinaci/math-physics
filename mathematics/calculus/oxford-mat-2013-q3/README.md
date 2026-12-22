# Kübik eğrinin altındaki alan (Oxford MAT 2013, Soru 3)

![Kübik eğrinin altındaki alan](output/oxford-mat-2013-q3.png)

Kaynak: University of Oxford, Mathematics Admissions Test (MAT), 6 Kasım 2013, Soru 3 (Matematik, Matematik ve İstatistik, Matematik ve Felsefe, Matematik ve Bilgisayar Bilimleri adaylarına). Sınav o yıl Oxford ve Imperial College London adına ortak uygulandı. Soru aşağıda kendi cümlelerimizle yeniden yazılmıştır. Orijinal soru kitapçığı ve resmi çözümler Oxford'un [MAT sayfasında](https://www.maths.ox.ac.uk/r/mat) yer alır.

## Problem

0 < k < 2 olsun. y = f_k(x) = x(x − k)(x − 2) eğrisi x eksenini 0, k ve 2'de keser. A(k), eğri ile x ekseni arasında 0 ≤ x ≤ 2 aralığında kalan toplam alandır.

(i) A(k)'yi, değerlerini hesaplamadan, iki integralle yazın.

(ii) A(k)'nin k'ye göre derecesi en fazla 4 olan bir polinom olduğunu açıklayın (A(k)'yi açıkça hesaplamak gerekmez).

(iii) Her t için f_k(1 + t) = −f_{2−k}(1 − t) olduğunu doğrulayın.

(iv) y = f_k(x) grafiği hangi dönüşümle y = f_{2−k}(x) grafiğine gider? Buradan A(k) = A(2 − k) olduğunu çıkarın.

(v) A(k) = a(k − 1)⁴ + b(k − 1)² + c olacak şekilde a, b, c sabitlerinin var olduğunu açıklayın (sabitleri hesaplamak gerekmez).

## Çözüm

### (i)

0 < x < k aralığında x > 0, x − k < 0 ve x − 2 < 0 olduğundan f_k(x) > 0. k < x < 2 aralığında x − k > 0 olur ve f_k(x) < 0. Eksenin altındaki parçanın integrali negatif çıktığı için çıkarılır:

$$A(k) = \int_0^k f_k(x)\thinspace dx - \int_k^2 f_k(x)\thinspace dx$$

### (ii)

f_k(x) = x³ − (k + 2)x² + 2kx. Bir ilkel fonksiyonu (antiderivative):

$$F(x) = \frac{x^4}{4} - \frac{(k+2)x^3}{3} + kx^2$$

x⁴'ün katsayısı k'den bağımsız, x³ ve x²'nin katsayıları k'de en fazla birinci derecedir. x = k konunca terimler k'ye göre sırasıyla 4., 4. ve 3. dereceden ifadeler verir. Sabit sınırlarda F(0) ve F(2) k'de en fazla birinci derecedir. Bu yüzden A(k) = 2F(k) − F(0) − F(2), k'ye göre derecesi en fazla 4 olan bir polinomdur. Açık hesap F(k) = −k⁴/12 + k³/3, F(2) = 4k/3 − 4/3, F(0) = 0 ile:

$$A(k) = -\frac{k^4}{6} + \frac{2k^3}{3} - \frac{4k}{3} + \frac{4}{3}$$

### (iii)

f_k(1 + t) = (1 + t)(1 + t − k)(t − 1) ve f_{2−k}(1 − t) = (1 − t)(k − 1 − t)(−(1 + t)). Buradan −f_{2−k}(1 − t) = (1 + t)(1 − t)(k − 1 − t) = (1 + t)(t − 1)(1 + t − k) = f_k(1 + t).

### (iv)

(iii), y = f_k(x) grafiğindeki (1 + t, y) noktasının y = f_{2−k}(x) grafiğindeki (1 − t, −y) noktasına gittiğini söyler. Bu, (1, 0) noktası etrafında 180° dönmedir (half-turn rotation). Eşdeğer olarak önce x = 1 doğrusuna, sonra x eksenine göre yansımadır. Dönme alanı korur, x eksenini ve [0, 2] aralığını kendine götürür. Bu yüzden A(k) = A(2 − k).

### (v)

(ii)'den A(k) en fazla 4. dereceden bir polinom olduğu için k − 1'in kuvvetleriyle yazılabilir: A(k) = a(k − 1)⁴ + d(k − 1)³ + b(k − 1)² + e(k − 1) + c. A(2 − k)'de k − 1 yerine −(k − 1) gelir ve tek kuvvetlerin işareti değişir. A(k) = A(2 − k) eşitliği 0 < k < 2 aralığındaki sonsuz çoklukta k için sağlandığından iki polinomun katsayıları eşittir: d = −d ve e = −e, yani d = e = 0. Açık değerler:

$$A(k) = -\frac{(k-1)^4}{6} + (k-1)^2 + \frac{1}{2}, \qquad a = -\frac{1}{6},\ b = 1,\ c = \frac{1}{2}$$

## Ek: en küçük alan ve üst sınır

u = k − 1 ile A = −u⁴/6 + u² + 1/2 ve dA/du = u(2 − 2u²/3). −1 < u < 1 aralığında tek kök u = 0, türev u < 0'da negatif, u > 0'da pozitif. Ayrıca

$$A - \frac{1}{2} = u^2\left(1 - \frac{u^2}{6}\right) \ge 0, \qquad \frac{4}{3} - A = \frac{(1 - u^2)(5 - u^2)}{6} \ge 0$$

En küçük alan k = 1'de A(1) = 1/2: eğri bu durumda (1, 0) noktasına göre merkezi simetriktir. k → 0 veya k → 2 iken A → 4/3: iki kök birleşir ve eğri o noktada x eksenine teğet olur. 0 < k < 2 açık aralığında en büyük alan yoktur; 4/3 değerine yalnızca [0, 2] kapalı aralığının uçlarında ulaşılır.

## Animasyon

Üstte y = f_k(x) eğrisi; eksenin üstündeki ve altındaki parçalar iki ayrı tonla taranır. Soluk kesik eğri y = f_{2−k}(x)'tir. f_k'nin tepe noktası ile f_{2−k} üzerindeki karşılığı (1, 0)'dan geçen ince bir çizgiyle bağlanır, ilişkinin 180° dönme olduğu böyle görülür. Altta A(k) grafiği: Tam eğri soluk durur, dolu nokta k'yi, boş nokta 2 − k'yi izler ve ikisi aynı yükseklikte kalır. k, 0.15'ten 1.85'e ilerler ve k = 1'de kısa bir süre durur. Bu anda iki eğri çakışır ve alan en küçük değerine iner.

![Animasyon](output/oxford-mat-2013-q3.gif)

## Sayısal kontrol

`solve.py` alanı iki ayrı yoldan hesaplar: |f_k| fonksiyonunun [0, 2] üzerindeki sayısal integrali ve kapalı formül. Ayrıca (iii)'teki özdeşliği rastgele seçilen 200 (k, t) çiftinde dener ve A(k) = A(2 − k) eşitliğini kontrol eder. Biri tutmazsa görsel üretilmez.

```
    k    sayisal      formul      A(2-k)
 0.00  1.333333  1.333333  1.333333
 0.15  1.135499  1.135499  1.135499
 0.30  0.949983  0.949983  0.949983
 0.50  0.739583  0.739583  0.739583
 0.73  0.572014  0.572014  0.572014
 1.00  0.500000  0.500000  0.500000
 1.27  0.572014  0.572014  0.572014
 1.50  0.739583  0.739583  0.739583
 1.70  0.949983  0.949983  0.949983
 1.85  1.135499  1.135499  1.135499
 2.00  1.333333  1.333333  1.333333
```

## Biçimsel ispat (Lean 4, `lean/MatQ3.lean`)

Biçimsel ispat (formal proof), bilgisayarın her adımını denetlediği ispattır. Alan baştan mutlak değerin integrali olarak tanımlanır; iki integralin farkı biçimi tanım olarak alınmaz, (i) şıkkı olarak ayrıca ispatlanır.

```lean
def f (k x : ℝ) : ℝ := x * (x - k) * (x - 2)
noncomputable def A (k : ℝ) : ℝ := ∫ x in (0:ℝ)..2, |f k x|

theorem rotation (k t : ℝ) : f k (1 + t) = -f (2 - k) (1 - t)
theorem area_eq_sub_integrals {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) :
    A k = (∫ x in (0:ℝ)..k, f k x) - ∫ x in k..2, f k x
theorem area_formula {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) :
    A k = -(k - 1) ^ 4 / 6 + (k - 1) ^ 2 + 1 / 2
theorem area_symm (k : ℝ) : A k = A (2 - k)
theorem area_ge_half {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) : 1 / 2 ≤ A k
theorem area_eq_half_iff {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) : A k = 1 / 2 ↔ k = 1
theorem area_le_four_thirds {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) : A k ≤ 4 / 3
theorem area_eq_four_thirds_iff {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) :
    A k = 4 / 3 ↔ k = 0 ∨ k = 2
```

`area_eq_sub_integrals` (i) şıkkını, `rotation` (iii) şıkkını, `area_formula` (ii) ve (v) şıklarının açık sonucunu ispatlar. `area_symm` formülü kullanmaz: x ↦ 2 − x değişken değiştirmesi ve `rotation` ile, yani (iv)'teki 180° dönme fikriyle ispatlanır ve her gerçel k için geçerlidir. Son dört teorem [0, 2] kapalı aralığında ekteki en küçük değeri ve 4/3 üst sınırını eşitlik durumlarıyla kapsar. Yardımcı olarak f_k'nin [0, k]'de negatif olmadığı ve [k, 2]'de pozitif olmadığı da ispatlanmıştır (`f_nonneg`, `f_nonpos`).

Bütün teoremler yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. Sürümler: Lean 4.36.0, Mathlib v4.36.0.

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG

cd lean && lake exe cache get && lake build
```

---

**English.** Oxford MAT 2013, Question 3, restated in our own words: for 0 < k < 2, A(k) is the total area between y = f_k(x) = x(x − k)(x − 2) and the x-axis on [0, 2]. Splitting at the middle root gives A(k) = ∫₀ᵏ f_k − ∫ₖ² f_k, a polynomial of degree at most 4 in k. The identity f_k(1 + t) = −f_{2−k}(1 − t) says that a half-turn about (1, 0) maps one graph onto the other, so A(k) = A(2 − k), and the odd powers of (k − 1) vanish: A(k) = −(k − 1)⁴/6 + (k − 1)² + 1/2. The area is smallest at k = 1 (1/2) and tends to 4/3 at the endpoints. `solve.py` checks the formula against numerical integration and animates the curve and A(k). `lean/MatQ3.lean` formally proves, with the area defined as ∫₀² |f_k|, the two-integral form, the closed formula, the symmetry A(k) = A(2 − k) for every real k via the half-turn and a change of variables (without using the formula), and the bounds 1/2 ≤ A(k) ≤ 4/3 on [0, 2] with their equality cases.
