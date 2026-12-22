# Vogel modeli

![Vogel modeli](output/vogel-model.png)

## Problem

Ayçiçeği tablasındaki tohumlar boşluk bırakmadan nasıl dizilir, ve neden sarmal sayıları hep Fibonacci sayılarıdır?

## Model

1. **Altın açı.** Tam tur altın oranla bölünür, küçük parça alınır:

$$\varphi = \frac{1+\sqrt{5}}{2}, \qquad \alpha = 360^\circ\thinspace (2-\varphi) = \pi\thinspace (3-\sqrt{5})\ \text{rad} \approx 137.508^\circ$$

2. **Açı ve yarıçap.** $n$. tohum bir öncekinden $\alpha$ kadar döner. Her tohum aynı alanı kaplasın diye ilk $n$ tohumun kapladığı alan $n$ ile orantılıdır, $\pi r^2 \propto n$, yani yarıçap $\sqrt{n}$ ile büyür:

$$\theta_n = n\thinspace \alpha, \qquad r_n = c\sqrt{n}$$

3. **Konum.**

$$x_n = r_n \cos\theta_n, \qquad y_n = r_n \sin\theta_n$$

## Neden bu açı

$\alpha/360^\circ$ rasyonel bir sayı $p/q$ olsaydı tohumlar $q$ tane düz kola dizilir, kolların arasında boşluk kalırdı. Rasyonele çok yakın bir açı da uzun süre aynı şeyi yapar. $\varphi$'nin sürekli kesir açılımı $[1; 1, 1, 1, \dots]$ olduğundan kesirlerle en zor yaklaşılan irrasyonel sayıdır; bu yüzden tohumlar hiçbir doğrultuda üst üste binmez ve disk boşluksuz dolar. Gözün gördüğü sarmalların sayısı $\alpha/360^\circ = 1/\varphi^2$ oranının en iyi kesir yaklaşımlarının (1/3, 2/5, 3/8, 5/13, ...) paydalarıdır: ardışık Fibonacci sayıları (21, 34, 55, ...).

Animasyonda açı 136°'den altın açıya yaklaşır. Başta düz kollar görünür, altın açıda kollar kaybolur.

![Animasyon](output/vogel-model.gif)

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG
```

## Kaynak

H. Vogel, "A better way to construct the sunflower head", *Mathematical Biosciences* 44 (1979), 179–189.

---

**English.** Vogel's model places seed $n$ at angle $n \cdot 137.508^\circ$ and radius $c\sqrt{n}$. The golden angle is the hardest angle to approximate by fractions, so seeds never line up and the disk fills evenly. `solve.py` draws 1200 seeds and animates the angle approaching the golden angle.
