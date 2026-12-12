# phys-math-porn

Matematik ve fizik problemlerinin Python ve C ile çözümleri. Her problem kendi klasöründedir: problem, model, adım adım çözüm ve kaynak `README.md` içinde, kod `solve.py` veya `solve.c` içinde, görseller `output/` içinde.

## İçindekiler

### Matematik

| Konu | Problem | Dil |
|---|---|---|
| Analiz | [Torricelli borazanı](mathematics/calculus/gabriels-horn) | Python |
| Geometri | [Johnson teoremi](mathematics/geometry/johnson-theorem) | Python |
| Fraktallar | [Barnsley eğreltiotu](mathematics/fractals/barnsley-fern) | Python |
| Fillotaksi | [Vogel modeli](mathematics/phyllotaxis/vogel-model) | Python |

## Kurulum

```
pip install -r requirements.txt
cd mathematics/geometry/johnson-theorem
python solve.py
```

Her `solve.py` tek komutla çalışır. Rastgelelik kullanan çözümlerde tohum sabittir, çıktı her seferinde aynıdır. GIF üretmeden yalnızca PNG için `--no-gif` eklenir.

Görseller ortak bir düzenle çizilir (`common/style.py`): solda çizim, sağda adım adım işlem. Inter yazı tipi kuruluysa kullanılır, değilse varsayılan yazı tipine geçilir.

## Klasör yapısı

```
common/            ortak çizim düzeni
mathematics/
  <konu>/<problem>/
    README.md
    solve.py
    output/
```

---

**English.** Worked solutions to math and physics problems in Python and C. Each problem folder has a README (problem, model, step-by-step solution, references, mostly in Turkish with a short English summary), a single-command `solve.py` or `solve.c`, and generated figures in `output/`. Install with `pip install -r requirements.txt`.
