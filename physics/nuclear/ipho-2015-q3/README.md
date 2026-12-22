# Nükleer reaktör tasarımı (IPhO 2015, Teori 3)

![Nükleer reaktör tasarımı](output/ipho-2015-q3.png)

Kaynak: 46. Uluslararası Fizik Olimpiyatı, Mumbai, 2015, teorik sınav, 3. soru "The Design of a Nuclear Reactor" (10 puan). Çözüm bağımsız kuruldu, sonra resmi çözümle karşılaştırıldı. Resmi [soru](https://ipho2015.hbcse.tifr.res.in/images/qna/ind/T3-Questions.pdf) ve [çözüm](https://ipho2015.hbcse.tifr.res.in/images/qna/ind/T3-Solutions.pdf) sınav sayfasındadır; soru aşağıda kendi cümlelerimizle yeniden yazılmıştır.

## Problem

Reaktör, yarıçapı R ve yüksekliği H olan, yavaşlatıcı ile dolu silindirik bir tanktır. İçine eksene paralel yakıt kanalları kare örgü biçiminde dizilir. Her kanalda H yüksekliğinde, içi dolu, katı silindirik doğal UO₂ çubuklarından bir demet bulunur. Çubuklarda üretilen ısı, çubuk boyunca akan soğutucuya geçer. Uranyum atomlarının %0.720'si ²³⁵U'dur.

UO₂ verileri: M_w = 0.270 kg/mol, ρ = 1.060 × 10⁴ kg/m³, erime noktası T_m = 3138 K, ısı iletkenliği λ = 3.280 W/(m K).

**A. Yakıt çubuğu**
1. Duran ²³⁵U çekirdeği, kinetik enerjisi ihmal edilebilir bir nötron soğurur: ²³⁵U + n → ⁹⁴Zr + ¹⁴⁰Ce + 2n + ΔE. ΔE'yi MeV cinsinden bulun. Kütleler (u): 235.044, 93.9063, 139.905, n: 1.00867; 1 u = 931.502 MeV/c². Yük dengesizliği dikkate alınmaz.
2. Doğal UO₂'nin birim hacmindeki ²³⁵U sayısı N'yi bulun.
3. Yakıttaki nötron akısı düzgündür: φ = 2.000 × 10¹⁸ 1/(m² s). Fisyon tesir kesiti σ_f = 5.400 × 10⁻²⁶ m², fisyon enerjisinin %80.00'i ısıya dönüşür, 1 MeV = 1.602 × 10⁻¹³ J. Birim hacimdeki ısı üretim hızı Q'yu bulun.
4. Durağan durumda çubuğun merkezi (T_c) ile yüzeyi (T_s) arasındaki fark T_c − T_s = k F(Q, a, λ) biçimindedir; a çubuğun yarıçapı, k = 1/4 boyutsuz bir sabittir. F'yi boyut analiziyle bulun.
5. Soğutucunun istenen sıcaklığı 577.0 K'dir. Çubuk yarıçapının üst sınırı a_u'yu bulun.

**B. Yavaşlatıcı.** Kütlesi 1 u olan nötron, laboratuvar çerçevesinde duran A u kütleli atomla iki boyutlu esnek çarpışma yapar. Hızlar göreli değildir. v_b ve v_a nötronun laboratuvar çerçevesinde çarpışmadan önceki ve sonraki hız vektörleri, v_m kütle merkezinin hızı, θ kütle merkezi çerçevesindeki saçılma açısıdır.
1. Çarpışmayı kütle merkezi çerçevesinde çizin; nötronun önceki ve sonraki hızını ve atomun önceki hızını v_b, v_a, v_m cinsinden yazın, θ'yı gösterin.
2. Çarpışmadan sonra kütle merkezi çerçevesinde nötronun ve atomun süratleri v ve V'yi A ve v_b cinsinden bulun.
3. E_b ve E_a nötronun laboratuvar çerçevesinde önceki ve sonraki kinetik enerjisi, α = [(A − 1)/(A + 1)]² olmak üzere G(α, θ) = E_a/E_b'yi bulun.
4. Bu bağıntının D₂O molekülü (20 u) için de geçerli olduğunu varsayarak en büyük kesirsel enerji kaybı f_l = (E_b − E_a)/E_b'yi hesaplayın.

**C. Reaktör.** Sabit ψ akısında çalışmak için kaçan nötronların fazla üretimle karşılanması gerekir. Kaçak hızı k₁[(2.405/R)² + (π/H)²]ψ, fazla üretim hızı k₂ψ'dir; k₁ ve k₂ malzemeye bağlı sabitlerdir.
1. k₁ = 1.021 × 10⁻² m ve k₂ = 8.787 × 10⁻³ 1/m için, sabit hacimde kaçak en az olacak biçimde durağan durumdaki R ve H'yi bulun.
2. En yakın komşu kanallar arasındaki uzaklık 0.286 m, içi dolu sayılan bir kanalın etkin yarıçapı 3.617 × 10⁻² m'dir. Kanal sayısı F_n'yi ve gereken UO₂ kütlesi M'yi bulun.

## A. Yakıt çubuğu

### A1. Fisyon enerjisi
Soğurulan nötron çıkan iki nötrondan biriyle sadeleşir:

    ΔE = (m_U − m_Zr − m_Ce − m_n) c²
       = (235.044 − 93.9063 − 139.905 − 1.00867) × 931.502
       = 0.22403 × 931.502 = 208.7 MeV

Yazılan tepkimede yük korunmaz: solda 92, sağda 40 + 58 = 98 proton vardır. ⁹⁴Zr ve ¹⁴⁰Ce, ilk fisyon ürünlerinin beta bozunmalarından sonraki kararlı çekirdeklerdir; eksik kalan 6 elektron ve 6 antinötrino bu bozunmalarda çıkar. Soruda çekirdek kütlesi denen sayılar nötr atom kütleleridir. Sağdaki iki atomun 98 elektronu, soldaki 92 elektron ile bozunmalarda çıkan 6 elektronu karşıladığı için elektron kütleleri sadeleşir. Bulunan ΔE bu yüzden beta bozunmalarının enerjisini de, antinötrinoların götürdüğü pay dahil, içerir.

### A2. ²³⁵U yoğunluğu
Her UO₂ biriminde bir uranyum atomu vardır:

    N = 0.00720 ρ N_A / M_w
      = 0.00720 × 1.060 × 10⁴ × 6.022 × 10²³ / 0.270 = 1.702 × 10²⁶ 1/m³

### A3. Isı üretimi
Fisyon başına ısı E_f = 0.8000 ΔE = 166.9 MeV = 2.674 × 10⁻¹¹ J. Birim hacimde saniyede Nσ_fφ fisyon olur:

    Q = N σ_f φ E_f = 4.917 × 10⁸ W/m³

### A4. Merkez ile yüzey arasındaki sıcaklık farkı
Q^x a^y λ^z sıcaklık boyutunda olmalıdır. [Q] = M L⁻¹ T⁻³, [a] = L, [λ] = M L T⁻³ K⁻¹:

    K      :  −z = 1            → z = −1
    M, T   :  x + z = 0         → x = 1
    L      :  −x + y + z = 0    → y = 2

    F = Q a²/λ,    T_c − T_s = Q a²/(4λ)

1/4 katsayısı ısı denkleminden gelir. Durağan durumda Q ve λ sabit, yüzey sıcaklığı çevre boyunca aynı, çubuk uzunluğuna göre ince ve eksen boyunca iletim ihmal edilebilir olsun. Sıcaklık bu durumda yalnızca r'ye bağlıdır. Yarıçapı r olan iç silindirin birim uzunluğunda üretilen ısı yan yüzeyinden çıkar:

    −λ (dT/dr) 2πr = Q πr²   →   T(r) = T_s + Q (a² − r²)/(4λ)

### A5. Yarıçapın üst sınırı
Merkez erime noktasını aşmamalıdır. Isı çubuktan soğutucuya aktığı için T_s ≥ 577.0 K olur. Eşitlik, yüzeyden soğutucuya ısı geçişinin dirençsiz olduğu ideal sınırdır ve yarıçapa üst sınır verir:

    a_u = √(4λ (T_m − T_s)/Q) = √(4 × 3.280 × 2561 / 4.917 × 10⁸) = 8.267 × 10⁻³ m

Gerçekte yüzey soğutucudan sıcaktır. İzin verilen yarıçap bu yüzden a_u'dan küçüktür.

## B. Yavaşlatıcı

### B1. Kütle merkezi çerçevesi
Çarpışmadan önce nötronun hızı v_b − v_m, atomun hızı −v_m'dir ve ikisi zıt yönlüdür. Çarpışmadan sonra nötronun hızı v_a − v_m olur ve bu vektör çarpışmadan önceki v_b − v_m yönüyle θ açısı yapar. Atom nötronun tersi yönünde gider.

### B2. Süratler
Kütle merkezinin hızı v_m = v_b/(A + 1). Çarpışmadan önceki süratler

    |v_b − v_m| = A v_b/(A + 1),    |v_m| = v_b/(A + 1)

Bu çerçevede toplam momentum sıfırdır, yani v = AV. Esnek çarpışmada kinetik enerji korunduğu için süratler değişmez:

    v = A v_b/(A + 1),    V = v_b/(A + 1)

### B3. Enerji oranı
Vektör olarak v_a = (v_a − v_m) + v_m. v_m, çarpışmadan önceki v_b − v_m ile aynı yönde olduğundan toplanan iki vektör arasındaki açı θ'dır:

    v_a² = v² + v_m² + 2 v v_m cos θ

    G = E_a/E_b = (A² + 1 + 2A cos θ)/(A + 1)²

(1 + α)/2 = (A² + 1)/(A + 1)² ve (1 − α)/2 = 2A/(A + 1)² olduğundan

    G(α, θ) = [(1 + α) + (1 − α) cos θ]/2

### B4. En büyük kayıp
G, θ = π iken en küçük değeri α'yı alır (kafa kafaya çarpışma):

    f_l = 1 − α = 1 − (19/21)² = 0.181

## C. Reaktör

### C1. Boyutlar
V = πR²H sabitken 1/R² = πH/V. En aza indirilecek ifade

    B²(H) = 2.405² πH/V + π²/H²

    dB²/dH = 2.405² π/V − 2π²/H³ = 0   →   (2.405/R)² = 2 (π/H)²

İkinci türev 6π²/H⁴ > 0 olduğundan bu en küçük değerdir. Durağan durum koşulu

    k₁ B² = k₂   →   3 (π/H)² = k₂/k₁ = 0.86063 1/m²

    H = π √(3k₁/k₂) = 5.865 m
    R = 2.405 √(3k₁/(2k₂)) = 3.175 m

Aynı sonuç ters yönden de okunur: verilen k₁ ve k₂ ile durağan durumda çalışabilen silindirlerin en küçük hacimlisi budur, V = 185.8 m³. Örneğin R = 4 m seçilirse durağan durum için H = 4.45 m gerekir ve hacim 223.5 m³ olur.

### C2. Kanal sayısı ve yakıt kütlesi
Kare örgüde her kanala 0.286² m² alan düşer:

    F_n = πR²/0.286² = 387.2   →   387

    M = 387 × π × (3.617 × 10⁻²)² × 5.865 × 1.060 × 10⁴ = 9.889 × 10⁴ kg

## Karşılaştırma

| | bu çözüm | resmi çözüm |
|---|---|---|
| ΔE | 208.7 MeV | 208.684 MeV |
| N | 1.702 × 10²⁶ 1/m³ | 1.702 × 10²⁶ 1/m³ |
| Q | 4.917 × 10⁸ W/m³ | 4.917 × 10⁸ W/m³ |
| a_u | 8.267 × 10⁻³ m | 8.267 × 10⁻³ m |
| f_l | 0.181 | 0.181 |
| R | 3.175 m | 3.175 m |
| H | 5.865 m | 5.866 m |
| F_n | 387 | 387 |
| M | 9.889 × 10⁴ kg | 9.892 × 10⁴ kg |

Yuvarlanmamış değer H = 5.86547 m, dört basamakta 5.865 m'dir. Resmi çözümdeki 5.866 m büyük olasılıkla ara yuvarlamadan gelir; π = 3.142 alınırsa 5.866 m bulunur. Resmi çözüm H için kabul aralığını 5.870–5.890 m olarak verir; kendi sonucu 5.866 m bu aralığın dışında kalır.

## Sayısal denetim
- A4, A5: Isı denklemi sınır değer problemi olarak çözüldü; a = a_u için merkez sıcaklığı 3138.0 K.
- B2, B3: 1000 rastgele A ve θ için çarpışma vektörel kuruldu; momentum, enerji ve G formülü 1 × 10⁻¹⁵ mertebesinde sağlandı.
- C1: k₁B² = k₂ koşulu altında hacim sayısal olarak en aza indirildi; R = 3.17507 m, V = 185.763 m³, formülle aynı.
- C2: Merkezleri R içinde kalan kanallar örgü konumuna göre sayıldığında 385 ile 392 arası bulunur. 387 bir alan kestirimidir, kesin bir dizilim sayısı değildir.

## D. Sorunun ötesi

![Reaktör biçimi ve hacim](output/ipho-2015-q3.gif)

Bu bölüm resmi çözümde yoktur. Sonuçlar sorunun modelinden çıkar. Dışarıdan yalnızca D3'te resmi çözümün notundaki güç ve verim, D4'te 2 MeV ve 0.025 eV enerjileri ile hafif çekirdeklerin kütle numaraları alınır. B² = k₂/k₁ = 0.86063 1/m² ile gösterilir.

### D1. En küçük hacim ve biçim
Kaçağın yarıçap yönündeki payı p = (2.405/R)²/B² olsun, 0 < p < 1. Durağan durumda eksen yönündeki pay 1 − p'dir:

    R = 2.405/(B√p),    H = π/(B√(1 − p))
    V(p) = π² 2.405² / (B³ p √(1 − p))

Aritmetik-geometrik ortalama eşitsizliğinden

    (p/2)(p/2)(1 − p) ≤ (1/3)³   →   p √(1 − p) ≤ 2/(3√3)

ve eşitlik yalnızca p = 2/3 iken sağlanır. Buradan durağan durumdaki her silindir için

    V ≥ V_min = (3√3/2) π² 2.405²/B³ = 185.8 m³
    V/V_min = 2/(3√3 p √(1 − p))

Son eğride k₁ ve k₂ yoktur; bu modeldeki bütün silindirler için aynıdır. En iyi oran da malzemeden bağımsızdır:

    2R/H = 2 × 2.405/(π√2) = 1.083

En küçük değerin çevresi yatıktır:

| fazla hacim | 2R/H aralığı |
|---|---|
| %1 | 0.956 – 1.221 |
| %5 | 0.818 – 1.410 |
| %10 | 0.727 – 1.562 |

Kanal aralığı ve kanal yarıçapı sabitken yakıt kütlesi hacimle orantılıdır. Biçim en iyi orandan belirgin biçimde sapsa bile gereken yakıt az değişir.

Aynı B² için diğer biçimler, akının dış yüzeyde sıfır alındığı çıplak ve homojen reaktör modelinde:

| biçim | koşul | V_min B³ | hacim |
|---|---|---|---|
| küre | B = π/R | (4/3)π⁴ = 129.9 | 162.7 m³ |
| silindir | yukarıda | 148.3 | 185.8 m³ |
| dikdörtgen prizma | küp, B² = 3(π/a)² | 3√3 π³ = 161.1 | 201.8 m³ |

Silindir küreden %14.2 büyüktür. Kürenin bütün biçimler içinde en iyisi olduğu Faber–Krahn eşitsizliğinin sonucudur; burada ispatlanmaz.

### D2. Erime sınırı yarıçapı değil, birim uzunluktaki gücü sınırlar
Çubuğun birim uzunluğundaki ısı gücü q′ = πa²Q. A4'teki bağıntı yerine konursa

    q′ = 4π λ (T_c − T_s)

Yarıçap sadeleşir. T_c ≤ T_m ve T_s = 577.0 K için

    q′ ≤ 4π × 3.280 × 2561 = 1.056 × 10⁵ W/m = 106 kW/m

İçi dolu silindirik bir çubuk ne kadar kalın olursa olsun, T_s ≥ 577.0 K iken bir metresinden bundan fazla ısı alınamaz. A5'teki a_u, verilen Q'da bu sınıra karşılık gelen yarıçaptır. Sonuç A4'ün varsayımlarına bağlıdır: λ sabit, Q kesit boyunca düzgün, eksen boyunca iletim yok. İçi boş çubukta sınır farklıdır.

### D3. Akı düzgün değilse güç
A3 akıyı düzgün sayar. C'deki 2.405 ve π sayıları ise silindirde

    ψ(r, z) = ψ₀ J₀(j₀ r/R) cos(πz/H)

biçiminden gelir. j₀ = 2.40483, J₀'ın ilk sıfırıdır; soruda 2.405'e yuvarlanmıştır. Silindir hacmi üzerinden alınan ortalamaya göre tepe değerin oranı yarıçap yönünde j₀/(2J₁(j₀)) = 2.316, eksen yönünde π/2 = 1.571, toplamda 3.638'dir.

Yakıt hacmi 387 kanal için 9.330 m³'tür. φ = 2.000 × 10¹⁸ 1/(m² s) bütün yakıtta geçerli olsaydı ısı gücü 4.59 GW olurdu. Aynı değer yalnızca merkezdeki tepe akı ise

    P = 4.59 GW / 3.638 = 1.26 GW

Resmi çözümün notunda 573 MW elektrik gücüne ulaşmak için %12.5 verim varsayılır. Tepe akı yorumunda aynı güç için gereken verim %45 olur. Akının biçimi farkın büyük bölümünü açıklar, tamamını açıklamaz.

### D4. Yavaşlatma için çarpışma sayısı

![Nötronun yavaşlatılması](output/slowing-down.png)
Saçılma kütle merkezi çerçevesinde izotrop alınırsa E_a/E_b oranı [α, 1] aralığında düzgün dağılır. Bir çarpışmada ln E'nin azalması u olsun:

    ξ = ⟨u⟩ = 1 + α ln α/(1 − α),   A = 1 için ξ = 1

2 MeV'den 0.025 eV'ye inmek için L = ln(2 × 10⁶/0.025) = 18.198 kadar azalma gerekir. Kaba tahmin L/ξ'dir. Nötron, toplam azalma ilk kez L'ye ulaştığında durur ve eşik son çarpışmada aşılır. Bu yüzden ortalama sayı daha büyüktür. Yenileme kuramı, L bir çarpışmadaki en büyük azalmadan çok büyükken şunu verir:

    ⟨n⟩ ≈ L/ξ + ⟨u²⟩/(2ξ²)

A = 1'de u üstel dağılır, çarpışma sayısı 1 + Poisson(L) olur ve ⟨n⟩ = L + 1 tam eşitliktir.

| hedef | A | L/ξ | düzeltilmiş | Monte Carlo |
|---|---|---|---|---|
| hidrojen | 1 | 18.20 | 19.20 | 19.21 ± 0.01 |
| döteryum | 2 | 25.09 | 25.89 | 25.89 ± 0.01 |
| karbon | 12 | 115.34 | 116.03 | 116.02 ± 0.01 |
| sorudaki D₂O, 20 u | 20 | 188.09 | 188.77 | 188.77 ± 0.01 |

Monte Carlo sütunu 400 000 nötronun ortalaması ve standart hatasıdır. Hedef çekirdekler duruyor kabul edilir; ısıl hareket ve kimyasal bağ hesaba katılmaz.

Hızlı nötron D₂O molekülünün bütünüyle değil, tek tek çekirdeklerle çarpışır. Bu yüzden 20 u varsayımı ağır suyun yavaşlatma gücünü olduğundan küçük gösterir. Döteryum satırı da tek başına ağır suyu temsil etmez, oksijenle çarpışmalar sayıyı artırır. B4'ün sonucu yalnızca sorunun varsayımı altında geçerlidir.

## Biçimsel ispat (Lean 4, `lean/Reactor.lean`)

Biçimsel ispat (formal proof), bilgisayarın her adımını denetlediği ispattır.

```lean
-- Kaçak payı p için ortak eşitsizlik
theorem share_bound {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    p ^ 2 * (1 - p) ≤ 4 / 27
theorem share_eq_iff {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    p ^ 2 * (1 - p) = 4 / 27 ↔ p = 2 / 3

-- C-1, D1: en küçük hacimli silindir (j = 2.405)
theorem cylinder_volume_ge {j R H B : ℝ} (hj : 0 < j) (hR : 0 < R)
    (hH : 0 < H) (hB : 0 < B) (h : (j / R) ^ 2 + (Real.pi / H) ^ 2 = B ^ 2) :
    3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3 ≤ Real.pi * R ^ 2 * H
theorem cylinder_volume_eq_iff {j R H B : ℝ} (hj : 0 < j) (hR : 0 < R)
    (hH : 0 < H) (hB : 0 < B) (h : (j / R) ^ 2 + (Real.pi / H) ^ 2 = B ^ 2) :
    Real.pi * R ^ 2 * H = 3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3 ↔
    (j / R) ^ 2 = 2 * (Real.pi / H) ^ 2

-- C-1: sabit hacimde en az kaçak
theorem leakage_min {j R H R0 H0 : ℝ} (hj : 0 < j) (hR : 0 < R) (hH : 0 < H)
    (hR0 : 0 < R0) (hH0 : 0 < H0) (hV : R ^ 2 * H = R0 ^ 2 * H0)
    (hopt : (j / R0) ^ 2 = 2 * (Real.pi / H0) ^ 2) :
    (j / R0) ^ 2 + (Real.pi / H0) ^ 2 ≤ (j / R) ^ 2 + (Real.pi / H) ^ 2

-- C-1: sayısal sonuç
theorem dimensions {R H : ℝ} (hR : 0 < R) (hH : 0 < H)
    (hs : 0.01021 * ((2.405 / R) ^ 2 + (Real.pi / H) ^ 2) = 0.008787)
    (hopt : (2.405 / R) ^ 2 = 2 * (Real.pi / H) ^ 2) :
    3.1750 < R ∧ R < 3.1751 ∧ 5.8654 < H ∧ H < 5.8655

-- D1: dikdörtgen prizma
theorem box_volume_ge {a b c B : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hB : 0 < B) (h : Real.pi ^ 2 * (1 / a ^ 2 + 1 / b ^ 2 + 1 / c ^ 2) = B ^ 2) :
    3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3 ≤ a * b * c
theorem box_volume_eq_iff {a b c B : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hB : 0 < B) (h : Real.pi ^ 2 * (1 / a ^ 2 + 1 / b ^ 2 + 1 / c ^ 2) = B ^ 2) :
    a * b * c = 3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3 ↔ a = b ∧ b = c

-- B-3, B-4: enerji oranı
noncomputable def alpha (A : ℝ) : ℝ := ((A - 1) / (A + 1)) ^ 2
noncomputable def G (A θ : ℝ) : ℝ := (A ^ 2 + 2 * A * Real.cos θ + 1) / (A + 1) ^ 2
theorem G_eq {A : ℝ} (hA : 1 ≤ A) (θ : ℝ) :
    G A θ = ((1 + alpha A) + (1 - alpha A) * Real.cos θ) / 2
theorem G_bounds {A : ℝ} (hA : 1 ≤ A) (θ : ℝ) : alpha A ≤ G A θ ∧ G A θ ≤ 1
theorem G_backward {A : ℝ} (hA : 1 ≤ A) : G A Real.pi = alpha A
theorem max_loss : 1 - alpha 20 = 80 / 441

-- A-4, D2: yakıt çubuğu
theorem pin_temperature {T T' : ℝ → ℝ} {Q lam a : ℝ} (hl : 0 < lam) (ha : 0 < a)
    (hc : ContinuousOn T (Set.Icc 0 a))
    (hd : ∀ r ∈ Set.Ioo 0 a, HasDerivAt T (T' r) r)
    (he : ∀ r ∈ Set.Ioo 0 a, -lam * T' r * (2 * Real.pi * r) = Q * (Real.pi * r ^ 2)) :
    T 0 - T a = Q * a ^ 2 / (4 * lam)
theorem linear_power {T T' : ℝ → ℝ} {Q lam a : ℝ} (hl : 0 < lam) (ha : 0 < a)
    (hc : ContinuousOn T (Set.Icc 0 a))
    (hd : ∀ r ∈ Set.Ioo 0 a, HasDerivAt T (T' r) r)
    (he : ∀ r ∈ Set.Ioo 0 a, -lam * T' r * (2 * Real.pi * r) = Q * (Real.pi * r ^ 2)) :
    Real.pi * a ^ 2 * Q = 4 * Real.pi * lam * (T 0 - T a)
```

En küçük hacim, 4/27 − p²(1 − p) = (p − 2/3)²(p + 1/3) özdeşliğine dayanır. Yakıt çubuğunda T(r) + Qr²/(4λ) fonksiyonunun türevinin sıfır olduğu gösterilir; ortalama değer teoremi bu fonksiyonun merkezde ve yüzeyde aynı değeri aldığını verir.

**Kapsam.** Lean dosyası fiziksel modeli değil, modelden çıkan matematiksel adımı ispatlar:

- C-1, D1: Kaçak formülü ve durağan durum koşulu hipotezdir. Nötron difüzyonundan türetilmez.
- B-3: G tanım olarak verilir. Momentum ve enerji korunumundan elde edilmesi çözümdedir.
- A-4: Isı dengesi (0, a) üzerinde hipotezdir.
- D1'deki küre değeri ve Faber–Krahn eşitsizliği, D3 ve D4 Lean'de yoktur.

Bütün teoremler yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. Sürümler: Lean 4.36.0, Mathlib v4.36.0.

## Çalıştırma

```
python solve.py            # PNG'ler + GIF
python solve.py --no-gif   # yalnızca PNG'ler

cd lean && lake exe cache get && lake build
```

---

**English summary.** IPhO 2015 Theory Problem 3 ("The Design of a Nuclear Reactor"), restated and solved. Fuel pin: 208.7 MeV per fission, Q = 4.917 × 10⁸ W/m³, maximum radius 8.27 mm. Moderator: elastic scattering, maximum fractional loss 0.181 for a 20 u target. Reactor: R = 3.175 m, H = 5.865 m, 387 channels, 98.9 t of UO₂. Beyond the problem: a material-independent curve V/V_min for all steady-state cylinders (optimum 2R/H = 1.083), comparison with the sphere and the cube, a radius-independent limit of 106 kW/m on the linear power, the peak-to-average flux ratio 3.638, and the mean number of collisions needed to slow a neutron from 2 MeV to 0.025 eV with an overshoot correction checked by Monte Carlo. The optimal cylinder and box, the numerical dimensions, the bounds on the energy ratio and the pin temperature relation are formally proved in Lean 4 with Mathlib. License: code MIT, other content CC BY 4.0.
