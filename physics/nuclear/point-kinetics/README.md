# Nokta reaktör kinetiği: gecikmiş nötronlar ve kararlılık

![Nokta reaktör kinetiği](output/point-kinetics.png)

## Soru
Kritik ve durağan bir reaktöre t = 0 anında sabit ρ reaktivitesi verilir. Nötron nüfusu zamanla nasıl değişir ve gecikmiş nötronlar bu değişimin hızını nasıl belirler?

## 1. Model
n(t) başlangıç değerine oranlanmış nötron nüfusu, C(t) aynı ölçekte gecikmiş nötron öncüllerinin nüfusudur. Tek öncül grubu alınır:

    dn/dt = ((ρ − β)/Λ) n + λ C
    dC/dt = (β/Λ) n − λ C

- ρ = (k − 1)/k : reaktivite
- β : gecikmiş nötron kesri (etkin kesir β_eff ile aynı alınır)
- Λ : ani nötron üretim süresi
- λ : öncül bozunma sabiti

Varsayımlar: Akının uzaysal biçimi değişmez, dış kaynak yoktur, ρ basamak biçimindedir, sıcaklık geri beslemesi yoktur. β, Λ ve λ pozitiftir, β < 1. ρ her işareti alabilir, ρ < 1.

Örnek değerler: β = 0.0065, Λ = 10⁻⁴ s, λ = 0.08 s⁻¹.

## 2. Başlangıç koşulu
t < 0 için ρ = 0 ve türevler sıfırdır. İkinci denklemden

    n(0) = 1,   C(0) = β/(λΛ) = 812.5

Durağan durumda öncül nüfusu nötron nüfusunun 812.5 katıdır.

## 3. Karakteristik denklem
n, C ~ exp(ωt) yazılırsa

    (ω − (ρ − β)/Λ)(ω + λ) − λβ/Λ = 0
    Λω² + (β − ρ + λΛ) ω − λρ = 0

Kökler ω₁ > ω₂. Denklem Λ'ya bölünürse diskriminantı, a = (ρ − β)/Λ olmak üzere

    (a + λ)² + 4λβ/Λ > 0

olduğundan kökler her ρ için gerçek ve farklıdır; çözüm salınmaz.

Aynı polinom C yok edilerek de bulunur. Birinci denklemden λC = dn/dt − ((ρ − β)/Λ) n. Birinci denklemin türevi alınıp dC/dt yerine ikinci denklem, sonra λC yerine bu ifade yazılırsa

    d²n/dt² = ((ρ − β)/Λ) dn/dt + (λβ/Λ) n − λ [dn/dt − ((ρ − β)/Λ) n]
    Λ d²n/dt² + (β − ρ + λΛ) dn/dt − λρ n = 0

## 4. Kararlılık
Kökler toplamı ve çarpımı:

    ω₁ + ω₂ = (ρ − β)/Λ − λ,   ω₁ω₂ = −λρ/Λ

- ρ < 0: çarpım pozitif, toplam negatiftir. İki kök de negatiftir ve her çözüm sıfıra gider.
- ρ = 0: kökler 0 ve −(β/Λ + λ) olur. Nüfus sınırlı kalır, sabit bir değere yaklaşır.
- ρ > 0: çarpım negatiftir ve ω₁ > 0 olur. Bölüm 2'deki başlangıç koşulunda A₁ > 0 olduğundan (Bölüm 5) nüfus sınırsız büyür.

Kararlılık sınırı ρ = 0'dır. β bu sınırın yerini değil, sınırın ötesindeki büyümenin hızını belirler.

## 5. Tam çözüm
n(0) = 1 ve n'(0) = (ρ − β)/Λ + β/Λ = ρ/Λ koşullarıyla

    n(t) = A₁ exp(ω₁t) + A₂ exp(ω₂t)
    A₁ = (ρ/Λ − ω₂)/(ω₁ − ω₂),   A₂ = 1 − A₁

## 6. Örnek: ρ = 0.001
    ω₁ = 0.014521 s⁻¹,   ω₂ = −55.09 s⁻¹,   A₁ = 1.1812

İkinci terim 1/|ω₂| = 0.018 s ölçeğinde söner. Bu kısa sürede nüfus yaklaşık

    β/(β − ρ) = 1.1818

katına çıkar (ani sıçrama). Sonraki artış T = 1/ω₁ = 68.9 s periyoduyla sürer.

Bütün nötronlar ani olsaydı denklem dn/dt = (ρ/Λ) n olur, periyot Λ/ρ = 0.1 s çıkardı.

