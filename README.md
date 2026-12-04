# Kâfi AI

### Yapay zeka sohbetlerinde aynı yerde dönüp durmayı fark eden Chrome eklentisi

**Fark et. Durakla. Yeniden başla.**

Samsung Innovation Campus Yapay Zeka programı 18. dönem bitirme projesi, Grup 1
Program UNDP Türkiye ve Yeşilay iş birliğiyle yürütülüyor; bu yılın teması **dijital bağımlılık**.

## İçindekiler

1. [Tek paragrafta proje](#tek-paragrafta-proje)
2. [Araştırma: neden bu problem?](#araştırma-neden-bu-problem)
3. [Veriden kanıt](#veriden-kanıt)
4. [Ekranlarla Kâfi AI](#ekranlarla-kâfi-ai)
5. [Katman katman mimari](#katman-katman-mimari)
6. [Doğal dil işleme katmanı: ne girer, ne çıkar?](#doğal-dil-işleme-katmanı-ne-girer-ne-çıkar)
7. [Veri ve model](#veri-ve-model)
8. [Sonuçlar: ne kadar isabetli?](#sonuçlar-ne-kadar-isabetli)
9. [Gizlilik](#gizlilik)
10. [Kurulum ve çalıştırma](#kurulum-ve-çalıştırma)
11. [Repo yapısı ve belgeler](#repo-yapısı-ve-belgeler)
12. [Sınırlar ve ilkeler](#sınırlar-ve-ilkeler)

---

## Tek paragrafta proje

ChatGPT, Gemini ve Claude gibi yapay zeka asistanları ders çalışmanın, iş yapmanın ve günlük yaşamın sıradan bir parçası oldu. Programın teması dijital bağımlılık; biz bu temanın en yeni ve en az konuşulan yüzüne, **yapay zeka sohbetlerindeki verimsiz kullanım ve bağımlılığa** odaklanıyoruz. Yapay zeka bağımlılığını süre ya da kullanım sıklığıyla ölçmek yanıltıcı, çünkü uzun ve yoğun kullanım çoğu zaman verimli bir çalışmadır. Bizim baktığımız işaret davranışsal: kişi aynı isteği tekrar tekrar gönderiyor, "olmadı, tekrar yaz" diyerek dakikalarca aynı yerde dönüyor ve "bir deneme daha" duygusuyla sohbetten kopamıyor. Bu döngü hem zaman ve dikkat kaybı hem de kontrolün araçtan kişiye geçmediğinin bir belirtisi. Kâfi AI, tarayıcıda çalışan küçük bir Chrome eklentisi olarak bu **verimsiz döngüleri** fark eder ve kullanıcıya sessizce, yargılamadan bir öneri sunar: isteğini netleştirmesini ya da sohbete temiz bir başlangıçla yeniden başlamasını. Hiçbir şeyi engellemez, süre sınırı koymaz ve varsayılan ayarlarla hiçbir mesaj cihazdan çıkmaz.

**Hedef grup:** Ders, iş ve günlük yaşam için üretken yapay zeka kullanan 18 ile 30 yaş arası yetişkinler.

> **Verimsiz döngü:** kullanıcının bir önceki cevabın işe yaramadığını tekrar tekrar söylediği ya da aynı isteği yeniden gönderdiği, uzayan ama sonuca ulaşmayan sohbet.

---

## Araştırma: neden bu problem?

Proje bir literatür taramasıyla başladı ([Bölüm 1](docs/01_literature_review.md)). Üretken yapay zekanın bilişsel etkileri, problemli kullanım ölçekleri, müdahale yaklaşımları ve veriye dayalı tespit üzerine çalışmalar incelendi. Dört çıkarım projenin yönünü belirledi:

| Literatürde gördüğümüz | Projeye etkisi |
|---|---|
| Yapay zekaya eleştirisiz güven, özellikle genç yetişkinlerde, öğrenme ve eleştirel düşünmede ölçülebilir izler bırakıyor (Gerlich, 2025; Lee vd., 2025; Bastani vd., 2025) | Hedef grup 18 ile 30 yaş |
| Risk kullanım süresinden çok **kullanım biçimiyle** ilgili; aynı araç doğru tasarımla öğrenmeyi destekleyebiliyor (Bastani vd., 2025; Fang vd., 2025) | Süre değil davranış ölçülür |
| "Bağımlılık" etiketi tartışmalı; sıradan davranışları patolojikleştirme riski var (Ciudad-Fernández vd., 2025) | Kişi etiketlenmez, yalnızca örüntü görünür kılınır |
| Kısıtlamaya dayalı müdahalelerin etkisi kalıcı değil; yönlendirici tasarım daha umut verici (Okeke vd., 2018) | Hiçbir şey engellenmez, öneri yapılır |

**Araştırma boşluğu.** İncelenen çalışmaların çoğu anket ve öz bildirime dayanıyor; gerçek kullanım verisine bakanlar ya kapalı platform verisi kullanıyor ya da genel memnuniyete odaklanıyor. Şu üç şeyi birlikte yapan bir çalışmaya rastlamadık: problemli kullanımı **gerçek sohbet davranışından** ölçmek, bunu **kullanım sırasında** ve kişiyi etiketlemeden fark etmek, ölçümü **yönlendirici bir müdahaleye** dönüştürmek. Kâfi AI bu boşluğa açık veri setleriyle eğitilip doğrulanan, gizliliği koruyan bir ürünle cevap veriyor.

Sonraki araştırma adımları ayrı bölümlerde: veri araştırması ([Bölüm 2](docs/02_data_research.md)), teknoloji incelemesi ([Bölüm 3](docs/03_technology_review.md)), konsept notu ([Bölüm 4](docs/04_concept_note.md)).

---

## Veriden kanıt

Literatürdeki hipotezi gerçek sohbetlerde sınadık: WildChat 1M ve 4.8M (ChatGPT ile yapılmış gerçek sohbetler) ve kullanıcı memnuniyetsizliğinin işaretlendiği WildFeedback. Önce programların otomatik gönderdiği şablon sohbetler temizlendi, sonra eklentinin kendi ölçüleriyle sayıldı.

![Sorunun boyutu](figures/readme/r1_sorun.png)

**Üç bulgu:** Uzun sohbetlerin üçte birinden fazlasında kullanıcı kendini tekrar ediyor. "Olmadı, hâlâ hata" gibi ifadelerin oranı 2. mesajdan 21. ile 40. mesajlar arasına yaklaşık iki katına çıkıyor. Kod ve hata ayıklama sohbetlerinin %26,7'si döngüye giriyor; bu oran diğer görev türlerinin yaklaşık üç katı.

![Hangi işaret gerçek sorunu gösteriyor](figures/readme/r2_isaretler.png)

**Projenin en önemli araştırma bulgusu:** Benzer mesaj göndermek tek başına sorun göstermiyor; benzer mesaj içeren sohbetlerde memnuniyetsizlik genel orandan farksız (1,00 kat), çünkü çoğu "A için listele, B için listele" gibi verimli seri işler. Asıl işaret kullanıcının "olmadı" demesi (2,4 kat) ve asistanın üst üste özür dilemesi (sonraki turda memnuniyetsizlik %4,8'den %43,8'e). Kâfi'nin döngü tanımı ve kuralları bu yüzden tekrar sayısına değil, onarım ifadelerine ve özür döngüsüne dayanıyor.

**Diğer bulgular ve okurken dikkat edilecekler**

| Bulgu | Değer | Kaynak |
|---|---|---|
| Programların otomatik gönderdiği şablon sohbetlerin payı | 1M'de %16,3, 4.8M'de **%44,2** | `outputs/findings.json` |
| Mesajın birebir yeniden gönderildiği sohbetler | 1M'de %9,3, 4.8M'de %8,1 | `outputs/findings.json` |
| En yoğun %1 kullanıcının sohbetlerdeki payı (şablonsuz, 1M) | %23,9 | `outputs/findings.json` |
| Döngüye giren sohbetler (en az 4 turlu, 4.8M) | %9,0 | `outputs/dataset_summary_48m.json` |

| | |
|---|---|
| ![Temizleme hunisi](figures/16_cleaning_funnel.png) **Temizleme:** 4.8M'de sohbetlerin yaklaşık yarısı şablon; temizlenmeseydi model bot trafiğini öğrenirdi. | ![Otomatik trafik](figures/17_wildchat48_over_time.png) **Otomatik trafik zamanla artıyor.** |

- Benzerlik eklentinin kendi ölçüsüyle (karakter 3-gram, eşik 0,80) hesaplandı; çok kısa mesajlar ve şablonlar hariç.
- Uzun sohbette onarım oranının artması, dil modellerinin uzun sohbette yolunu kaybettiği bulgusuyla (Laban vd., 2025) aynı yönde; ama nedeni kanıtlamıyor.
- Döngü etiketi elle doğrulanmış değil, kurallarla üretilmiş bir vekil etiket. Ürünün başarısı bu yüzden etiketten bağımsız olarak WildFeedback'teki gerçek memnuniyetsizlik işaretleriyle ölçüldü.



---

## Ekranlarla Kâfi AI

Eklenti beş sitede çalışır: **ChatGPT, Gemini, Claude, Copilot** (kişisel hesap) ve **Google AI Modu**. Aşağıdaki görüntüler gerçek kullanımdan alındı; mesajlar deneme amaçlı yazıldı. Satırlar bir döngünün akışını izliyor: **gönderimden önce** yakalamak, **sohbet boyunca** işaret vermek ve **döngüden çıkış** yolu sunmak. Her öneri tek tıkla geçilir, "Yerinde değildi" ile işaretlenebilir.

| 1. Gönderimden önce: mesaj gitmeden fark et                                                                                                                                                                                                                                                                                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ![Kısa düzeltme şeridi](docs/gorseller/01_kisa_duzeltme.png) **Kısa düzeltme şeridi** **Ne zaman:** Kullanıcı yalnızca "olmadı" gibi kısa bir şikayet gönderecekken. **Ne yapar:** Gönderimi bekletir, neyin olmadığını eklemeyi önerir. **Çözdüğü sorun:** Model neyi değiştireceğini tahmin etmek zorunda kalır ve yine yanlış yere döner. En isabetli öneri bu: %58,4.            | ![Benzer mesaj şeridi](docs/gorseller/02_benzer_mesaj.png) **Benzer mesaj şeridi** **Ne zaman:** Aynı istek birebir ya da "olmadı" ifadesiyle yeniden gönderilecekken. **Ne yapar:** Kaçıncı deneme olduğunu söyler, soruyu yinelemek yerine eksiği yazmayı önerir; üçüncü denemede "Yeni sohbete geç" eklenir. **Çözdüğü sorun:** Aynı soru aynı cevabı getirir; döngünün en tipik hali.                                                                            | ![Kısa devam şeridi](docs/gorseller/03_kisa_devam.png) **Kısa devam şeridi** **Ne zaman:** Üst üste üçüncü kez yalnızca "devam" yazılınca. **Ne yapar:** "Neyle" ve "nasıl" devam edileceğini tek cümleyle yazmayı önerir. **Çözdüğü sorun:** Yönü model belirler, kullanıcı edilgen takipçiye dönüşür. Tek bir "devam" öneri almaz.                                                                                                                  |
| 2. Sohbet boyunca: sessizce işaret ver                                                                                                                                                                                                                                                                                                                                               |                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ![Halka](docs/gorseller/04_halka.png) **Halka** **Ne zaman:** Her zaman; döngü işaretleri arttıkça üç seviyede koyulaşır. **Ne yapar:** Hiçbir şeyi bekletmez; üzerine gelince nedenini tek satırla söyler. İki temiz turdan sonra sakinleşir. **Çözdüğü sorun:** Kullanıcıyı bölmeden durumu görünür kılar. Kırmızı ya da puan yok.                                                 | ![Anlam desteği, aynı istek kartı](docs/gorseller/05_anlam_ayni_istek.png) **Anlam desteği: aynı istek** **Ne zaman:** İsteğe bağlı anlam desteği açıkken, aynı soru başka sözcüklerle sorulunca. **Ne yapar:** "Kuruluş tarihi nedir?" ile "Ne zaman faaliyete geçti?" sorusunun aynı istek olduğunu ve cevabın zaten yukarıda durduğunu söyler. **Çözdüğü sorun:** Kelime kurallarının göremediği anlam tekrarı. Kart, önerinin bu ayardan geldiğini açıkça yazar. | ![Netleştir sonrası mesaj kutusu](docs/gorseller/06_netlestir.png) **Netleştir** **Ne zaman:** Karttaki "Netleştir" düğmesine basılınca. **Ne yapar:** Mesaj kutusuna "Önceki cevaptan farklı olarak şunu öğrenmek istiyorum:" başlangıcını yazar. **Çözdüğü sorun:** Boş kutu karşısında yine aynı soruyu yazmak. Karar ve gönderim kullanıcıda kalır.                                                                                               |
| 3. Döngüden çıkış ve her sitede aynı davranış                                                                                                                                                                                                                                                                                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ![Taze başlat taslağı](docs/gorseller/07_taze_baslat.png) **Taze başlat** **Ne zaman:** Çıkış kartından; döngü sürdüğünde. **Ne yapar:** Dağınık denemeleri tek düzenli isteğe toplar, "Beklediğim sonuç" ve "Önceki denemelerde olmayan kısım" satırlarını ekler, kopyalayıp yeni sohbet açar. **Çözdüğü sorun:** Uzun sohbette modelin yolunu kaybetmesi. Temiz bağlam, net istek. | ![Araç çubuğu penceresi](docs/gorseller/08_pencere.png) **Pencere: Bu sohbet** **Ne zaman:** Araç çubuğundaki simgeye basılınca. **Ne yapar:** Sohbetin türünü tahmin eder ve uzunluğunu o türün olağan uzunluğuyla karşılaştırır ("genelde 3, şu an 7"). Haftalık özet ve ayarlar burada. **Çözdüğü sorun:** Uzayan ama dönmeyen sohbet uyarı gerektirmez; yine de görünür olur. Yalnızca sayılar saklanır.                                                         | ![Gemini'de kısa düzeltme şeridi](docs/gorseller/09_gemini_kisa_duzeltme.png) **Aynı kural, başka site: Gemini** **Ne zaman:** Gemini'de "hala aynı hata" yazılınca. **Ne yapar:** ChatGPT'deki şeridin aynısı çıkar; düğmeler sohbetin türüne göre değişir (burada "Neyin yanlış olduğunu yaz"). **Çözdüğü sorun:** Karar çekirdeği beş sitede ortak. Yanlış yazımlar ve devrik cümleler gibi alternatif aynı konu kapsamındaki tekrarlar yakalanır. |

**Ekranda olmayan ama ürünün parçası olanlar:**

- **Çıkış kartı**, cevap bittikten sonra kendiliğinden çıkar. Dört yolu var: tur modeli yüksek güvenle döngü tahmin etti, asistan üst üste iki kez özürle başladı, kullanıcı düzeltme istedi ama cevap öncekinin neredeyse aynısı, sohbet olağan uzunluğu aştı ve yakın zamanda benzer mesaj var. Kart nedenini söyler ve Taze başlat önerir.
- **Yön sende:** Modelin sorularına üst üste "evet", "tamam" denince "Özetlet" ya da "Adımı ben yazayım" önerilir.
- **Yalnızca say:** Öneriler kapalıyken hiçbir şey gösterilmez, yalnızca sayılır.
- **Kişisel ve duygusal sohbetlerde hiçbir öneri gösterilmez.** Kâfi AI bir farkındalık aracıdır, profesyonel desteğin yerini almaz.

---

## Katman katman mimari

Kâfi AI, araştırmadan arayüze kadar birbirinin üstüne oturan katmanlardan oluşuyor. Her katman bir alttakinin çıktısını kullanıyor ve hepsi ölçülerek seçildi.

```
 Katman 0  Araştırma ve veri      Literatür, WildChat ve WildFeedback analizi, temizleme, vekil etiket
              │                   (Python: src/kafiai/, scripts/)
              ▼
 Katman 1  Doğal dil işleme       Metin temizleme, benzerlik, onarım ifadeleri, kısa mesaj niyeti,
              │                   görev türü, sohbet sinyalleri          (extension/src/core/)
              ▼
 Katman 2  Tur modeli             22 öznitelikli lojistik regresyon, tarayıcıda çalışır
              │                   (extension/src/data/turn-model.json)
              ▼
 Katman 3  Karar                  Şerit mi, halka mı, kart mı, hiçbir şey mi? Bir turda en fazla bir öneri
              │                   (extension/src/core/exit-card-policy.ts, ring.ts)
              ▼
 Katman 4  Arayüz                 Şeritler, halka, kart, Taze başlat, pencere (extension/src/ui/, popup/)
              ▲
 Katman 5  Anlam desteği          İsteğe bağlı; dil modeliyle anlam tekrarını ve gizli şikayeti yakalar,
           (isteğe bağlı)         Katman 3'e ek işaret verir                   (server/)

 Her sitede: Site adaptörü → sayfayı okur, gönderimi yakalar, cevabın bittiğini anlar (extension/src/adapters/)
```

- **Site adaptörleri** her sitenin farklı sayfa yapısını okur. Mesaj ancak sayfada gerçekten gönderildiği görülünce sayılır. Adaptörler temizlenmiş gerçek sayfa görüntüleriyle test edilir (`extension/test-snapshots/`).
- **Kurallar ve eşikler** JSON dosyalarında durur (`extension/src/data/*.json`) ve Python tarafı da aynı dosyaları okur. Veride ölçülen kural ile eklentide çalışan kural birebir aynıdır; bunu parite testleri (`tests/fixtures/*_parity.json`) her çalıştırmada doğrular.
- Eklenti TypeScript (Manifest V3); veri analizi, model eğitimi ve değerlendirme Python.

---

## Doğal dil işleme katmanı: ne girer, ne çıkar?

Kâfi AI'nın kalbi, mesajlardan "bu sohbet ilerliyor mu, yoksa aynı yerde mi dönüyor?" sorusuna cevap çıkaran doğal dil işleme (NLP) katmanıdır. Her adım için önce **sade anlatım**, sonra **teknik ayrıntı** var.

| Adım | Ne girer | Ne çıkar | Nerede |
|---|---|---|---|
| 1. Metin temizleme | Ham mesaj | Küçük harfli, sade metin | Cihazda |
| 2. Benzerlik | Yeni mesaj ve önceki mesajlar | 0 ile 1 arası benzerlik, "birebir tekrar mı?" | Cihazda |
| 3. Onarım ifadeleri | Mesaj | "Olmadı" türünden bir şikayet var mı? | Cihazda |
| 4. Kısa mesaj niyeti | Kısa mesaj ve son cevabın sonu | Devam mı, onay mı, ret mi, şikayet mi? | Cihazda |
| 5. Görev türü | İlk mesajlar | Kod, çeviri, özet, yazma, soru ya da diğer | Cihazda |
| 6. Sohbet sinyalleri | Mesajlar ve cevapların başı ile sonu | Özür döngüsü, düzeltme alınmadı, belirsiz istek, konu kayması | Cihazda |
| 7. Tur modeli | Önceki adımlardan 22 sayı | Döngüye girme olasılığı | Cihazda |
| 8. Karar | Bütün işaretler | Hiçbir şey, şerit, halka seviyesi ya da çıkış kartı | Cihazda |
| 9. Anlam desteği | Kısaltılmış son turlar | Aynı istek mi, önceki cevap karşıladı mı, kısa gerekçe | Sunucuda, isteğe bağlı |

**1. Metin temizleme**

**Sade:** "OLMADI!!", "olmadı" ve "olmadi" aynı şeyi söyler; önce yazım farkları silinir.

**Teknik:** Unicode normalleştirme, küçük harf, noktalama ve fazla boşlukların atılması. Türkçe karakterler katlanır (`ı→i`, `ş→s`, `ğ→g`), böylece "hala olmadi" da tanınır. Katlanınca İngilizce bir kelimeyle çakışan biçimler (`süper → super`) listelerin dışında tutulur (`core/text.ts`).



**2. Benzerlik: aynı şeyi mi tekrar soruyor?**

**Sade:** İki metin küçük harf parçalarına bölünür, ortak parça oranına bakılır. Ama yeni mesaj yeni bir bilgi getiriyorsa benzer sayılmaz.

| Yeni mesaj | Önceki mesaj | Sonuç |
|---|---|---|
| "bu kodu düzelt" | "bu kodu düzelt" | Birebir tekrar: gönderim öncesi şerit |
| "şu kodu düzeltir misin" | "bu kodu düzelt" | Benzer: halka ve kart için sayılır |
| "bu kodu düzelt, hata satır 12'de" | "bu kodu düzelt" | Farklı: yeni bilgi var |
| "başka bir slogan öner" | "bir slogan öner" | Bilerek yapılan seri istek: sayılmaz |

**Teknik:** Karakter 3-gram'ları FNV karmasıyla vektöre çevrilir, kosinüs benzerliği hesaplanır. 0,80 ve yeni içerik kelimesi yoksa "benzer", 0,99 ve üstü "birebir". Gönderimi bekleten şerit yalnızca birebir tekrarda ya da benzer mesaj güçlü bir onarım ifadesi taşıyorsa çıkar; bu değişiklik şeridin isabetini %17,0'dan %21,5'e çıkardı (`core/similarity.ts`, `core/repeat-detector.ts`).



**3. Onarım ifadeleri: "olmadı" diyor mu?**

**Sade:** Önceki cevabın işe yaramadığını söyleyen cümleler: "olmadı", "yine yanlış", "hâlâ hata veriyor", "it still doesn't work".

**Teknik:** Türkçe ve İngilizce güçlü onarım listesi (`data/repair-rules.json`). Her parça WildFeedback'te tek tek ölçüldü, memnuniyetsizlikle ilişkisi zayıf olanlar çıkarıldı. Soruyla biten bir cevaba verilen yalın "hayır" ("Tablo da ister misin?" "Hayır") şikayet sayılmaz; bunun için cevabın yalnızca son birkaç yüz karakterine, yalnızca bellekte bakılır.



**4. Kısa mesaj niyeti**

**Sade:** "devam", "evet", "tamam" gibi kısa mesajlar dört gruba ayrılır: devam, onay, ret, şikayet. Üçüncü "devam" ya da üçüncü "evet" bir yön önerisi doğurur, tek biri doğurmaz.

**Teknik:** `core/intents.ts`. Yönsüz devam ("devam et", "continue") tek niyet sayılır; yönlü devam ("devam et ama tablo olarak") öneri almaz.



**5. Görev türü**

**Sade:** Kod düzeltmek ile şiir yazdırmak aynı uzunlukta sürmez. İlk mesajlardan sohbetin türü tahmin edilir ve "olağandan uzun mu?" sorusu bu türe göre sorulur.

**Teknik:** Anahtar kelime ve kod işareti kuralları (`data/task-rules.json`); her türün tipik uzunluğu veriden ölçüldü (`data/task-norms.json`).



**6. Sohbet sinyalleri**

**Sade:** Bazı işaretler asistanın cevabından gelir. Asistan üst üste "Özür dilerim, haklısınız" diye başlıyorsa sorun genellikle çözülmüyordur (yukarıdaki ikinci grafik).

**Teknik:** Özür döngüsü, düzeltme alınmadı (kullanıcı düzeltme istedi ama yeni cevabın başı öncekine çok benziyor), belirsiz istek, konu kayması ve kuralın yeniden hatırlatılması ("söylemiştim", "I told you") (`core/signals.ts`). Konu kayması bir uyarı değildir; yeni bir bölüm başlatır ve Taze başlat taslağına yalnızca son konu girer. Cevabın yalnızca başı ve sonu, yalnızca sekme belleğinde okunur.



**7. Tur modeli: makine öğrenmesi adımı**

**Sade:** Kurallar işaretlere tek tek bakar; tur modeli hepsini birlikte tartar ve "bu sohbetin döngüye girme olasılığı yüzde kaç?" sorusuna cevap verir.

**Teknik:** Kalibre edilmiş lojistik regresyon, 22 öznitelik (tur sayısı, mesaj uzunlukları, soru işareti, kod varlığı, benzerlik ve birebir tekrar sayıları, onarım ifadesi sayısı, görev türü). Eklentide 1,7 KB'lık bir JSON dosyası olarak durur ve kütüphanesiz çalışır. Ayrıntılar [Veri ve model](#veri-ve-model) bölümünde.



**8. Karar: ne gösterilecek?**

**Sade:** Bütün işaretlerden tek bir karar çıkar. Bir turda en fazla bir öneri gösterilir; kart kapatılırsa en az üç tur yeniden gelmez.

**Teknik:** Çıkış kartının dört yolu öncelik sırasıyla: tur modeli yüksek güven, üst üste iki özür, düzeltme alınmadı, olağan uzunluğu aşan ve benzer mesaj içeren sohbet (`core/exit-card-policy.ts`). Eşiklerin her biri tarandı; denenen değerler ve sonuçları `outputs/thresholds_*.json` içinde.



**9. Anlam desteği: isteğe bağlı dil modeli katmanı**

**Sade:** Kelime kuralları aynı soruyu başka sözcüklerle sormayı ya da uzun, kibar ama aslında şikayet olan bir mesajı kaçırabilir. Kullanıcı isterse **anlam desteği**ni açar; son birkaç turun kısaltılmış hâli Kâfi sunucusuna gider, bir dil modeli okur ve kısa bir karar döndürür. Sunucu metni saklamaz.

| | |
|---|---|
| **Ne girer** | Son turların kısaltılmış hâli: kullanıcı mesajları ve asistan cevaplarının yalnızca başı ile sonu |
| **Ne çıkar** | Yapılandırılmış kısa bir karar: son mesaj önceki bir isteğin tekrarı mı, önceki cevap isteği karşıladı mı, kullanıcı tıkandı mı; bir cümlelik gerekçe ve öneri |
| **Ne zaman çalışmaz** | Ayar kapalıyken (varsayılan) ve kişisel ya da duygusal sohbetlerde |
| **Neyi değiştirir** | Aynı istek kartı ve anlam onarımı kartı açabilir; tur modelinin kartını yalnızca gerçek bir sorun belirtisi varsa onaylar |

**Teknik:** Eklentide ağ isteği yapan tek kod arka plandaki değerlendirici istemcisidir (`extension/src/background/judge-client.ts`). Sunucu bir Vercel fonksiyonu (`server/api/judge.ts`), dil modeli Anthropic Claude; çıktı sabit bir JSON şemasına uymak zorunda (`server/judge-spec.json`). Sohbet metni her zaman veri olarak ele alınır; içindeki talimat gibi cümleler değerlendirmeyi yönlendiremez. 129 vakalık Türkçe davranış setinde (`prova/`) ve WildFeedback yeniden oynatmasında ölçüldü.



---

## Veri ve model

| Veri seti | Ne aldık | Rolü | Lisans |
|---|---|---|---|
| [WildChat 4.8M](https://huggingface.co/datasets/allenai/WildChat-4.8M) | 150 bin rastgele sohbet; 29.508 çok turlu ve 2.403 Türkçe sohbet | Ana eğitim ve test verisi | ODC BY |
| [WildChat 1M](https://huggingface.co/datasets/allenai/WildChat-1M) | 50 bin sohbet | İlk keşif analizi, farklı dönem testi | ODC BY |
| [WildFeedback](https://huggingface.co/datasets/microsoft/WildFeedback) | 88.920 sohbet, mesaj düzeyinde memnuniyetsizlik işaretleri | Etiket doğrulaması ve ürünün değerlendirmesi | ODC BY |
| ShareChat, LMSYS-Chat | Platform ve model ailesine göre sohbetler | Yalnızca platform değerlendirmesi; eğitime girmez | CC BY-NC, LMSYS |
| [OpenAssistant OASST1](https://huggingface.co/datasets/OpenAssistant/oasst1) | 30 bin mesaj | Yalnızca ilk keşif analizi | Apache 2.0 |

Ham veri repoya girmez; betikler veriyi `data/processed/` altına indirir.

**Veri hattı:** temizleme (şablon sohbetler çıkarılır) → vekil etiket (sonraki turlarda tekrar eden onarım ifadeleri) → kullanıcı bazında eğitim ve test ayrımı (aynı kişinin sohbetleri iki tarafa düşmez) → model karşılaştırması → kalibrasyon → eğitimde kullanılmayan gerçek sohbetlerde yeniden oynatma.

**Neden lojistik regresyon?** XGBoost ve metin öznitelikli modellerle karşılaştırıldı ([Bölüm 8](docs/08_data_preparation_and_model.md)). Daha karmaşık modeller küçük bir fark verdi; lojistik regresyon ise küçük, hızlı, açıklanabilir ve tarayıcıda kütüphanesiz çalışıyor. Test kullanıcılarında PR-AUC **0,321**, rastgele tahminin 3,3 katı. Model eğitimde görmediği platformlarda (Claude, Gemini, Llama sohbetleri) da büyük ölçüde rastgelenin üstünde kalıyor ([Bölüm 9](docs/09_turn_model.md)).

| | |
|---|---|
| ![Model karşılaştırması](figures/22_pr_roc_curves.png) **Model karşılaştırması:** dört model ve tek bir kural, aynı test kullanıcılarında. | ![Tur modeli](figures/26_turn_model_by_k.png) **Model sohbet ilerledikçe daha iyi görüyor;** 6. turda PR-AUC 0,375 (rastgele 0,113). |

---

## Sonuçlar: ne kadar isabetli?

Eklentinin bütün kuralları WildFeedback'teki **20.000 gerçek sohbet** üzerinde tur tur yeniden oynatıldı ve kararlar kullanıcının gerçekten memnuniyetsiz olduğu turlarla karşılaştırıldı. Kurallar bu sohbetlerden ayrı bir seçim örnekleminde seçildi; sonuçlar kuralların "ezberlediği" veride ölçülmedi.

![Ürünün isabeti](figures/readme/r3_urun.png)

**Nasıl okunur?** Tüm turlarda memnuniyetsizlik oranı %5,04; rastgele bir uyarı yirmi seferden yaklaşık birinde haklı çıkardı. Kâfi AI'nın uyarıları bu tabanın 4 ile 12 katı isabetli. Sağdaki grafik, kuralların veriyle inceltilmesinin etkisini gösteriyor: çıkış kartının isabeti ilk sürümde %17,2 iken son sürümde %30,2.

| Karar | 100 sohbette | İsabet | Tabana göre |
|---|---|---|---|
| Kısa düzeltme şeridi | 1,88 | %58,4 | 11,6 kat |
| Çıkış kartı, düzeltme alınmadı | 0,97 | %50,0 | 9,9 kat |
| Çıkış kartı, özür döngüsü | 2,57 | %45,4 | 9,0 kat |
| Çıkış kartı, tümü | 23,77 | %30,2 | 6,0 kat |
| Halka, koyu seviye | turların %9,4'ünde | %29,9 | 5,9 kat |
| Benzer mesaj şeridi | 10,14 | %21,5 | 4,3 kat |

Kullanıcının iki ya da daha fazla kez memnuniyetsiz olduğu sohbetlerin **%31,9'unda** kart ikinci şikayetten önce geliyor. Anlam desteği açıkken (2.000 sohbetlik alt kümede) kart isabeti %30,0'dan **%35,8'e** çıkıyor ve isabetsiz kart azalıyor.

**Neden tek bir "doğruluk" yüzdesi yok?** Döngü turları azınlıkta olduğu için hiçbir şey göstermeyen bir sistem bile %95 "doğru" görünürdü. Bu yüzden isabet, yakalama ve 100 sohbetteki uyarı sayısı birlikte veriliyor. Sayılar eklentinin her uyarıda haklı olmadığını da gösteriyor; bu yüzden hiçbir uyarı bir şeyi engellemez.

**Sızıntı denetimi ve insan etiketi.** Replay örneklemindeki sohbetlerin %6,9'u tur modelinin eğitim verisinde de vardı (WildFeedback ve WildChat aynı kaynaktan geliyor). Bunlar çıkarılınca kartın isabeti %30,2'den %29,6'ya iniyor, tabanın da düşmesiyle tabana göre kat aynı kalıyor (6,0 → 6,1). İnsanların etiketlediği MultiTurn Feedback setinde (108 sohbet) eklentinin 27 kartının 27'si insanların "memnuniyetsiz" dediği turda ya da sonrakinde çıkıyor. Projeden habersiz iki kişinin kör etiketlemesinde (İngilizcede 299, Türkçede 152 mesaj; uyum kappa 0,66 ile 0,78) kartın isabeti insan etiketiyle %24 ile %26, WildFeedback'e göre %20; yani replay sonucu modelin etiketi yüzünden şişmemiş. Türkçede onarım sinyali %54 ile %58, benzer sinyali %84 ile %94 isabetli. Ayrıntılar [K55](docs/05_architecture_decisions.md) ve [Bölüm 12](docs/12_kor_etiketleme.md).

Kaynak: [`outputs/replay_eval.json`](outputs/replay_eval.json), öneri düzeyinde [`outputs/replay_cards.csv`](outputs/replay_cards.csv), güncel sonuçlar [Bölüm 10](docs/10_deployment.md).

---

## Gizlilik

- **Mesaj metni yalnızca sekmenin belleğinde durur;** sekme kapanınca ya da sohbet değişince silinir. Asistan cevabının yalnızca başı ve sonu, birkaç kural için okunur.
- **Kalıcı olarak yalnızca ayarlar ve günlük sayılar saklanır** (90 gün). Bu sayılara metin, sohbet kimliği ya da adres giremez. "Tüm verilerimi sil" hepsini siler.
- **Varsayılan ayarlarla hiçbir mesaj cihazdan çıkmaz.** Tek istisna kullanıcının açtığı anlam desteğidir: açıkken son turların kısaltılmış bir bölümü Kâfi sunucusuna gider ve saklanmaz. Kişisel sohbetlerde hiç gönderilmez.
- **Ağ denetimi testlerin parçasıdır.** Her test çalıştırmasında derlenmiş kod taranır; arka plandaki tek değerlendirici isteği dışında ağ çağrısı olmadığı doğrulanır ([`no-network.test.ts`](extension/src/no-network.test.ts)). Depodaki ayarda sunucu adresi boştur.
- **Az izin:** Yalnızca `storage` ve `clipboardWrite` izni; yalnızca desteklenen beş sitede çalışır; hiçbir kaynak ağdan yüklenmez.
- **Saha çalışması yalnızca davetliler için** ([Bölüm 13](docs/13_saha_calismasi.md)): varsayılan kapalı; katılımcı kodu ve onamla başlar. Kayıtlar metin içermez, yalnızca katılımcının bilgisayarında durur; dosyayı katılımcı kendisi gönderir.

Ayrıntılar: [Gizlilik politikası](docs/PRIVACY.md).

---

## Kurulum ve çalıştırma

### Eklentiyi kurmak

Gerekenler: Node.js 22 ve Chrome.

```bash
cd extension
npm ci               # bağımlılıkları kurar
npm run check        # tip kontrolü, testler ve derleme (çıktı: extension/dist)
```

1. Chrome'da `chrome://extensions` sayfasını aç ve sağ üstten **Geliştirici modu**nu aç.
2. **Paketlenmemiş öğe yükle** ile `extension/dist` klasörünü seç. Karşılama ekranı açılır.
3. Açık sohbet sekmesini yenile.

Ne olduğunu görmek için sohbet sayfasında geliştirici konsolunu açıp `[KafiAI]` diye süz; her karar sayı ve etiketle yazılır, mesaj metni yazılmaz.

### Anlam desteğini yerelde denemek

Anthropic API anahtarı gerekir. Sunucu çalıştığı sürece terminal açık kalmalı.

```bash
cd server
npm ci
export ANTHROPIC_API_KEY="anahtarınız"
npm run local        # http://localhost:8787/api/judge
```

Ayrı bir terminalde eklentiyi bu adresle derle, Chrome'da eklentiyi ve sohbet sekmesini yenile, pencereden **Anlam desteği**ni aç:

```bash
cd extension
KAFI_JUDGE_URL=http://localhost:8787/api/judge npm run build
```

Konsolda `anlam: karar gelmedi (ag)` görürsen sunucu kapalıdır. Vercel kurulumu, mağaza paketi ve Chrome Web Store adımları: [Bölüm 10](docs/10_deployment.md).

### Testler ve yeniden üretim

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
make test                                   # Python testleri ve eklenti: tip kontrolü, testler, derleme
python scripts/make_readme_figures.py       # README grafikleri (outputs/ içindeki sayılardan)
```

Ham veri gerektiren testler veri yoksa açık bir mesajla atlanır. GitHub Actions her push ve pull request'te aynı kontrolleri çalıştırır. Bir kural değişikliği her zaman TypeScript ve Python'da birlikte yapılır ve parite örneği eklenir.

**Bütün analizi ve modeli baştan üretmek**

```bash
python scripts/run_eda.py                          # WildChat 1M örneklemi ve ilk analiz
python scripts/fetch_wildchat48.py                 # yaklaşık 2 GB
python scripts/fetch_wildfeedback.py               # yaklaşık 0,6 GB
python scripts/build_dataset.py --source 48m       # ayrıca 48m_turkish, 1m, wildfeedback
python scripts/run_eda_48m.py                      # şekiller
python scripts/compute_findings.py                 # outputs/findings.json
python scripts/train_models.py                     # model karşılaştırması (Bölüm 8)
python scripts/build_turn_dataset.py --source 48m  # tur verisi
python scripts/train_turn_model.py                 # eklentinin modeli
python scripts/make_turn_parity_fixture.py         # model değiştiyse mutlaka
python scripts/evaluate_replay.py                  # gerçek sohbetlerde yeniden oynatma (yaklaşık 10 dk)
```

**Makale hakem istekleri** (K54, K55; Bölüm 12 ve 13)

```bash
python scripts/check_overlap.py                    # eğitim ile replay örtüşmesi (önce fetch_wildchat48 ve build_turn_dataset)
python scripts/evaluate_replay.py --csv            # öneri düzeyinde tablo: outputs/replay_cards.csv
python scripts/evaluate_replay.py --exclude outputs/overlap_wildfeedback_ids.txt --out outputs/replay_eval_ortusmesiz.json
python scripts/evaluate_external_labels.py --only multiturn   # insan etiketli MultiTurn Feedback
python scripts/make_label_packages.py              # kör etiketleme paketleri (data/etiketleme/, depoya girmez)
python scripts/analyze_labels.py --lang en --a outputs/etiketler/etiketler_en-1.csv --b outputs/etiketler/etiketler_en-2.csv
python scripts/majority_labels.py --lang en --files outputs/etiketler/etiketler_en-1.csv outputs/etiketler/etiketler_en-2.csv outputs/etiketler/etiketler_en-kalibrasyon.csv
python scripts/analyze_field_study.py saha_dosyalari/   # saha çalışması dosyaları
```



---

## Repo yapısı ve belgeler

```
SIC_AI_18_Capstone_Group_1/
├── README.md, CHANGELOG.md, Makefile
├── docs/               Rapor bölümleri 01 ile 13, gizlilik politikası, ekran görüntüleri (gorseller/)
├── extension/          Chrome eklentisi (TypeScript)
│   ├── src/adapters/   Beş sitenin sayfasını okuma ve gönderim doğrulaması
│   ├── src/core/       Karar çekirdeği: NLP adımları, tur modeli, halka ve kart kuralları
│   ├── src/ui/         Şerit, halka, çıkış kartı
│   ├── src/popup/      Araç çubuğu penceresi
│   ├── src/study/      Saha çalışması sayfası (yalnızca davetli katılımcılar)
│   ├── src/background/ Ayarlar ve isteğe bağlı değerlendirici istemcisi
│   ├── src/data/       Model, kurallar ve metinler (JSON; Python da okur)
│   └── test-snapshots/ Temizlenmiş gerçek sayfa görüntüleri
├── server/             İsteğe bağlı anlam desteği sunucusu (Vercel fonksiyonu)
├── src/kafiai/         Python paketi: veri hattı, etiket, öznitelikler, eklenti kurallarının ikizi
├── scripts/            Veri indirme, analiz, eğitim, değerlendirme ve grafik betikleri
├── tests/              Python testleri, Türkçe senaryolar, iki dilin parite örnekleri
├── prova/              Açık etiketleme provası ve Türkçe davranış seti
├── figures/            Analiz grafikleri; readme/ altında bu sayfanın özet grafikleri
├── outputs/            Tüm sayılar (JSON); README'deki her sayı buradan
└── data/README.md      Veri kaynakları (ham veri repoya girmez)
```

| Soru | Nereye bakmalı |
|---|---|
| Hangi çalışmalara dayanıyorsunuz? | [Bölüm 1, Literatür taraması](docs/01_literature_review.md) |
| İlk veri analizi | [Bölüm 2, Veri araştırması](docs/02_data_research.md) |
| Neden bu teknolojiler? | [Bölüm 3, Teknoloji incelemesi](docs/03_technology_review.md) |
| Proje önerisi | [Bölüm 4, Konsept notu](docs/04_concept_note.md) |
| Hangi kararı neden aldınız? | [Bölüm 5, Mimari kararlar](docs/05_architecture_decisions.md) |
| Ürün neyi yapıyor, neyi yapmıyor? | [Bölüm 6, Ürün kapsamı](docs/06_product_scope.md) |
| Veri setleri ve kaynaklar | [Bölüm 7, Kaynaklar](docs/07_resources.md) |
| Veri hazırlama, etiket, model karşılaştırması | [Bölüm 8](docs/08_data_preparation_and_model.md) |
| Eklentideki model ve kalibrasyon | [Bölüm 9, Tur modeli](docs/09_turn_model.md) |
| Kurulum, güvenlik, güncel sonuçlar | [Bölüm 10, Deployment](docs/10_deployment.md) |
| İnsan etiketlemesi nasıl yapılacak? | [Bölüm 11, Etiket rehberi (taslak)](docs/11_etiket_rehberi.md) |
| Hakem istekleri için kör etiketleme | [Bölüm 12, Kör insan etiketlemesi](docs/12_kor_etiketleme.md) |
| Saha çalışması nasıl yürür, ne kaydedilir? | [Bölüm 13, Saha çalışması protokolü](docs/13_saha_calismasi.md) |
| Neler değişti? | [CHANGELOG](CHANGELOG.md) |

---

## Sınırlar ve ilkeler

**Sınırlar**

- Değerlendirme verisi (WildFeedback) çoğunlukla İngilizce ve memnuniyetsizlik etiketi bir dil modeliyle üretildi. İnsan etiketiyle yapılan kontrol ([Bölüm 12](docs/12_kor_etiketleme.md)) kart isabetini doğruluyor, ama Türkçe örneklem küçük (152 mesaj) ve uzlaşma turu yapılmadı.
- Yeniden oynatma, kullanıcının bir öneriyi gördükten sonra davranışını değiştirip değiştirmediğini ölçemez; bunun için gerçek kullanıcı çalışması gerekir.
- ChatGPT uzun sohbetlerde eski turları sayfaya çizmediği için açılan uzun bir sohbetin geçmişi kısmen okunabilir.
- Copilot yalnızca kişisel hesapta (copilot.microsoft.com) desteklenir.

**İlkeler**

- **Yasak değil, yönlendirme.** Hiçbir şey engellenmez, süre sınırı konmaz, her öneri kapatılabilir.
- **Etiketleme değil, farkındalık.** Kimseye "bağımlısın" denmez; puan, seri ya da rozet yoktur.
- **Gizlilik öncelikli.** Mesajlar cihazda işlenir ve saklanmaz.
- **Açıklanabilirlik.** Her öneri nedenini söyler.
- **Suçlamayan dil.** Metinler "İstersen…" diye başlar; döngünün bir kısmının modelden kaynaklandığını da söyler.
- **Ölçülmeyen eklenmez.** Her kural ayrı bir örneklemde seçilir, başka bir örneklemde doğrulanır.
- **Profesyonel desteğin yerini almaz.** Kişisel ve duygusal sohbetlerde öneri gösterilmez.
