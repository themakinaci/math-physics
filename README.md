# math-physics

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25404969.svg)](https://doi.org/10.5281/zenodo.25404969)

Worked mathematics and physics problems: each one is solved and visualised in Python, some are recomputed in Julia and proved in Lean 4, and the dice study runs a C/MuJoCo rigid-body simulation. Every folder holds the problem, the model, a step-by-step solution, the code and its outputs; CI reruns every solution and builds the Lean proofs. Documentation is in Turkish.

Matematik ve fizik problemlerinin çözümleri. Hesap ve görseller Python ile yapılır; bazı problemlerde sonuçlar Julia ile ikinci kez hesaplanır ve Lean 4 ile biçimsel olarak ispatlanır. Her problem kendi klasöründedir: problem, model, adım adım çözüm ve kaynak `README.md` içinde, kod `solve.py` içinde, görseller `output/` içinde.

<p>
  <img src="physics/nuclear/ipho-2015-q3/output/ipho-2015-q3.png" width="24%" alt="Nükleer reaktör tasarımı">
  <img src="physics/nuclear/point-kinetics/output/point-kinetics.png" width="24%" alt="Nokta reaktör kinetiği">
  <img src="physics/dynamics/dice-predictability/output/dice-predictability.png" width="24%" alt="Bardakta zar">
  <img src="physics/astrophysics/ipho-2024-q3/output/ipho-2024-q3.png" width="24%" alt="Kara dul pulsarı">
</p>

## İçindekiler

### Dinamik ve kararlılık

Deponun ana konusu: Bir sistem nasıl hareket eder, küçük bir bozma ne zaman söner, ne zaman büyür?

| Konu | Problem | Dil |
|---|---|---|
| Reaktör fiziği | [Nükleer reaktör tasarımı (IPhO 2015, Teori 3)](physics/nuclear/ipho-2015-q3) | Python, Lean |
| Reaktör dinamiği | [Nokta reaktör kinetiği: gecikmiş nötronlar ve kararlılık](physics/nuclear/point-kinetics) | Python, Lean |
| Reaktör dinamiği | [Sıcaklık geri beslemesi: Doppler etkisi, denge ve kararlılık](physics/nuclear/temperature-feedback) | Python, Lean |
| Rijit cisim dinamiği | [Bardakta zar: rijit cisim dinamiği ve öngörülebilirlik sınırı](physics/dynamics/dice-predictability) | Python, C (MuJoCo) |
| Roket dinamiği | [Starship üst kademesinin kule kollarıyla yakalanması: iniş dinamiği ve kol yükü](physics/dynamics/tower-catch) | Python, Lean |
| Yörünge dinamiği, yıldız kararlılığı | [Kara dul pulsarı (IPhO 2024, Teori 3)](physics/astrophysics/ipho-2024-q3) | Python, Lean |

### Seçme problemler

| Konu | Problem | Dil |
|---|---|---|
| Analiz | [Cebrail'in Borusu](mathematics/calculus/gabriels-horn) | Python, Julia, Lean |
| Geometri | [Johnson teoremi](mathematics/geometry/johnson-theorem) | Python |
| Fraktallar | [Barnsley eğreltiotu](mathematics/fractals/barnsley-fern) | Python |
| Fillotaksi | [Vogel modeli](mathematics/phyllotaxis/vogel-model) | Python |

### Üniversite giriş sınavlarından

Çıkmış giriş sınavı soruları, kaynağıyla birlikte kendi cümlelerimizle yeniden yazılarak çözülür.

| Sınav | Konu | Problem | Dil |
|---|---|---|---|
| Oxford MAT 2009, Soru 7 | Kombinatorik | [M, X, W dizileri](mathematics/combinatorics/oxford-mat-2009-q7) | Python, Lean |
| Oxford MAT 2013, Soru 3 | Analiz | [Kübik eğrinin altındaki alan](mathematics/calculus/oxford-mat-2013-q3) | Python, Lean |
| Oxford MAT 2013, Soru 6 | Mantık | [Mantıkçıların alnındaki sayılar](mathematics/logic/oxford-mat-2013-q6) | Python |

## Kurulum

```
pip install -r requirements.txt
cd mathematics/geometry/johnson-theorem
python solve.py
```

Her `solve.py` tek komutla çalışır. Rastgelelik kullanan çözümlerde tohum sabittir, çıktı her seferinde aynıdır. GIF üretmeden yalnızca PNG için `--no-gif` eklenir.

Julia ve Lean kurulumu ilgili problemin README'sindeki "Çalıştırma" bölümündedir.

Her commit'te GitHub Actions bütün `solve.py` dosyalarını çalıştırır; Lean klasörlerinden biri değiştiğinde ispatlar derlenir ve `sorry` bulunmadığı denetlenir.

Görseller ortak bir düzenle çizilir (`common/style.py`): solda çizim, sağda adım adım işlem. Inter yazı tipi kuruluysa kullanılır, değilse varsayılan yazı tipine geçilir. Bir problem klasörü tek başına indirilirse `solve.py` çalışmaz; deponun kökündeki `common/` klasörü de gerekir.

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

**English.** Worked solutions to math and physics problems in Python, with some results recomputed in Julia and formally proved in Lean 4. The main theme is dynamics and stability: how a system moves, and when a small perturbation decays or grows. Past university entrance exam questions are included, restated in our own words with their source. Each problem folder has a README (problem, model, step-by-step solution, references, mostly in Turkish with a short English summary), a single-command `solve.py`, and generated figures in `output/`. Install with `pip install -r requirements.txt`. GitHub Actions runs every `solve.py` on each commit and builds the Lean proofs whenever a Lean folder changes. License: code MIT, all other content CC BY 4.0 (attribution: themakinaci, math-physics).
