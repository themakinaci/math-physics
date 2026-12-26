# Kara dul pulsarı (IPhO 2024, Teori 3)

![Kara dul pulsarı](output/ipho-2024-q3.png)

Kaynak: 54. Uluslararası Fizik Olimpiyatı (IPhO 2024, İran, İsfahan), teorik sınav, 3. soru "Black Widow Pulsar" (30 puan). Soru aşağıda kendi cümlelerimizle yeniden yazılmıştır. Resmi soru metni, cevap kağıdı, çözüm ve puanlama şeması [IPhO 2024 sınav sayfasında](https://www.ipho2024.ir/page/10028) yer alır. Bu çözüm bağımsız kuruldu, sembolik ve sayısal olarak denetlendi, sonra resmi çözümle karşılaştırıldı.

## Problem

Bir nötron yıldızı (M₁) ile eşlik eden bir yıldız (M₂) ortak kütle merkezleri çevresinde dairesel yörüngede dönen iki noktasal kütle olarak modellenir; aralarındaki uzaklık a. M₂'den kopan gaz nötron yıldızının çevresinde ısınan bir disk oluşturur ve sonunda onun üzerine düşer. Bu yüzden böyle nötron yıldızlarına "kara dul" denir.

**A. Çift yıldız.** Kütle merkezi orijinde, iki yıldızın durgun göründüğü dönen bir çerçevede, M₁ negatif x ekseni üzerinde.
1. Birim kütlenin etkin potansiyeli φ(x, y)'yi (iki çekim potansiyeli + merkezkaç potansiyeli) M₁, M₂, G, a cinsinden yazın.
2. M₁ > M₂ için φ(x, 0)'ı nitel olarak çizin.
3. M₂ = M₁/3 iken M₂'yi saran seyrek gaz büyüyüp x ekseni üzerindeki x₀ noktasından M₁'e taşıyor. x₀/a'yı iki anlamlı basamakla bulun.
4. Gaz M₂'den M₁'e çok küçük bir dM₁/dt = β hızıyla akarken yörünge dairesel kalıyor. a ve dönem P'nin değişim hızlarını β, M₁, M₂, G, a cinsinden bulun.
5. Gaz M₁ çevresinde bir disk oluşturup sürtünmeyle ısınıyor, içe doğru sarmal çizip M₁'e düşüyor ve kara cisim gibi ışıyor. Kararlı durumda diskin r uzaklığındaki sıcaklığını bulun (M₂'nin çekimi ve gazın ısı sığası ihmal).
6. PSR J2215+5135 için (M_NS = 2.27 M☉, M_S = 0.33 M☉, P = 4.14 saat, β = 9 × 10⁻¹⁰ M☉/yıl) r = a/10'daki sıcaklığı hesaplayın.
7. M₁ ani bir patlamayla kütle kaybedip M₁′ olursa ve bağıl hız v′ ise sistemin bağlı kalması için en büyük v′ nedir? Patlama izotrop ise M₁′ en az ne olmalıdır?

**B. Bir yıldızın kararlılığı.** Durum denklemi p = Kρ^γ olan bir yıldız; ρc, pc merkezdeki yoğunluk ve basınç; dışa doğru yönler pozitif.
1. Merkez yakınındaki çekim ivmesi g(r).
2. Dengedeki ρ(r) için d/dr[h₁ dρ/dr] + h₂ρ = 0 biçiminde denklem.
3. r₀ = G^l pc^m ρc^n biçiminde uzunluk boyutlu bir büyüklük.
4. x = r/r₀, u = ρ/ρc ile d/dx[A₁ du/dx] + A₂u = 0 biçimi.
5. γ = 2 için u(x) = f(x)/x; f(x)'i bulun.
6. Verilen bir du/dx eğrisinin x = 0 civarındaki davranışından γ'yı üç anlamlı basamakla bulun.
7–9. Kabuk r → r̃ = r(1 + ε(t)) kadar küçük sapma yapıyor (merkez yakını). ρ̃, g̃, kabuğun hareket denklemi ve ε̈; kararlı denge için en küçük γ ve salınım frekansı.

