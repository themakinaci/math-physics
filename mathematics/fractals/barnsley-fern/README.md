# Barnsley eğreltiotu

![Barnsley eğreltiotu](output/barnsley-fern.png)

## Problem

Dört basit afin dönüşüm ve rastgele seçimle bir eğreltiotu yaprağı çizilebilir mi?

## Model

Her dönüşüm noktayı döndürür, ölçekler ve kaydırır:

$$x' = a\thinspace x + b\thinspace y + e, \qquad y' = c\thinspace x + d\thinspace y + f$$

| | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $p$ | yaprakta karşılığı |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| $f_1$ | 0 | 0 | 0 | 0.16 | 0 | 0 | 0.01 | sap |
| $f_2$ | 0.85 | 0.04 | −0.04 | 0.85 | 0 | 1.60 | 0.85 | bir sonraki, biraz küçük yaprak |
| $f_3$ | 0.20 | −0.26 | 0.23 | 0.22 | 0 | 1.60 | 0.07 | sol en alt yaprakçık |
| $f_4$ | −0.15 | 0.28 | 0.26 | 0.24 | 0 | 0.44 | 0.07 | sağ en alt yaprakçık |

## Kaos oyunu

1. $(0, 0)$ noktasından başla.
2. Her adımda $f_i$'yi $p_i$ olasılığıyla seç ve son noktaya uygula.
3. Yeni noktayı kaydet, tekrarla.

Dönüşümlerin hepsi daraltan olduğu için noktalar tek bir kümeye yerleşir. Bu küme, dört dönüşümün birlikte değiştirmediği kümedir (çekici):

$$F = f_1(F) \cup f_2(F) \cup f_3(F) \cup f_4(F)$$

Yani yaprak, kendisinin dört küçültülmüş kopyasından oluşur.

## Sonuç

200 000 nokta, sabit tohum 2026:

```
donusum basina secim: {'f1': 2040, 'f2': 170194, 'f3': 13855, 'f4': 13911}
x araligi: -2.182 .. 2.656
y araligi: 0.024 .. 9.998
```

![Animasyon](output/barnsley-fern.gif)

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG
```

## Kaynak

M. F. Barnsley, *Fractals Everywhere*, Academic Press, 1988.

---

**English.** The Barnsley fern is the attractor of an iterated function system of four affine maps. `solve.py` runs the chaos game for 200 000 points with a fixed seed and plots the result.
