# math-physics

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25404969.svg)](https://doi.org/10.5281/zenodo.25404969)

Worked mathematics and physics problems: each one is solved and visualised in Python, some are recomputed in Julia and proved in Lean 4, and the dice study runs a C/MuJoCo rigid-body simulation. Every folder holds the problem, the model, a step-by-step solution, the code and its outputs; CI reruns every solution and builds the Lean proofs. Documentation is in Turkish.

Matematik ve fizik problemlerinin çözümleri. Hesap ve görseller Python ile yapılır; bazı problemlerde sonuçlar Julia ile ikinci kez hesaplanır ve Lean 4 ile biçimsel olarak ispatlanır. Her problem kendi klasöründedir: problem, model, adım adım çözüm ve kaynak `README.md` içinde, kod `solve.py` içinde, görseller `output/` içinde.

<p>
  <img src="mathematics/calculus/gabriels-horn/output/gabriels-horn.png" width="24%" alt="Cebrail'in Borusu">
  <img src="mathematics/calculus/oxford-mat-2013-q3/output/oxford-mat-2013-q3.png" width="24%" alt="Kübik eğrinin altındaki alan">
  <img src="mathematics/fractals/barnsley-fern/output/barnsley-fern.png" width="24%" alt="Barnsley eğreltiotu">
  <img src="physics/dynamics/dice-predictability/output/dice-predictability.png" width="24%" alt="Bardakta zar">
</p>

## İçindekiler

### Matematik

| Konu | Problem | Dil |
|---|---|---|
| Analiz | [Cebrail'in Borusu](mathematics/calculus/gabriels-horn) | Python, Julia, Lean |
| Analiz | [Kübik eğrinin altındaki alan](mathematics/calculus/oxford-mat-2013-q3) | Python, Lean |
| Geometri | [Johnson teoremi](mathematics/geometry/johnson-theorem) | Python |
| Fraktallar | [Barnsley eğreltiotu](mathematics/fractals/barnsley-fern) | Python |
| Fillotaksi | [Vogel modeli](mathematics/phyllotaxis/vogel-model) | Python |
| Kombinatorik | [M, X, W dizileri](mathematics/combinatorics/oxford-mat-2009-q7) | Python, Lean |
| Mantık | [Mantıkçıların alnındaki sayılar](mathematics/logic/oxford-mat-2013-q6) | Python |

### Fizik

| Konu | Problem | Dil |
|---|---|---|
| Dinamik | [Bardakta zar: sonuç ne kadar önceden hesaplanabilir?](physics/dynamics/dice-predictability) | Python, C (MuJoCo) |
| Astrofizik | [Kara dul pulsarı (IPhO 2024, Teori 3)](physics/astrophysics/ipho-2024-q3) | Python, Lean |

### Üniversite giriş sınavlarından

Çıkmış giriş sınavı soruları, kaynağıyla birlikte kendi cümlelerimizle yeniden yazılarak çözülür.

| Okul | Sınav | Problem | Konu |
|---|---|---|---|
| University of Oxford | MAT 2009, Soru 7 | [M, X, W dizileri](mathematics/combinatorics/oxford-mat-2009-q7) | Kombinatorik |
| University of Oxford | MAT 2013, Soru 3 | [Kübik eğrinin altındaki alan](mathematics/calculus/oxford-mat-2013-q3) | Analiz |
| University of Oxford | MAT 2013, Soru 6 | [Mantıkçıların alnındaki sayılar](mathematics/logic/oxford-mat-2013-q6) | Mantık |

## Kurulum

```
pip install -r requirements.txt
cd mathematics/geometry/johnson-theorem
python solve.py
```

Her `solve.py` tek komutla çalışır. Rastgelelik kullanan çözümlerde tohum sabittir, çıktı her seferinde aynıdır. GIF üretmeden yalnızca PNG için `--no-gif` eklenir.

Julia ve Lean kurulumu ilgili problemin README'sindeki "Çalıştırma" bölümündedir.

Her commit'te GitHub Actions bütün `solve.py` dosyalarını çalıştırır; Lean klasörlerinden biri değiştiğinde ispatlar derlenir ve `sorry` bulunmadığı denetlenir.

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
physics/
  <konu>/<problem>/
    README.md
    solve.py
    output/
    sim/           (varsa) benzetim kodu ve ham çıktılar
```

## Lisans

Kod [MIT](LICENSE), metinler, görseller, animasyonlar ve veriler [CC BY 4.0](LICENSE-CONTENT.md) lisanslıdır. Serbestçe kullanılabilir; tek koşul atıftır: *themakinaci, math-physics, github.com/themakinaci/math-physics*. Kapsam dışı kalanlar [LICENSE-CONTENT.md](LICENSE-CONTENT.md) içindedir.


---

**English.** Worked solutions to math and physics problems in Python, with some results recomputed in Julia and formally proved in Lean 4. Past university entrance exam questions are included, restated in our own words with their source. Each problem folder has a README (problem, model, step-by-step solution, references, mostly in Turkish with a short English summary), a single-command `solve.py`, and generated figures in `output/`. Install with `pip install -r requirements.txt`. GitHub Actions runs every `solve.py` on each commit and builds the Lean proofs whenever a Lean folder changes. License: code MIT, all other content CC BY 4.0 (attribution: themakinaci, math-physics).
