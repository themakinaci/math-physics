# Bardakta zar: rijit cisim dinamiği ve öngörülebilirlik sınırı

![Bardakta zar](output/dice-predictability.png)

## Problem

Kapalı bir bardakta sallanan zarın son üst yüzü, sallama sırasında zarın durumu (konumu, yönelimi, hızları) bilinirse hesaplanabilir mi? Bilinmesi gereken hassasiyet nedir, ve sonuç sallamanın hangi anında belirlenir?

Soru, bir yapay zeka modelinin bardaktaki zarın sonucunu çarpma seslerinden doğru tahmin ettiğini öne süren bir video üzerine sorulmuştur. Ses fiziği burada modellenmez; sesten kurulabilecek her durum kestiriminin hassasiyeti üzerinden bir sınır kurulur.

## Model

Rijit cisim benzetimi, MuJoCo 4.1.0 (C arayüzü), `sim/` klasöründe.

- Zar: kenarı 16 mm, kenarları 1.5 mm yarıçapla yuvarlatılmış akrilik küp, m = 4.72 g; eylemsizlik tensörü küp simetrisi nedeniyle izotrop.
- Bardak: iç yarıçapı 40 mm, 50 mm silindir ve yarım küre kubbe. Kinematik olarak sürülür: kaldırma 0.3 s, sallama T_s (yatayda 20 mm ve 4 Hz; düşeyde B genliği, 4 Hz; 10° eğim), bırakma 0.3 s.
- Temas: yumuşak kısıt (zaman sabiti 1 ms), çarpma katsayısı e ve Coulomb sürtünmesi μ. e, benzetimdeki düşürme testiyle sönüm oranından ayarlandı (e = 0.29 / 0.50 / 0.80; tablolarda 0.29, "0.3" diye geçer); betik `sim/kalibre2.py`, çıktısı `sim/sonuc/kalibre2.txt`. Bu ayar gerçek bir zarın ölçümüne dayanmaz.
- Adım: 0.015625 ms. Daha kaba adımların sallamaya yapay enerji kattığı ölçüldü; bu adım, yarısıyla istatistik olarak ayırt edilemiyor.
- Taban değerler e = 0.5, μ = 0.3. B = 10 mm "orta", B = 20 mm "şiddetli" sallama olarak adlandırılır.

Durum farkı boyutsuz bir uzaklıkla ölçülür:

```
d = √((Δx/L)² + Δφ² + (Δv/V)² + (Δω/Ω)²),   L = 8 mm, V = 0.5 m/s, Ω = V/L
```

## Sonuçlar

### 1. Ayrışma

Sallama sırasında havadaki zarın durumu δ₀ kadar bozulduğunda d'nin 0.1'i aşma süresi (30 başlangıç koşulu, medyan, şiddetli sallama):

| δ₀ | 10⁻² … 10⁻⁵ | 10⁻⁶ | 10⁻⁷ | 10⁻⁹ |
|---|---|---|---|---|
| süre | 0.08–0.09 s | 0.10–0.15 s | 0.20–0.21 s | 0.23–0.25 s |

Bozmadan sonraki ilk sert çarpma medyan 0.078 s'de gelir: 10⁻⁵ ve üstündeki farklar çarpmalarla bir anda büyür. Sonuçlar çözücü toleransı, zaman adımı, çarpışma toleransı ve geometri çözünürlüğüne göre denetlendi; 10⁻⁶ noktası çözücü ayarına tam bağımsız değildir.

10⁻⁶, kütle merkezinde yaklaşık 8 nm'lik konum ya da yönelimde 1 μrad'lık açı farkı mertebesidir.

![Animasyon](output/dice-predictability.gif)

### 2. Karışma

![Karışma eğrisi](output/mixing.png)

Son üst yüzün başlangıçtaki üst yüzle aynı olma oranı (400 başlangıç koşulu / nokta):

| T_s (s) | 0.3 | 0.5 | 0.75 | 1.0 | 1.5 | 2.5 |
|---|---|---|---|---|---|---|
| orta (10 mm) | 1.000 | 0.983 | 0.955 | 0.917 | 0.835 | 0.693 |
| şiddetli (20 mm) | 0.765 | 0.268 | 0.217 | 0.170 | 0.175 | 0.180 |

