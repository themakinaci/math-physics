# Torricelli borazanı (Cebrail'in borazanı)

![Torricelli borazanı](output/gabriels-horn.png)

## Problem

İçi sonlu miktarda boyayla doldurulabilen, ama dış yüzeyi hiçbir sonlu miktardaki boyayla kaplanamayan bir cisim olabilir mi?

Evangelista Torricelli bu cismi 1641'de inceledi ve 1644'te *Opera geometrica* içinde yayımladı. İntegral hesabı henüz yoktu; hacmi Cavalieri'nin bölünmezler yöntemiyle buldu. Sonsuz uzunlukta ama sonlu hacimli bir cisim, dönemin filozoflarını uzun süre meşgul etti.

## Cisim

$y = 1/x$ eğrisi, $x \geq 1$ için $x$ ekseni etrafında döndürülür. $x$ noktasındaki kesit, yarıçapı

$$r(x) = \frac{1}{x}$$

olan bir dairedir. Ağız yarıçapı 1'dir; borazan sonsuza uzanır ve incelir, ama ekseni hiçbir zaman kesmez.

## Hacim: sonlu

Kesit alanı $A(x) = \pi r^2 = \pi / x^2$. Üst sınır $L$ alınıp $L \to \infty$ limitine bakılır:

$$V(L) = \pi \int_1^{L} x^{-2}\,dx = \pi \left[-\frac{1}{x}\right]_1^{L} = \pi \left(1 - \frac{1}{L}\right)$$

$$V = \lim_{L \to \infty} V(L) = \pi$$

## Yüzey alanı: sonsuz

Dönel yüzey alanı formülü $S = 2\pi \int y \sqrt{1 + (y')^2}\,dx$. Burada $y' = -1/x^2$, $(y')^2 = 1/x^4$:

$$S(L) = 2\pi \int_1^{L} \frac{1}{x} \sqrt{1 + \frac{1}{x^4}}\,dx$$

$\sqrt{1 + 1/x^4} > 1$ olduğundan integral, daha küçük bir integralle alttan sınırlanır (karşılaştırma testi):

$$S(L) > 2\pi \int_1^{L} \frac{dx}{x} = 2\pi \ln L$$

$L \to \infty$ iken $\ln L \to \infty$, dolayısıyla $S = \infty$.

## Neden

$\int_1^\infty x^{-p}\,dx$ yalnızca $p > 1$ için yakınsar.

| Büyüklük | Büyük $x$ için integralin terimi | $p$ | Sonuç |
|---|---|---:|---|
| Uzunluk | $1$ | 0 | $\infty$ |
| Hacim | $\pi r^2 = \pi / x^2$ | 2 | $\pi$ |
| Yüzey alanı | $\approx 2\pi r = 2\pi / x$ | 1 | $\infty$ |

Hacim yarıçapın karesiyle küçüldüğü için toplam sonlu kalır. Yüzey alanı yarıçapın birinci kuvvetiyle küçülür; bu yeterince hızlı değildir.

Aynı şey on katlarla daha açık görünür. $u = \log_{10} x$ alınırsa $dx = x \ln 10\,du$ olur ve her on katın katkısı:

$$\frac{dV}{du} = \frac{\pi \ln 10}{x}, \qquad \frac{dS}{du} = 2\pi \ln 10 \sqrt{1 + \frac{1}{x^4}} \;\approx\; 2\pi \ln 10 \approx 14.47$$

Borazan 1'den 10'a, 10'dan 100'e, 100'den 1000'e uzadıkça yüzey alanına her seferinde yaklaşık aynı miktar eklenir; sonsuz sayıda on kat olduğu için toplam sonsuzdur. Hacme eklenen miktar ise her on katta 10 kat küçülür ve toplam, geometrik dizi gibi sonlu kalır.

## Animasyon

Kamera borazanın içinden $x = 1$'den $x = 10^6$'ya ilerler. $x$ ekseni logaritmiktir ve dikey ölçek kamerayla birlikte büyür (sol üstteki etiket). $1/x$ eğrisi bu çizimde her on katta aynı görünür: borazan ne kadar ilerlenirse ilerlensin aynı şekilde incelerek devam eder, hiç bitmez. Kameranın geride bıraktığı kısım boyayla doludur. Alttaki grafik her on katın katkısıdır: alan çizgisi düz kalır, hacim çizgisi sıfıra iner.

## Boya paradoksu

Gerçek boyanın sabit bir kalınlığı ($\varepsilon > 0$) vardır. Dış yüzeyi bu kalınlıkta boyamak için gereken hacim kabaca $\varepsilon \cdot S = \infty$ olur. İçi $\pi$ birim boyayla doldurulduğunda ise iç yüzey "boyanmış" olur, çünkü $x$ noktasındaki boya katmanı en fazla $1/x$ kalınlığındadır ve sıfıra gider.

Bir ince nokta: sabit kalınlıkta boya, sonsuz uzunluktaki her cismi (silindir dahil) boyamak için sonsuz boya ister. Borazana özgü olan, kalınlığı sıfır olan matematiksel yüzeyin bile alanının sonsuz olmasıdır.

## Sayısal kontrol

`solve.py` hacmi kapalı formdan, yüzey alanını $u = \ln x$ dönüşümüyle sayısal integralden hesaplar:

```
L =        10   V = 2.827433   S = 15.1774   2pi ln L = 14.4676
L =      1000   V = 3.138451   S = 44.1127   2pi ln L = 43.4027
L =   1000000   V = 3.141590   S = 87.5154   2pi ln L = 86.8054
```

Hacim $\pi$'ye yerleşir, yüzey alanı $2\pi \ln L$ ile birlikte büyümeye devam eder.

![Animasyon](output/gabriels-horn.gif)

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG
```

## Kaynak

P. Mancosu, E. Vailati, "Torricelli's Infinitely Long Solid and Its Philosophical Reception in the Seventeenth Century", *Isis* 82 (1991), 50–70.

---

**English.** Gabriel's horn (Torricelli's trumpet) is the surface of revolution of $y = 1/x$, $x \geq 1$. Its volume is $\pi$, but its surface area diverges, bounded below by $2\pi \ln L$. `solve.py` draws the horn, compares $\pi/x^2$ with $2\pi/x$, and computes both quantities up to $L = 10^6$.
