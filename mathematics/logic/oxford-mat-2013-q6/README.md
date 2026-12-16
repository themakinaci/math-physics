# Mantıkçıların alnındaki sayılar (Oxford MAT 2013, Soru 6)

![Mantıkçıların alnındaki sayılar](output/oxford-mat-2013-q6.png)

Kaynak: University of Oxford, Mathematics Admissions Test (MAT), 6 Kasım 2013, Soru 6 (Matematik ve Bilgisayar Bilimleri, Bilgisayar Bilimleri, Bilgisayar Bilimleri ve Felsefe adaylarına). Sınav o yıl Oxford ve Imperial College London adına ortak uygulandı. Soru aşağıda kendi cümlelerimizle yeniden yazılmıştır. Orijinal soru kitapçığı ve resmi çözümler Oxford'un [MAT sayfasında](https://www.maths.ox.ac.uk/r/mat) yer alır.

## Problem

Alice, Bob ve Charlie her zaman doğruyu söyleyen, kusursuz akıl yürüten mantıkçılardır ve bu herkesçe bilinir. Her şıkta Charlie, Alice'in ve Bob'un alnına yeni birer doğal sayı yazar; iki sayının farkı 1'dir. Alice yalnızca Bob'un, Bob yalnızca Alice'in sayısını görür. Bütün konuşmalar herkesin önünde yapılır.

(i) Charlie: "Sayılarınızın her biri en az 1'dir; aralarındaki fark 1'dir." Alice: "Sayımı biliyorum." Alice'in sayısının neden 2 olduğunu açıklayın. Bob'un sayısı nedir?

(ii) Charlie: "Sayılarınız 1 ile 10 arasındadır (uçlar dahil); fark 1'dir; Alice'in sayısı asaldır." (Asal sayı, 1'den büyük ve yalnızca 1'e ve kendisine bölünen sayıdır.) Alice: "Sayımı bilmiyorum." Bob: "Sayımı bilmiyorum." Alice'in sayısı nedir? Açıklayın.

(iii) Charlie: "Sayılarınız 1 ile 10 arasındadır (uçlar dahil); fark 1'dir." Alice: "Sayımı bilmiyorum. Sayım tam kare mi?" Charlie (Alice'e): "Bunu söyleseydim sayını bilirdin." Bob: "Sayımı bilmiyorum." Alice'in sayısı nedir? Açıklayın.

## Yöntem

Alice'in sayısı A, Bob'un sayısı B olsun. Olası durumlar, |A − B| = 1 koşulunu ve verilen koşulları sağlayan (A, B) çiftleridir. Alice B'yi gördüğü için kendi sayısını {B − 1, B + 1} kümesinde arar; Bob da A'yı gördüğü için kendi sayısını {A − 1, A + 1} kümesinde arar.

Her açıklama ortak bilgiye (common knowledge) eklenir ve olası durumlar kümesini daraltır. "Alice sayısını biliyor" ifadesi, gördüğü B değeri için kümede A'nın tek bir değer alması demektir. Dolayısıyla Alice'in "bilmiyorum" demesi, aynı B'ye karşılık gelen en az iki durumun kaldığını gösterir. Bob için de A'ya göre aynı akıl yürütme geçerlidir.

Çiftler bir ızgarada (A, B) = (x, y) olarak gösterilir: yatay eksen A, düşey eksen B. Durumlar B = A doğrusuna paralel iki doğru üzerinde (B = A + 1 ve B = A − 1) yer alır. Alice'in bilgisi bir satıra (sabit B), Bob'un bilgisi bir sütuna (sabit A) karşılık gelir.

## Çözüm

### (i)

A, B ≥ 1 ve |A − B| = 1. Alice B'yi görür; adayları B − 1 ve B + 1'dir. B ≥ 2 ise iki aday da en az 1 olduğundan Alice sayısını bilemez. B = 1 ise B − 1 = 0 koşula aykırıdır ve geriye yalnızca A = 2 kalır. Alice "biliyorum" dediğine göre B = 1 ve A = 2'dir. Bob'un sayısı 1'dir.

### (ii)

1 ile 10 arasındaki asallar 2, 3, 5, 7'dir. Olası durumlar (8 çift):

(2, 1), (2, 3), (3, 2), (3, 4), (5, 4), (5, 6), (7, 6), (7, 8)

Alice'in gördüğü B'ye göre adaylar:

| B | Aday A (asal, B ± 1) | Alice bilir mi? |
|---|---|---|
| 1 | 2 | evet |
| 2 | 3 (1 asal değil) | evet |
| 3 | 2 (4 asal değil) | evet |
| 4 | 3, 5 | hayır |
| 6 | 5, 7 | hayır |
| 8 | 7 (9 asal değil) | evet |

Alice "bilmiyorum" dediğine göre B ∈ {4, 6}. Kalan durumlar: (3, 4), (5, 4), (5, 6), (7, 6).

Bob bu daralmayı bilir ve A'yı görür:

| A | Kalan B | Bob bilir mi? |
|---|---|---|
| 3 | 4 | evet |
| 5 | 4, 6 | hayır |
| 7 | 6 | evet |

Bob "bilmiyorum" dediğine göre A = 5'tir (B ise 4 ya da 6'dır).

### (iii)