| | periyot | n(1 s) |
|---|---|---|
| bütün nötronlar ani | 0.1 s | exp(10) = 22026 |
| gecikmiş nötronlarla | 68.9 s | 1.198 |

## 7. İki rejim
ω₁, denklemin baskın terimlerinden bulunur. |β − ρ|, √(λβΛ) = 0.00023'ten çok büyükken:

    0 < ρ < β :  ω₁ ≈ λρ/(β − ρ)      öncüllerin bozunması belirler
    ρ > β     :  ω₁ ≈ (ρ − β)/Λ       ani nötronlar belirler

ρ = β'da (ani kritiklik) Λω² + λΛω − λβ = 0 olur ve

    ω₁ ≈ √(λβ/Λ) − λ/2 = 2.24 s⁻¹,   T = 0.446 s

| ρ | ω₁ (s⁻¹) | T (s) | n(1 s) |
|---|---|---|---|
| 0.0005 | 0.006657 | 150.2 | 1.090 |
| 0.001 | 0.014521 | 68.9 | 1.198 |
| 0.003 | 0.068282 | 14.6 | 1.981 |
| 0.0065 | 2.2407 | 0.446 | 137.4 |
| 0.008 | 15.337 | 0.0652 | 2.34 × 10⁷ |

ρ = β bir kararlılık sınırı değildir. Büyüme burada süreklidir ama hızı birkaç büyüklük mertebesi değişen bir geçiş bölgesidir.

## 8. Negatif reaktivite
ρ → −∞ iken ω₁ → −λ olur. Bu, dış kaynağı olmayan modelin sınırıdır; gerçek reaktörde kendiliğinden fisyon gibi kaynaklar nüfusun sıfıra inmesini engeller. Nüfus ne kadar büyük negatif reaktivite verilirse verilsin sonunda öncüllerin bozunma hızından daha hızlı azalamaz. Tek gruplu modelde sınır periyot −1/λ = −12.5 s'dir. Gerçekte sınırı en uzun ömürlü öncül grubu belirler; aşağıdaki verilerle −1/0.0124 = −80.6 s.

## 9. Sayısal denetim
- `solve.py` kapalı çözümü yedi ρ değerinde sistem matrisinin üsteliyle karşılaştırır.
- Ayrıca kapalı çözüm sekiz ρ değerinde (−0.005 ile 0.008 arası) örtük Runge–Kutta (Radau, bağıl hata 10⁻¹⁰) ile n(1 s) için karşılaştırıldı; yazdırılan altı anlamlı basamakta aynı.
- Tek grup yaklaşımının etkisi U-235 ısıl fisyonunun altı gruplu verisiyle ölçüldü (Λ = 10⁻⁴ s, ρ = 0.001):
  λᵢ = 0.0124, 0.0305, 0.111, 0.301, 1.14, 3.01 s⁻¹
  βᵢ = 0.000215, 0.001424, 0.001274, 0.002568, 0.000748, 0.000273 (toplam 0.006502)
  Sonuç: T = 55.0 s, n(1 s) = 1.244.
- Altı grubun β/Σ(βᵢ/λᵢ) ortalaması 0.0767 s⁻¹'dir; λ = 0.08 seçimi buna yakındır. Tek grup mertebeyi doğru verir, periyodu bu örnekte yaklaşık %25 uzun bulur.

## 10. Sorunun ötesi

Bilinen modelden çıkarılan ek sonuçlardır; ilk kez bulunmuş sonuçlar değildir.

### 10.1 Kararlılık sınırı grup sayısına bağlı değildir
m ≥ 1 öncül grubu, Λ > 0, her i için βᵢ > 0, λᵢ'ler pozitif ve birbirinden farklı, β = Σβᵢ olsun:

    dn/dt = ((ρ − β)/Λ) n + Σ λᵢCᵢ,   dCᵢ/dt = (βᵢ/Λ) n − λᵢCᵢ

Üstel çözüm aranırsa Cᵢ = (βᵢ/Λ) n/(ω + λᵢ) ve

    ρ = F(ω),   F(ω) = ω (Λ + Σ βᵢ/(ω + λᵢ))

elde edilir (ters saat denklemi, inhour equation). ω = −λⱼ kök olamaz: j'inci denklem n = 0 verir, öteki denklemlerden bütün Cᵢ'ler sıfır çıkar. ω/(ω + λᵢ) = 1 − λᵢ/(ω + λᵢ) biçiminde yazılırsa

    F′(ω) = Λ + Σ βᵢλᵢ/(ω + λᵢ)² > 0