## Çözüm: A

Konumlar x₁ = −aM₂/(M₁+M₂), x₂ = aM₁/(M₁+M₂); dairesel yörünge ω² = G(M₁+M₂)/a³.

**A-1.**

$$\varphi(x,y) = -\frac{GM_1}{\sqrt{\left(x+\frac{aM_2}{M_1+M_2}\right)^2+y^2}} - \frac{GM_2}{\sqrt{\left(x-\frac{aM_1}{M_1+M_2}\right)^2+y^2}} - \frac{G(M_1+M_2)}{2a^3}\thinspace (x^2+y^2)$$

**A-2.** φ(x, 0) iki kütlenin konumunda −∞'a iner, |x| → ∞ iken merkezkaç terimiyle yine −∞'a gider ve arada üç maksimum (Lagrange noktaları) vardır: L₁ iki kütle arasında, hafif kütleye (M₂) daha yakın; L₂ M₂'nin, L₃ M₁'in dışında. M₁ > M₂ için φ(L₁) < φ(L₂) < φ(L₃); gaz önce L₁'den taşar. M₂ = M₁/3 için φ(L₁), φ(L₂), φ(L₃) = −2.580, −2.374, −2.163 (GM₁/a biriminde). Düzlemde ayrıca L₄ ve L₅ (iki kütleyle eşkenar üçgen) vardır.

**A-3.** M₂ = M₁/3: x₁ = −a/4, x₂ = 3a/4. L₁'de ∂φ/∂x = 0:

$$\frac{GM_1}{(x+a/4)^2} - \frac{GM_2}{(3a/4-x)^2} = \frac{G(M_1+M_2)}{a^3}\thinspace x \quad\Rightarrow\quad \frac{x_0}{a} = 0.3607 \approx 0.36$$

(kütle merkezinden; M₂'ye uzaklık 0.389a).

**A-4.** Aktarım korunumlu: toplam kütle ve açısal momentum J = M₁M₂√(Ga/(M₁+M₂)) sabit. d(ln J)/dt = 0 ile

$$\dot a = \frac{2a\beta\thinspace (M_1-M_2)}{M_1M_2}, \qquad \dot P = \frac{6\pi\beta\thinspace (M_1-M_2)}{M_1M_2}\sqrt{\frac{a^3}{G(M_1+M_2)}}$$

M₁ > M₂ iken yıldızlar birbirinden uzaklaşır, dönem uzar.

**A-5.** Gaz Kepler yörüngelerinde içe sarmal çizer; r ile r − dr arasında yörünge enerjisi −GM₁m/(2r) azalır ve açığa çıkan güç dL = βGM₁dr/(2r²) halkanın iki yüzünden kara cisim olarak ışınır: 2·2πr dr·σT⁴ = dL.

$$T(r) = \left(\frac{GM_1\beta}{8\pi\sigma r^3}\right)^{1/4}$$

Not: Astrofizikteki standart ince disk modelinde komşu halkalar arasındaki viskoz tork açısal momentumla birlikte mekanik enerjiyi de dışa taşır; yerel ışınımda 3 katsayısı ve iç sınır terimi çıkar: T⁴ = 3GM₁β/(8πσr³)[1 − √(R*/r)]. Soru viskozite yasası ve yıldız yarıçapı vermediği için yerel enerji dengesini istiyor.

**A-6.** a = (G(M_NS + M_S)P²/(4π²))^(1/3) = 1.245 × 10⁹ m, r = a/10, β = 5.65 × 10¹³ kg/s:

$$T \approx 8.9 \times 10^3\ \text{K}$$

(Standart ince disk modeliyle 1.17 × 10⁴ K olurdu.)

**A-7.** Bağlılık: (1/2)μ′v′² − GM₁′M₂/a < 0, μ′ = M₁′M₂/(M₁′ + M₂):

$$v'_{\max} = \sqrt{\frac{2G(M_1'+M_2)}{a}}$$

