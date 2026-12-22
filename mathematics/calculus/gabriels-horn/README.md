# Cebrail'in Borusu

![Cebrail'in Borusu](output/gabriels-horn.png)

## Problem

İçi sonlu miktarda boyayla doldurulabilen ama dış yüzeyi hiçbir sonlu miktardaki boyayla kaplanamayan bir cisim olabilir mi?

Evangelista Torricelli bu cismi 1641'de inceledi ve 1644'te *Opera geometrica* içinde yayımladı. İntegral hesabı henüz yoktu; hacmi Cavalieri'nin bölünmezler yöntemiyle buldu. Sonsuz uzunlukta ama sonlu hacimli bir cismin varlığı dönemin filozoflarını uzun süre meşgul etti.

## Cisim

$y = 1/x$ eğrisi, $x \geq 1$ için $x$ ekseni etrafında döndürülür. $x$ noktasındaki kesit, yarıçapı

$$r(x) = \frac{1}{x}$$

olan bir dairedir. Ağız yarıçapı 1'dir; boru sonsuza uzanır ve incelir ama ekseni hiçbir zaman kesmez.

## Hacim: sonlu

Kesit alanı $A(x) = \pi r^2 = \pi / x^2$. Üst sınır $L$ alınıp $L \to \infty$ limitine bakılır:

$$V(L) = \pi \int_1^{L} x^{-2}\thinspace dx = \pi \left[-\frac{1}{x}\right]_1^{L} = \pi \left(1 - \frac{1}{L}\right)$$

$$V = \lim_{L \to \infty} V(L) = \pi$$

## Yüzey alanı: sonsuz

Dönel yüzey alanı formülü $S = 2\pi \int y \sqrt{1 + (y')^2}\thinspace dx$. Burada $y' = -1/x^2$, $(y')^2 = 1/x^4$:

$$S(L) = 2\pi \int_1^{L} \frac{1}{x} \sqrt{1 + \frac{1}{x^4}}\thinspace dx$$

$\sqrt{1 + 1/x^4} > 1$ olduğundan integral, daha küçük bir integralle alttan sınırlanır (karşılaştırma testi). $L > 1$ için:

$$S(L) > 2\pi \int_1^{L} \frac{dx}{x} = 2\pi \ln L$$

$L \to \infty$ iken $\ln L \to \infty$, dolayısıyla $S = \infty$.

### Kapalı formül

$t = x^2$ dönüşümüyle integralin ilkel fonksiyonu bulunur:

$$\int \frac{1}{x}\sqrt{1 + \frac{1}{x^4}}\thinspace dx = \frac{1}{2}\left(\operatorname{arsinh}(x^2) - \frac{\sqrt{x^4 + 1}}{x^2}\right) + C$$

$$S(L) = \pi\left(\operatorname{arsinh}(L^2) - \frac{\sqrt{L^4 + 1}}{L^2} + \sqrt{2} - \operatorname{arsinh} 1\right)$$

Büyük $L$ için $\operatorname{arsinh}(L^2) \approx \ln(2L^2)$ olduğundan alan ile alt sınır arasındaki fark bir sabite yerleşir:

$$\lim_{L \to \infty}\left(S(L) - 2\pi \ln L\right) = \pi\left(\ln 2 - 1 + \sqrt{2} - \operatorname{arsinh} 1\right) \approx 0.70996$$

## Neden

$\int_1^\infty x^{-p}\thinspace dx$ yalnızca $p > 1$ için yakınsar.

| Büyüklük | Büyük $x$ için integralin terimi | $p$ | Sonuç |
|---|---|---:|---|
| Uzunluk | $1$ | 0 | $\infty$ |
| Hacim | $\pi r^2 = \pi / x^2$ | 2 | $\pi$ |
| Yüzey alanı | $\approx 2\pi r = 2\pi / x$ | 1 | $\infty$ |

Hacim yarıçapın karesiyle küçüldüğü için toplam sonlu kalır. Yüzey alanı yarıçapın birinci kuvvetiyle küçülür; bu yeterince hızlı değildir.

Aynı şey on katlarla daha açık görünür. $u = \log_{10} x$ alınırsa $dx = x \ln 10\thinspace du$ olur. Birim on kat başına katkı yoğunluğu:

$$\frac{dV}{du} = \frac{\pi \ln 10}{x}, \qquad \frac{dS}{du} = 2\pi \ln 10 \sqrt{1 + \frac{1}{x^4}} \thickspace \approx\thickspace  2\pi \ln 10 \approx 14.47$$

Boru 1'den 10'a, 10'dan 100'e, 100'den 1000'e uzadıkça yüzey alanına her seferinde yaklaşık aynı miktar eklenir; sonsuz sayıda on kat olduğu için toplam sonsuzdur. Hacme eklenen miktar ise her on katta 10 kat küçülür. $[10^k, 10^{k+1}]$ aralıklarının gerçek katkıları:

$$\Delta V_k = 0.9\pi \cdot 10^{-k}, \qquad \Delta S_k > 2\pi \ln 10$$

Hacim katkıları bir geometrik seri oluşturur: $\sum_{k \geq 0} 0.9\pi \cdot 10^{-k} = \pi$. Alan için $n \geq 1$ olmak üzere $S(10^n) > n \cdot 2\pi \ln 10$ olur ve bu sınır sonsuza gider.

## Animasyon

Kamera boru boyunca $x = 1$'den $x = 10^6$'ya ilerler. $x$ ekseni logaritmiktir ve dikey ölçek kamerayla birlikte büyür (sol üstteki etiket). $1/x$ eğrisi bu çizimde her on katta aynı görünür: Boru boyunca ne kadar ilerlenirse ilerlensin boru aynı şekilde incelerek devam eder ve hiç bitmez. Kameranın geride bıraktığı kısım boyayla doludur. Alttaki grafik birim on kat başına katkı yoğunluğudur: Alan çizgisi düz kalır, hacim çizgisi sıfıra iner.

## Boya paradoksu

Gerçek boyanın sabit bir kalınlığı ($\varepsilon > 0$) vardır. Dış yüzeyi bu kalınlıkta boyamak için gereken hacim kabaca $\varepsilon \cdot S = \infty$ olur. İçi $\pi$ birim boyayla doldurulduğunda ise iç yüzey "boyanmış" olur, çünkü $x$ noktasındaki boya katmanı en fazla $1/x$ kalınlığındadır ve sıfıra gider.

Bir ince nokta: Sabit kalınlıkta boya, sonsuz uzunluktaki her cismi (silindir dahil) boyamak için sonsuz boya ister. Boruya özgü olan, kalınlığı sıfır olan matematiksel yüzeyin bile alanının sonsuz olmasıdır.

## Sayısal kontrol

`solve.py` hacmi kapalı formdan, yüzey alanını $u = \ln x$ dönüşümüyle sayısal integralden hesaplar:

```
L =        10   V = 2.827433   S = 15.1774   2pi ln L = 14.4676
L =      1000   V = 3.138451   S = 44.1127   2pi ln L = 43.4027
L =   1000000   V = 3.141590   S = 87.5154   2pi ln L = 86.8054
```

Hacim $\pi$'ye yerleşir, yüzey alanı $2\pi \ln L$ ile birlikte büyümeye devam eder.

![Animasyon](output/gabriels-horn.gif)

## Bağımsız doğrulama

### Julia (`julia/solve.jl`)

Aynı sonuçlar ikinci bir dilde, farklı yöntemlerle hesaplanır:

- Symbolics ile $r'(x) = -1/x^2$ türevi alınır ve yüzey alanı integrandının $2\pi r\sqrt{1 + (r')^2}$ formülünden geldiği gösterilir.
- Kapalı formülün türevi integranda eşitlenir. Symbolics $x > 0$ bilgisi olmadan $\sqrt{x^4}$ ifadesini $x^2$'ye indiremediği için fark sembolik olarak sıfıra inmez; sekiz noktada sayısal olarak denetlenir (en büyük fark $1.4 \times 10^{-17}$).
- Kapalı formül, QuadGK sayısal integraliyle karşılaştırılır (en büyük fark $1.4 \times 10^{-14}$).

```
        L |         V(L) |     S(L) kapali |     S(L) QuadGK |       2 pi ln L |   S - 2 pi ln L
       10 |   2.82743339 |   15.1774498748 |   15.1774498748 |   14.4675688248 |    0.7098810500
     1000 |   3.13845106 |   44.1126660633 |   44.1126660633 |   43.4027064745 |    0.7099595888
  1000000 |   3.14158951 |   87.5153725378 |   87.5153725378 |   86.8054129490 |    0.7099595888
```

### Lean 4 (`lean/GabrielsHorn.lean`)

İki sonuç Mathlib ile biçimsel olarak ispatlanır; ispatlar bilgisayar tarafından denetlenir:

```lean
theorem volume_eq :
    (∫ x in Set.Ioi (1:ℝ), π * (1 / x) ^ 2) = π

theorem surface_not_integrable :
    ¬ MeasureTheory.IntegrableOn
        (fun x : ℝ => 2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2))
        (Set.Ioi 1)

theorem surface_lintegral_eq_top :
    (∫⁻ x in Set.Ioi (1:ℝ),
        ENNReal.ofReal (2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2))) = ⊤
```

Üçü de yalnızca Lean'in standart aksiyomlarına (`propext`, `Classical.choice`, `Quot.sound`) dayanır; `sorry` yoktur. İntegrandlar hacim ve dönel yüzey alanı formüllerinden $r(x) = 1/x$ ve $(r'(x))^2 = (1/x^2)^2$ yazılarak elde edilmiştir. Hacim ve yüzey alanı tek değişkenli integral formülleriyle tanımlanır. Mathlib'de dönel yüzey alanının geometrik bir tanımı olmadığı için yüzey alanı formülü tanım olarak alınır. Hacim formülünün cismin üç boyutlu ölçüsüne eşit olduğu ise ayrıca ispatlanmaz. İspatlanan, bu integrallerin değeridir. Türevin kendisi ayrıca `deriv_radius` lemmasında ispatlanır.

Sürümler: Lean 4.36.0, Mathlib v4.36.0, Julia 1.13.5.

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG

cd julia && julia --project=. -e 'using Pkg; Pkg.instantiate()' && julia --project=. solve.jl

cd lean && lake exe cache get && lake build
```

## Kaynak

P. Mancosu, E. Vailati, "Torricelli's Infinitely Long Solid and Its Philosophical Reception in the Seventeenth Century", *Isis* 82 (1991), 50–70.

---

**English.** Gabriel's horn is the surface of revolution of $y = 1/x$, $x \geq 1$. Its volume is $\pi$, but its surface area diverges: for the horn cut at $x = L > 1$ the surface area exceeds $2\pi \ln L$. Every tenfold increase in $x$ adds more than $2\pi \ln 10 \approx 14.47$ to the area, while the volume added shrinks tenfold. `solve.py` draws the horn on a logarithmic axis, plots these per-decade contributions, and computes both quantities up to $L = 10^6$. The closed form $S(L) = \pi(\operatorname{arsinh} L^2 - \sqrt{L^4+1}/L^2 + \sqrt{2} - \operatorname{arsinh} 1)$ is checked in Julia, and both results (volume $= \pi$, surface integral $= \infty$) are formally proved in Lean 4 with Mathlib.