Şiddetli sallamada T_s ≥ 1 s'de aynı / karşı / yan yüz dağılımı (1/6, 1/6, 4/6) ile tutarlıdır. Orta sallamada zar yavaş karışır. Karışma hızı e ve μ'ye güçlü biçimde bağlıdır: orta sallamada T_s = 1 s'de oran e ve μ'ye göre 0.22 ile 1.00 arasındadır.

Yakınsama denetimi (T_s = 1 s, son üst yüzün başlangıçtakiyle aynı olma oranı, her sütunda aynı 400 başlangıç koşulu):

| Bardak duvarındaki blok sayısı | 64 | 128 | 256 |
|---|---|---|---|
| orta (10 mm) | 0.917 | 0.897 | 0.895 |
| şiddetli (20 mm) | 0.170 | 0.170 | 0.158 |

Farklar istatistik olarak ayırt edilemiyor. Bu iki hücrede (e = 0.5, μ = 0.3) 64 → 256 için "aynı" oranında yaklaşık 6.5, "karşı" oranında 7, "yan" oranında 10 puana kadar bir etki dışlanamıyor. Duvarla birlikte kubbenin çevresel parça sayısı da artar; kubbedeki halka sayısı (8) ve zarın ağı sabittir (SONUC.md, Bölüm 3b).

### 3. Kopya testi: ayrışma sonrası bağımsızlık

Şiddetli sallama, T_s = 1 s. 30 başlangıç koşulunun her biri için 10 kopya; kopyalar t = 0.5 s'de 12 boyutlu durumda 10⁻⁶ bozulur. Kopyanın referansla aynı yüzü verme oranı 0.137 (önyükleme %95 [0.097, 0.180]); aynı başlangıç yüzüne koşullu iki bağımsız çekim için beklenen değer 0.167'dir.

### 4. Sonucun belirlenme anı

![Sonucun belirlenme anı](output/determination.png)

Aynı düzende δ₀ = 10⁻³ bozma, sallamanın bitişine (1.3 s) göre farklı anlarda verildiğinde kopyanın referansla aynı yüzü verme oranı: bitişten 0.4 s önce 0.170, 0.2 s önce 0.473, 0.1 s önce 0.657, bitişte 0.980, bırakma sırasında 1.000. Sonuç sallamanın son ~0.4 s'sinde belirlenir.

## Değerlendirme

Bu modelde ve ölçülen düzende:

1. Sallama sırasında zarın durumu 10⁻⁶ hassasiyetle bilinse bile bu bilgi birkaç çarpmada kaybolur.
2. Şiddetli sallamada (e = 0.5, μ = 0.3, T_s = 1 s) sallamanın başındaki durumdan son yüz yalnızca şans düzeyinde (1/6) tahmin edilir.
3. Bir tahmincinin karşılaştırılacağı taban, bildiği bilgiye koşullu en büyük olasılıktır. Başlangıç yüzü tekdüze rastgele seçilip gizlenirse taban 1/6'dır; tek bir doğru tahmin (olasılığı %16.7) bu tabanı aşmanın kanıtı değildir. Örneğin kör bir düzenekte 10 denemede en az 5 isabetin şansla gelme olasılığı 0.0155'tir.
4. Sallamanın son kesrine, bırakmaya ve durulmaya ait bilgiyi kullanan bir tahmincinin şanstan iyi olması bu sonuçlarla dışlanmaz: o pencerede sonuç zaten büyük ölçüde belirlenmiştir.

Sınırlar: Sonuçlar yalnız benzetime aittir, gerçek bir zar ve bardakla deney yapılmadı. e ve μ ölçülmedi, aralık olarak tarandı; bardak hareketi tek düzlemde ve idealdir (iki öteleme, bir dönme); temas modeli yumuşaktır: katı cisimde kaymanın duracağı, düz yüzle ve küçük teğet hızlı çarpmalarda bu hızın yaklaşık e² kadarı kalır (e = 0.5'te dörtte biri, e = 0.8'de yaklaşık üçte ikisi; SONUC.md, Bölüm 3c); zar çokyüzlü bir ağdır; 10⁻⁶'nın altındaki farklar için iddia kurulmaz; ses fiziği modellenmedi. Bütün sayılar, belirsizlikler, denetimler ve kapsam sınırları [SONUC.md](SONUC.md) içindedir.