Patlama M₁'in kendi çerçevesinde izotrop ve ani ise ve fırlayan madde M₂'ye momentum aktarmıyorsa iki yıldızın hızı değişmez: v′ = √(G(M₁ + M₂)/a). Koşul G(M₁ + M₂) < 2G(M₁′ + M₂):

$$M_1' > \frac{M_1 - M_2}{2}$$

M₁ ≤ M₂ ise her M₁′ > 0 için sistem bağlı kalır. PSR J2215+5135 için v ≈ 525 km/s ve M₁′ > 0.97 M☉.

## Çözüm: B

![Yıldızın kararlılığı](output/stability.png)

**B-1.** Merkez yakınında ρ ≈ ρc, m(r) = (4/3)πρc r³: g = −(4/3)πGρc r.

**B-2.** dp/dr = ρg, g = −Gm/r², dm/dr = 4πr²ρ ve dp/dr = Kγρ^(γ−1) dρ/dr:

$$\frac{d}{dr}\left[r^2\rho^{\gamma-2}\frac{d\rho}{dr}\right] + \frac{4\pi G}{K\gamma}\thinspace r^2\rho = 0, \qquad h_1 = r^2\rho^{\gamma-2},\quad h_2 = \frac{4\pi G r^2}{K\gamma}$$

**B-3.** Boyut analizi (kg, m, s üsleri): l = −1/2, m = 1/2, n = −1, yani r₀ = √(pc/G)/ρc.

**B-4.** x = r/r₀, u = ρ/ρc, pc = Kρc^γ:

$$\frac{d}{dx}\left[x^2u^{\gamma-2}\frac{du}{dx}\right] + \frac{4\pi}{\gamma}\thinspace x^2u = 0, \qquad A_1 = x^2u^{\gamma-2},\quad A_2 = \frac{4\pi x^2}{\gamma}$$

**B-5.** γ = 2'de f = xu koyunca denklem f″ + 2πf = 0 olur; f(0) = 0 ve u(0) = 1 koşullarıyla

$$f(x) = \frac{\sin(\sqrt{2\pi}\thinspace x)}{\sqrt{2\pi}}$$

**B-6.** Merkez yakınındaki seri açılım

$$\frac{du}{dx} = -\frac{4\pi}{3\gamma}\thinspace x + \frac{26-10\gamma}{5}\left(\frac{2\pi}{3\gamma}\right)^2 x^3 + O(x^5)$$

Sorudaki eğri raster bir şekil; `tools/sekil2.py` ile sayısallaştırıldı (eksenler ve etiketli ana ızgara çizgileriyle ölçeklendi, eğri izlenerek okundu; veri `data/sekil2_egri.txt`). x = 0 civarına a₀ + a₁x + a₃x³ uydurunca a₁ = −2.513 ve

$$\gamma = -\frac{4\pi}{3a_1} = 1.667 \approx \frac{5}{3}$$

(tek atomlu ideal gaz). Bağımsız denetim: eğrinin tamamına Lane–Emden çözümü uydurulunca γ = 1.6668; γ = 5/3 modeliyle eğri arasındaki en büyük fark 0.001. Resmi kabul aralığı 1.64–1.70.

**B-7.** Kabuğun içindeki kütle değişmez: ρ̃ = ρ(1 − 3ε), g̃ = g(1 − 2ε).

**B-8.** İnce kabuğun birim hacmi için ρ̃ d²r̃/dt² = ρ̃g̃ − ∂p̃/∂r̃ (basınç gradyanı dışa, çekim içe):

$$\frac{d^2\tilde r}{dt^2} = \tilde g - K\gamma\thinspace \tilde\rho^{\gamma-2}\thinspace \frac{\partial\tilde\rho}{\partial\tilde r}$$