F, −λᵢ noktalarının ayırdığı her aralıkta kesin artandır ve aralığın bir ucunda −∞'dan öteki ucunda +∞'a gider. Bu yüzden m + 1 aralığın her birinde tam bir kök vardır; denklem m + 1 dereceli olduğundan hepsi budur. Sonuçlar:

- Bütün kökler gerçek ve farklıdır. Çözüm salınım terimi içermez.
- En büyük kök (−λ_min, ∞) aralığındadır. F(0) = 0 ve F artan olduğundan işareti ρ'nun işaretidir. Kararlılık sınırı her grup sayısı için ρ = 0'dır.
- En büyük kök her ρ için −λ_min'den büyüktür. Nüfus, uzun sürede en uzun ömürlü öncülün bozunmasından daha hızlı azalamaz. Bölüm 8'deki sınırın genel halidir.

### 10.2 Tek parametreli büyüme eğrisi
Tek grupta y = ω₁/λ ve r = ρ/β ("dolar" cinsinden reaktivite) yazılırsa

    ε y² + (1 − r + ε) y − r = 0,   ε = λΛ/β

Reaktörün üç sabiti (β, Λ, λ) tek bir boyutsuz sayıya, ε'a iner. Örnek değerlerle ε = 0.00123.

| r = ρ/β | y = ω₁/λ | yaklaşık değer |
|---|---|---|
| 0.1 | 0.1109 | r/(1 − r) = 0.1111 |
| 0.5 | 0.9951 | 1.0000 |
| 0.9 | 8.094 | 9.000 |
| 1 | 28.01 | 1/√ε − 1/2 = 28.00 |
| 1.1 | 90.16 | (r − 1)/ε = 81.25 |
| 1.5 | 408.2 | 406.3 |

r = 1 çevresinde geçişin genişliği √ε = 0.035 mertebesindedir. d(ln y)/dr geçiş bölgesinde yerel bir tepe yapar: r = 0.996'da 14.8. (r → 0 iken y ≈ r olduğundan aynı türev 1/r gibi büyür; oradaki artış y'nin sıfırdan başlamasından gelir.) Yani bu bölgede ρ/β'daki 0.01'lik artış büyüme hızını yaklaşık %15 artırır.

### 10.3 Ters problem: gücü iki katına çıkarmak için ρ(t) ne olmalı?

![Ters problem](output/inverse-kinetics.gif)

Duran görsel ve adım adım türetme: [inverse-kinetics.png](output/inverse-kinetics.png).

İstenen n(t) verilmişse ilk denklem doğrudan ρ'yu verir:

    ρ(t) = β + Λ n′/n − λΛ C/n

n, 0 ≤ t ≤ τ aralığında 1'den 2'ye doğrusal artsın, sonra 2'de kalsın: s = 1/τ, n = 1 + st. C = βc/(λΛ) ile c tanımlanırsa c′ = λ(n − c), c(0) = 1 ve

    c(t) = 1 + st − (s/λ)(1 − e^(−λt))

    ρ(t) = [β(s/λ)(1 − e^(−λt)) + Λs]/(1 + st),          0 < t < τ
    ρ(t) = β (s/(2λ))(1 − e^(−λτ)) e^(−λ(t−τ)),          t > τ

| τ | en büyük ρ | ρ/β | zamanı |
|---|---|---|---|
| 10 s | 0.002242 | 0.345 | 10.0 s (artışın sonu) |
| 30 s | 0.001299 | 0.200 | 20.1 s |
| 60 s | 0.000828 | 0.127 | 25.8 s |
| 300 s | 0.000230 | 0.035 | 41.8 s |

n'nin eğimi başta ve sonda birden değiştiği için ρ, t = 0'da Λ/τ kadar yükselir, t = τ'da Λ/(2τ) kadar iner. τ yaklaşık 15.7 s'den uzunsa ρ en büyük değerine güç hedefe varmadan ulaşır; 10 s satırındaki değer t = τ'nun hemen öncesine aittir. Uzun artışlarda güç hala artarken ρ azaltılmaya başlanır. Hedefe varınca ρ hemen sıfırlanmaz, e^(−λt) ile söner; çünkü öncüller henüz yeni gücün denge değerine ulaşmamıştır. Sabit güçte sonunda ρ = 0 gerekir: Geri beslemesiz modelde kritik reaktör her güçte kritiktir.

### 10.4 Durdurma
t = 0'da büyük negatif ρ verilirse n önce β/(β − ρ) katına düşer, sonra öncüllerin hızıyla azalır. Altı gruplu hesap:

