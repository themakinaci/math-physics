# phys-math-porn

Matematik ve fizik problemlerinin çözümleri. Hesap ve görseller Python ile yapılır; bazı problemlerde sonuçlar Julia ile ikinci kez hesaplanır ve Lean 4 ile biçimsel olarak ispatlanır. Her problem kendi klasöründedir: problem, model, adım adım çözüm ve kaynak `README.md` içinde, kod `solve.py` içinde, görseller `output/` içinde.

## İçindekiler

### Matematik

| Konu | Problem | Dil |
|---|---|---|
| Analiz | [Cebrail'in Borusu](mathematics/calculus/gabriels-horn) | Python, Julia, Lean |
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

Julia ve Lean kurulumu ilgili problemin README'sindeki "Çalıştırma" bölümündedir.

Görseller ortak bir düzenle çizilir (`common/style.py`): solda çizim, sağda adım adım işlem. Inter yazı tipi kuruluysa kullanılır, değilse varsayılan yazı tipine geçilir.

## Klasör yapısı

```
common/            ortak çizim düzeni
mathematics/
  <konu>/<problem>/
    README.md
    solve.py
    output/
    julia/         (varsa) ikinci hesap
    lean/          (varsa) biçimsel ispat
```

---

**English.** Worked solutions to math and physics problems in Python, with some results recomputed in Julia and formally proved in Lean 4. Each problem folder has a README (problem, model, step-by-step solution, references, mostly in Turkish with a short English summary), a single-command `solve.py`, and generated figures in `output/`. Install with `pip install -r requirements.txt`.