**B-9.** ∂ρ̃/∂r̃ = (1 − 4ε) dρ/dr (r'de, kabuğun denge yarıçapında) ve dengede Kγρ^(γ−2)dρ/dr = g olduğundan basınç terimi g[1 − (3γ − 2)ε] olur. r ε̈ = (3γ − 4)gε ve g = −(4/3)πGρc r ile

$$\ddot\varepsilon = -\frac{4\pi G\rho_c}{3}\thinspace (3\gamma-4)\thinspace \varepsilon, \qquad \gamma > \frac{4}{3}, \qquad \omega = \sqrt{\frac{4\pi G\rho_c}{3}\thinspace (3\gamma-4)}$$

γ = 4/3 nötr sınırdır; γ < 4/3'te sapma üstel büyür. ω, merkez yakınındaki homolog (eş biçimli) salınımın frekansıdır.

## Animasyon

![Animasyon](output/ipho-2024-q3.gif)

Önce M₂'yi saran durağan gaz zarfı eş potansiyel yüzeyleri boyunca büyür ve iç ucu L₁'e (x₀ = 0.36a) ulaştığında sivri bir uç oluşturur. Eş potansiyeller yalnızca durağan gaz için geçerlidir. Sonra L₁ civarından küçük hızlarla bırakılan test parçacıkları dönen çerçevenin tam hareket denklemiyle (r̈ = −∇φ − 2ω × ṙ) izlenir: Coriolis kuvveti akışı yana saptırır ve gaz M₁'i yörüngeyle aynı yönde dolanır. Parçacıklar çarpışmasız olduğundan dairesel bir disk değil açık, rozet biçimli yörüngeler çizer; disk ancak akışın kendisiyle kesişip enerji yitirmesiyle oluşur.

## Sayısal kontrol

`solve.py` Lagrange noktalarını, A-3, A-6, A-7 sayılarını ve B-6'daki γ'yı hesaplar ve denetler; γ = 2 için sayısal Lane–Emden çözümünü kapalı biçimle karşılaştırır (iç noktalarda en büyük fark 3 × 10⁻¹⁴; yüzey, son adımda doğrusal ara değerle bulunduğu için √(π/2)'den 5 × 10⁻⁸ kadar sapar). `tools/kontrol.py` A-4, A-7, B-5 ve B-9'u SymPy ile sembolik olarak doğrular.

## Biçimsel ispat (Lean 4, `lean/BlackWidow.lean`)

Biçimsel ispat (formal proof), bilgisayarın her adımını denetlediği ispattır. A bölümünde birimler G = a = M₁ = 1 ve M₂ = 1/3 alınır; kütle merkezi orijindedir, M₁ x = −1/4'te, M₂ x = 3/4'tedir ve ω² = 4/3'tür.

```lean
-- A-3: eksen üzerinde, iki kütle arasında dφ/dx
noncomputable def dphi (x : ℝ) : ℝ :=
  1 / (x + 1 / 4) ^ 2 - (1 / 3) / (3 / 4 - x) ^ 2 - (4 / 3) * x
theorem dphi_strictAnti : StrictAntiOn dphi (Set.Ioo (-1 / 4) (3 / 4))
theorem L1_exists_unique : ∃! x, x ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4) ∧ dphi x = 0
theorem L1_bounds : ∀ x ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4), dphi x = 0 →
    3607 / 10000 < x ∧ x < 3608 / 10000

-- A-4: J sabit, toplam kütle sabit (J² ∝ a M₁² M₂²); β = dM₁/dt
theorem adot_formula {M1 M2 a : ℝ → ℝ} {β a' t : ℝ}
    (h1 : HasDerivAt M1 β t) (h2 : HasDerivAt M2 (-β) t) (ha : HasDerivAt a a' t)
    (p1 : 0 < M1 t) (p2 : 0 < M2 t) (pa : 0 < a t)
    (hJ : HasDerivAt (fun s => a s * M1 s ^ 2 * M2 s ^ 2) 0 t) :
    a' = 2 * a t * β * (M1 t - M2 t) / (M1 t * M2 t)

-- A-5: halkada serbest kalan enerji ve disk sıcaklığı
theorem energy_release (G M1 β r : ℝ) (hr : r ≠ 0) :
    HasDerivAt (fun s => -(G * M1 * β) / (2 * s)) (G * M1 * β / (2 * r ^ 2)) r
theorem disk_temperature {G M1 β σ r T : ℝ} (hG : 0 < G) (hM : 0 < M1)
    (hβ : 0 < β) (hσ : 0 < σ) (hr : 0 < r) (hT : 0 < T) :
    σ * T ^ 4 * (4 * Real.pi * r) = G * M1 * β / (2 * r ^ 2) ↔
    T = (G * M1 * β / (8 * Real.pi * σ * r ^ 3)) ^ (1 / 4 : ℝ)

-- A-7: izotrop patlamadan sonra bağlı kalma
theorem bound_iff {G a M1 M2 M1' : ℝ} (hG : 0 < G) (ha : 0 < a) :
    (G * (M1 + M2) / a) / 2 - G * (M1' + M2) / a < 0 ↔ (M1 - M2) / 2 < M1'

-- B-5: γ = 2 için kapalı çözüm
noncomputable def u2 (x : ℝ) : ℝ :=
  Real.sin (Real.sqrt (2 * Real.pi) * x) / (Real.sqrt (2 * Real.pi) * x)
theorem lane_emden_gamma2 {x : ℝ} (hx : 0 < x) :
    deriv (fun y => y ^ 2 * deriv u2 y) x + 2 * Real.pi * x ^ 2 * u2 x = 0
theorem u2_center : Filter.Tendsto u2 (nhdsWithin 0 {0}ᶜ) (nhds 1)
theorem u2_surface : u2 (Real.sqrt (Real.pi / 2)) = 0
theorem u2_pos {x : ℝ} (hx0 : 0 < x) (hx : x < Real.sqrt (Real.pi / 2)) : 0 < u2 x

-- B-7: doğrusallaştırma
theorem rho_lin : HasDerivAt (fun e : ℝ => (1 + e) ^ (-3 : ℤ)) (-3) 0
theorem g_lin   : HasDerivAt (fun e : ℝ => (1 + e) ^ (-2 : ℤ)) (-2) 0

-- B-9: homolog salınım; s = r̃/r = 1 + ε
noncomputable def F (γ s : ℝ) : ℝ := -1 / s ^ 2 + s ^ (2 - 3 * γ)
theorem F_one (γ : ℝ) : F γ 1 = 0
theorem F_deriv (γ : ℝ) : HasDerivAt (F γ) (4 - 3 * γ) 1
theorem stable_iff (γ : ℝ) : 4 - 3 * γ < 0 ↔ 4 / 3 < γ
```

L₁ için önce dφ/dx'in aralıkta kesin azalan olduğu, sonra 0.3607 ile 0.3608'deki işaret değişimi ispatlanır; ara değer teoremi ve azalanlık birlikte kökün tek olduğunu ve bu iki sayı arasında kaldığını verir. B-5'te yüzey x = √(π/2) ≈ 1.2533'tür ve merkezden yüzeye kadar yoğunluk pozitiftir. B-9'da F, ivmenin |g| = (4π/3)Gρc r'ye bölünmüş halidir (g < 0, dışa doğru pozitif; kütleçekimi s⁻², basınç terimi s^(2−3γ) ile ölçeklenir); F(1) = 0 denge, F′(1) = 4 − 3γ ise ε̈ = (4πGρc/3)(4 − 3γ)ε sonucunu verir.

**Kapsam.** Lean dosyası her kısmın fiziksel modelini değil, modelden çıkan matematiksel adımı ispatlar; modelin kurulduğu adımlar yukarıdaki çözümde yazılıdır ve Lean dışındadır:

- A-3: `dphi`, φ(x, 0)'ın türevinin birimsiz (G = a = M₁ = 1, M₂ = 1/3) biçimidir; türevin alınması ve birimsizleştirme Lean'de yapılmaz.
- A-4: Toplam kütle sabit olduğundan J = M₁M₂√(Ga/M) ifadesinde J'nin sabitliği a M₁² M₂²'nin sabitliğine denktir; bu denklik hipotez olarak verilir. Ṗ, Kepler yasasından (Ṗ/P = (3/2) ȧ/a) çözümde türetilir, Lean'de yoktur.
- A-7: `bound_iff` izotrop patlamada hızın değişmediği (v′² = G(M₁+M₂)/a) ve μ′ > 0 durumunda E′ < 0 koşulunun sadeleşmiş halidir; v′max bağıntısı çözümde yazılıdır.
- B-5: `u2`'nin denklemi, merkez koşulunu (u → 1) ve yüzeyde ilk sıfırı sağladığı ispatlanır; çözümün tekliği ispatlanmaz.
- B-9: F(γ, s), B-8'deki ivmenin |g| = (4π/3)Gρc r'ye bölünmüş halidir (homolog ölçekleme ve denge koşulu kullanılarak); bu geçiş çözümde yapılır, Lean dengedeki eğimi ve işaretini ispatlar.

Bütün teoremler yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. Sürümler: Lean 4.36.0, Mathlib v4.36.0.

## Çalıştırma

```
python solve.py            # PNG'ler + GIF
python solve.py --no-gif   # yalnızca PNG'ler
pip install sympy scipy pymupdf pillow   # tools/ için
python tools/kontrol.py

cd lean && lake exe cache get && lake build
```

`tools/sekil2.py` sorunun PDF'indeki Şekil 2'yi girdi olarak alır (Şekil 2, PDF'teki gömülü PNG görüntüdür; PyMuPDF'in `page.get_images()` ve `doc.extract_image()` işlevleriyle çıkarılır. PDF depoya konmaz).

## Denetim

Çözüm, kurgu, görseller ve Lean teoremlerinin kapsamı birkaç turda denetlendi ve sonuçlar resmi çözümle karşılaştırıldı. Çalışma hakem denetiminden geçmemiştir. Düzeltilenler: B-5'te f ile u'nun karıştırılması, A-4'ün sorunun istediği değişkenlerle yazılması, Şekil 2 okumasında kalibrasyon ve etiket karışması (γ önce 1.65–1.70 okunuyordu), B-9'da F'nin |g|'ye göre normalizasyonu ve γ = 2 karşılaştırmasında iç noktalarla yüzeyin ayrılması.

---

**English summary.** IPhO 2024 Theory Problem 3 ("Black Widow Pulsar"), restated and solved. Part A: Roche potential in the rotating frame, L₁ at x₀ = 0.36a for M₂ = M₁/3, conservative mass transfer (ȧ = 2aβ(M₁ − M₂)/(M₁M₂)), local-energy-balance disc temperature T = (GM₁β/(8πσr³))^¼ (≈ 8.9 × 10³ K at a/10 for PSR J2215+5135), and the bound condition M₁′ > (M₁ − M₂)/2 after an isotropic explosion. Part B: polytropic Lane–Emden equation, the γ = 2 sinc solution, γ = 5/3 read from the digitised figure (centre slope and full-curve fit agree), and homologous stability ε̈ = −(4πGρc/3)(3γ − 4)ε, i.e. γ > 4/3. The key intermediate results (L₁ location and uniqueness, ȧ, disc temperature, bound condition, the γ = 2 solution and its surface, the stability coefficient 4 − 3γ) are formally proved in Lean 4 with Mathlib. The animation shows Roche-lobe filling and the Coriolis-deflected ballistic stream from L₁. License: code MIT, other content CC BY 4.0.