| ρ | ani düşüş | n(60 s) | n = 0.01'e varış | son periyot |
|---|---|---|---|---|
| −0.01 | 0.394 | 0.0395 | 128 s | −82.6 s |
| −0.05 | 0.115 | 0.00693 | 45.6 s | −81.0 s |
| −0.10 | 0.0611 | 0.00339 | 22.4 s | −80.8 s |

Negatif reaktiviteyi on katına çıkarmak son periyodu ancak %2 değiştirir; sınır −1/λ_min = −80.6 s'dir. Bu tablo yalnızca fisyon gücünü anlatır. Fisyon ürünlerinin bozunma ısısı modelde yoktur ve durdurmadan sonra uzun süre devam eder.

### 10.5 Bu bölümün sayısal denetimi
- 10.1: 1 ile 8 arası grup sayısında 3000 rastgele parametre takımı için sistem matrisinin özdeğerleri hesaplandı. Hepsi gerçek ve farklı çıktı, en büyüğünün işareti her seferinde ρ'nunkiyle aynıydı. Aynı takımlar ρ = 0 için de denendi: En büyük özdeğer yuvarlama hatası içinde sıfır, ötekiler negatiftir.
- 10.3: `solve.py` n, c ve ρ'nun iki kinetik denklemi sağladığını sayısal türevle denetler. Ayrıca bulunan ρ(t) kinetik denklemlere verilip denklemler sayısal çözüldü. Dört τ için de n(τ) ve n(τ + 60 s) değerleri 2'den 10⁻¹⁰'dan az saptı.
- 10.4: n(t), altı gruplu matrisin üsteliyle hesaplandı.

## 11. Sınırlar
Sonuçlar geri beslemesiz modele aittir. Gerçek reaktörde güç artınca sıcaklık değişir ve ρ sabit kalmaz. Bu etki serinin sonraki problemidir. Ayrıca akının biçiminin değişmediği varsayılır; 10.4'te olduğu gibi büyük reaktivite değişimlerinde bu varsayım zayıflar.

## Biçimsel ispat (Lean 4, `lean/Kinetics.lean`)

Biçimsel ispat (formal proof), bilgisayarın her adımını denetlediği ispattır.

```lean
-- Tek grup: karakteristik denklem ve kökleri (b = β, L = Λ, l = λ, r = ρ)
def P (b L l r w : ℝ) : ℝ := L * w ^ 2 + (b - r + l * L) * w - l * r
theorem two_roots {b L l : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (r : ℝ) :
    ∃ w1 w2, w2 < -l ∧ -l < w1 ∧ ∀ w, P b L l r w = 0 ↔ w = w1 ∨ w = w2

-- Kararlılık sınırı ρ = 0
theorem roots_neg {b L l r : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (hr : r < 0) :
    ∀ w, P b L l r w = 0 → w < 0
theorem root_pos_unique {b L l r : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (hr : 0 < r) :
    ∃! w, 0 < w ∧ P b L l r w = 0
theorem roots_zero {b L l : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (w : ℝ) :
    P b L l 0 w = 0 ↔ w = 0 ∨ w = -(b / L + l)

-- ρ < β iken büyüme hızının üst sınırı
theorem growth_bound {b L l r : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (hr : r < b)
    {w : ℝ} (hw : 0 < w) (h : P b L l r w = 0) : w < l * r / (b - r)

-- 10.1: sonlu sayıda öncül grubu
noncomputable def F {ι : Type*} [Fintype ι] (L : ℝ) (b l : ι → ℝ) (w : ℝ) : ℝ :=
  w * (L + ∑ i, b i / (w + l i))
theorem F_strictMono {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) :
    StrictMonoOn (F L b l) {w | ∀ i, 0 < w + l i}
theorem F_sign {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i)
    {w r : ℝ} (hw : ∀ i, 0 < w + l i) (h : F L b l w = r) :
    (0 < w ↔ 0 < r) ∧ (w < 0 ↔ r < 0)
theorem F_root_exists_unique {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) (r : ℝ) :
    ∃! w, (∀ i, 0 < w + l i) ∧ F L b l w = r

-- Bölüm 5: kapalı çözüm
noncomputable def A (L r w1 w2 : ℝ) : ℝ := (r / L - w2) / (w1 - w2)
noncomputable def n (L r w1 w2 t : ℝ) : ℝ :=
  A L r w1 w2 * Real.exp (w1 * t) + (1 - A L r w1 w2) * Real.exp (w2 * t)
theorem n_zero {L r w1 w2 : ℝ} (h : w2 < w1) : n L r w1 w2 0 = 1
theorem n_deriv_zero {L r w1 w2 : ℝ} (h : w2 < w1) : HasDerivAt (n L r w1 w2) (r / L) 0
theorem n_ode {b L l r w1 w2 : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (h : w2 < w1) (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) (t : ℝ) :
    L * deriv (deriv (n L r w1 w2)) t + (b - r + l * L) * deriv (n L r w1 w2) t
      - l * r * n L r w1 w2 t = 0
theorem n_decays {b L l r w1 w2 : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (h : w2 < w1) (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) (hr : r < 0) :
    Filter.Tendsto (n L r w1 w2) Filter.atTop (nhds 0)
theorem n_grows {b L l r w1 w2 : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (h : w2 < w1) (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) (hr : 0 < r) :
    Filter.Tendsto (n L r w1 w2) Filter.atTop Filter.atTop

-- 10.3: doğrusal güç artışı için ters problem
noncomputable def N (tau t : ℝ) : ℝ := 1 + t / tau
noncomputable def Lag (l tau t : ℝ) : ℝ := (1 - Real.exp (-l * t)) / (l * tau)
noncomputable def C (b L l tau t : ℝ) : ℝ := b / (l * L) * (N tau t - Lag l tau t)
noncomputable def R (b L l tau t : ℝ) : ℝ := (b * Lag l tau t + L / tau) / N tau t
theorem inverse_n {b L l tau : ℝ} (hL : 0 < L) (hl : 0 < l) (htau : 0 < tau)
    {t : ℝ} (ht : 0 < t) :
    HasDerivAt (N tau) ((R b L l tau t - b) / L * N tau t + l * C b L l tau t) t
theorem inverse_C {b L l tau : ℝ} (hL : 0 < L) (hl : 0 < l) (htau : 0 < tau)
    {t : ℝ} (ht : 0 < t) :
    HasDerivAt (C b L l tau) (b / L * N tau t - l * C b L l tau t) t
```