## Denetim

Model, kod ve sonuçlar adım adım denetlendi: temas modeli, zaman adımı yakınsaması, sayısal artefakt testleri (çözücü toleransı, çarpışma toleransı, ağ ve duvar çözünürlüğü, zaman adımı), istatistik yöntemleri ve kodun mantığı. Bulunan hatalar ve düzeltmeleri SONUC.md'de "Kod denetimi düzeltmeleri" bölümündedir. Tablolar ham çıktılardan bağımsız bir sayımla ve `solve.py` ile yeniden üretilir. Çalışma hakem denetiminden geçmemiştir.

## Çalıştırma

Görseller ve özet sayılar (ham çıktıları okur, benzetim çalıştırmaz). `solve.py` çizim düzenini deponun kökündeki `common/style.py` dosyasından alır; bu klasör tek başına indirilirse çalışmaz, deponun tamamı gerekir.

```
pip install -r ../../../requirements.txt
python solve.py            # PNG + GIF
python solve.py --no-gif   # yalnızca PNG
```

Benzetimi yeniden üretmek için MuJoCo 4.1.0 ve bir C derleyicisi gerekir (`sim/` içinde):

```
pip install mujoco==4.1.0 numpy scipy
D=$(python -c "import mujoco,os;print(os.path.dirname(mujoco.__file__))")
gcc -O3 -march=native -o kosucu2 kosucu2.c -I$D/include -L$D -l:libmujoco.so.4.1.0 -Wl,-rpath,$D -lm
python model.py art_temel.xml dt=1.5625e-5
python kalibre2.py         # temas ayarı: e, μ, eğik çarpma
python ana.py ana          # karışma eğrisi
python ana.py duyar        # e, μ duyarlılığı
python ana.py e08_dt       # e = 0.8 için zaman adımı denetimi
python ana.py duvar        # 128 ve 256 duvar bloğu
python analiz.py ana       # özet (duyar, e08_dt ve duvar için de)
python ucus.py 0.02 30 0.5 art_temel.xml 1.5625e-5    # ayrışma
python kopru2.py -0.8 1e-6     # kopya testi; bozma anı t = 0.3 + T_s + ofset = 0.5 s
```

Benzetim belirlenimcidir: aynı kod ve tohumlar aynı ham çıktıları verir.

## Kaynaklar

- J. Nagler, P. Richter, "How random is dice tossing?", Physical Review E 78, 036207 (2008).
- M. Kapitaniak, J. Strzałko, J. Grabski, T. Kapitaniak, "The three-dimensional dynamics of the die throw", Chaos 22, 047504 (2012).
- E. Todorov, T. Erez, Y. Tassa, "MuJoCo: A physics engine for model-based control", IROS (2012).

## English summary

Can the final face of a die shaken in a closed cup be computed from its state during the shake? A rigid-body MuJoCo model (16 mm rounded acrylic die, domed cup, calibrated restitution and Coulomb friction, time step 0.015625 ms) shows that a dimensionless state perturbation of 10⁻⁶ applied in flight grows past d = 0.1 within 0.10–0.15 s, within the first few impacts. Under vigorous shaking (20 mm, 4 Hz, e = 0.5, μ = 0.3, 1 s), copies perturbed by 10⁻⁶ early in the shake land on the reference face at the rate of independent draws (0.137 vs 0.167), and a 10⁻³ state estimate taken 0.4 s before the shake ends carries no information beyond chance; the outcome is determined in the last ~0.4 s and during the set-down. Mixing speed depends strongly on shaking intensity, restitution and friction. A single correct prediction is therefore no evidence of predictive skill. Full results, uncertainties, audits and limits are in [SONUC.md](SONUC.md) (Turkish).