Başlangıçta 18 durum vardır: B = 1, …, 10 için A = B ± 1 (1 ≤ A ≤ 10).

**Alice: "Bilmiyorum."** Yalnızca B = 1 (A = 2) ve B = 10 (A = 9) satırlarında tek aday vardır. Bunlar elenir: B ∈ {2, …, 9}, 16 durum kalır.

**Charlie: "Bunu söyleseydim sayını bilirdin."** 1 ile 10 arasındaki tam kareler 1, 4, 9'dur. Alice'in adayları B − 1 ve B + 1'dir. "Tam kare mi?" sorusunun cevabı ancak adaylardan tam olarak biri tam kareyse iki adayı birbirinden ayırır. İkisi de tam kare değilse "hayır" cevabı, ikisi de tam kareyse "evet" cevabı hiçbir şey ayırmaz.

| B | Adaylar | Tam kare olan | Cevap ayırır mı? |
|---|---|---|---|
| 2 | 1, 3 | 1 | evet |
| 3 | 2, 4 | 4 | evet |
| 4 | 3, 5 | yok | hayır |
| 5 | 4, 6 | 4 | evet |
| 6 | 5, 7 | yok | hayır |
| 7 | 6, 8 | yok | hayır |
| 8 | 7, 9 | 9 | evet |
| 9 | 8, 10 | yok | hayır |

Charlie'nin cümlesi iki biçimde okunabilir: "hangi cevabı verirsem vereyim bilirdin" ya da "gerçek cevabı verseydim bilirdin". Adaylar iki elemanlı olduğundan iki okuma aynı koşula indirgenir: B ± 1'den tam olarak biri tam karedir. Buna göre B ∈ {2, 3, 5, 8}. Kalan 8 durum:

(1, 2), (3, 2), (2, 3), (4, 3), (4, 5), (6, 5), (7, 8), (9, 8)

**Bob: "Bilmiyorum."** Bob A'yı görür:

| A | Kalan B | Bob bilir mi? |
|---|---|---|
| 1 | 2 | evet |
| 2 | 3 | evet |
| 3 | 2 | evet |
| 4 | 3, 5 | hayır |
| 6 | 5 | evet |
| 7 | 8 | evet |
| 9 | 8 | evet |

Bob "bilmiyorum" dediğine göre A = 4'tür (B ise 3 ya da 5'tir). Alice'in sorusu yeni bilgi vermez; bilgiyi Charlie'nin cevabı taşır.

## Animasyon

Animasyon (iii) şıkkını gösterir. 10 × 10 ızgarada 18 durum iki doğru üzerinde nokta olarak belirir. Her açıklamadan sonra elenen noktalar silinmez, içi boş ve soluk hale geçer: Alice'in cümlesiyle B = 1 ve B = 10 satırları, Charlie'nin cümlesiyle B = 4, 6, 7, 9 satırları, Bob'un cümlesiyle tek noktalı sütunlar söner. Tam kare değerler (A = 1, 4, 9) Charlie'nin adımında kesikli çizgilerle gösterilir. Alttaki satır o anki açıklamayı ve kalan durum sayısını yazar: 18, 16, 8, 2. Sonunda (4, 3) ve (4, 5) kalır.

![Animasyon](output/oxford-mat-2013-q6.gif)

## Sayısal kontrol

`solve.py` üç şıkkı kaba kuvvetle çözer: olası durumları listeler, her açıklamadan sonra "biliyor" ya da "bilmiyor" koşulunu sağlamayan durumları eler. Charlie'nin cümlesinin iki okumasını ayrı ayrı hesaplar ve aynı kümeyi verdiklerini denetler. (i) şıkkında üst sınır olmadığı için hesap 1–60 aralığında yapılır; üst sınırdaki durum yalnızca bu yapay sınırdan doğduğu için atılır. Sonuçlardan biri beklenenden farklıysa görsel üretilmez.

```
(i)   [(2, 1)]
(ii)  8 -> 4 -> 2 [(5, 4), (5, 6)]
(iii) 18 -> 16 -> 8 -> 2 [(4, 3), (4, 5)]
      Charlie sonrasi B: [2, 3, 5, 8]
```

Bu problem için biçimsel ispat (Lean) yoktur.

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG
```

---

**English.** Oxford MAT 2013, Question 6, restated in our own words: Charlie writes two whole numbers differing by 1 on the foreheads of Alice and Bob, who each see only the other's number. Each public statement is added to the common knowledge and removes the states (A, B) that are inconsistent with it; Alice's knowledge corresponds to a row (fixed B) and Bob's to a column (fixed A). (i) With both numbers at least 1, Alice can know her number only if Bob's is 1, so A = 2, B = 1. (ii) With A prime and both numbers in 1–10, Alice's "I don't know" leaves B ∈ {4, 6} and Bob's "I don't know" leaves A = 5. (iii) With both numbers in 1–10 and no primality condition, Alice says she does not know and asks whether her number is a square. Her "I don't know" leaves B ∈ {2, …, 9}; Charlie's reply "If I told you that, you would know your number" means exactly one of B ± 1 is a square, so B ∈ {2, 3, 5, 8}; Bob's "I don't know" leaves A = 4. `solve.py` solves all three parts by brute force, checks that both readings of Charlie's statement agree, and animates part (iii) on a 10 × 10 grid.