Karakteristik polinom ω = −λ'da −βλ < 0 değerini aldığı için −λ iki kökün arasındadır. Çok grupta F'nin kesin artanlığı ω/(ω + λᵢ) = 1 − λᵢ/(ω + λᵢ) yazılarak, kökün varlığı ara değer teoremiyle gösterilir.

**Kapsam.** Lean dosyası kinetik denklemlerin fiziksel türetilmesini değil, denklemlerden çıkan sonuçları ispatlar:

- `n_ode`, n(t)'nin iki kinetik denklemden C'nin yok edilmesiyle bulunan ikinci dereceden denklemi sağladığını gösterir. Yok etme adımı Bölüm 3'tedir, Lean'de yoktur.
- `n_decays` ve `n_grows` Bölüm 2'deki başlangıç koşulu içindir.
- `F_root_exists_unique` yalnızca en büyük kökü kapsar. Öteki m kökün gerçek ve farklı olduğu Bölüm 10.1'de gösterilir, Lean'de yoktur.
- `inverse_n` ve `inverse_C` artış evresini kapsar. Sabit güç evresi, 10.2'deki ölçekleme ve 10.4 Lean'de yoktur.

Bütün teoremler yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. Sürümler: Lean 4.36.0, Mathlib v4.36.0.

## Çalıştırma

```
python solve.py            # PNG'ler + GIF
python solve.py --no-gif   # yalnızca PNG'ler

cd lean && lake exe cache get && lake build
```

## Kaynaklar

- G. R. Keepin, *Physics of Nuclear Kinetics*, Addison-Wesley, 1965 (altı gruplu gecikmiş nötron verisi).
- J. R. Lamarsh, A. J. Baratta, *Introduction to Nuclear Engineering* (nokta kinetiği ve ters saat denklemi).

---

**English summary.** Point reactor kinetics with one group of delayed-neutron precursors. For a step reactivity ρ the characteristic equation Λω² + (β − ρ + λΛ)ω − λρ = 0 has two distinct real roots; the stability boundary is ρ = 0, while ρ = β only marks a rapid change in growth rate. At ρ = 0.001 delayed neutrons lengthen the period from 0.1 s to 68.9 s. Beyond the basic problem: the stability boundary is shown to be independent of the number of precursor groups; the growth curve is reduced to one parameter ε = λΛ/β; the inverse problem gives the reactivity needed to double the power linearly in a given time (for 60 s it peaks at 0.127β at t = 25.8 s, before the target is reached); and shutdown is tabulated with six groups. The one-group roots, the stability boundary, the closed-form solution, the dominant root for any number of groups and the ramp phase of the inverse problem are formally proved in Lean 4 with Mathlib. The model has a fixed flux shape and no temperature feedback, external source or decay heat. License: code MIT, other content CC BY 4.0.
