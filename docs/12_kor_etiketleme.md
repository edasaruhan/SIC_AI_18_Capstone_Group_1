# Bölüm 12: Kör İnsan Etiketlemesi (Hakem İstekleri 3a ve 4)

**Proje:** Kâfi AI
**Amaç:** Yeniden oynatmadaki "memnuniyetsizlik" etiketleri WildFeedback'ten geliyor ve WildFeedback'in etiketleri bir dil modeliyle üretildi. Hakemlerin "etiketler modelden geliyor" eleştirisine cevap olarak aynı mesajları iki insan, modelin ve eklentinin kararını görmeden etiketler. Türkçe sohbetlerde aynı işlem, eklentinin tekrar ve memnuniyetsizlik sinyallerinin Türkçede de çalışıp çalışmadığını gösterir.
**Araçlar:** `scripts/make_label_packages.py` (paket), `scripts/analyze_labels.py` (analiz)

Bu bölüm [Bölüm 11'deki etiket rehberinin](11_etiket_rehberi.md) memnuniyetsizlik tanımını (§3.1) kullanır, ama yalnızca hakemlerin istediği tek soruyu (Türkçede iki soruyu) sorar. Rehberdeki dört boyutlu tam etiketleme bundan ayrı bir çalışmadır.

## 1. Ne etiketlenir?

Etiketleme birimi **bir kullanıcı mesajıdır.** Etiketleyici sohbeti o mesaja kadar görür: önceki kullanıcı mesajları ve asistan cevapları. Sonrasını görmez. Bu, eklentinin karar verdiği anla aynıdır.

| Soru | Seçenekler | Dil |
|---|---|---|
| **Memnuniyetsiz:** Kullanıcı bu mesajda, bir önceki asistan cevabından memnun olmadığını gösteriyor mu? | Evet / Hayır / Emin değilim | İngilizce ve Türkçe |
| **Tekrar:** Bu mesaj, kullanıcının daha önce istediği bir şeyi yeniden istemesi mi (aynı ya da farklı kelimelerle)? | Evet / Hayır / Emin değilim | Yalnızca Türkçe |

**Memnuniyetsiz = Evet** (rehber §3.1'deki "açık" ya da "örtük"):
* Kullanıcı önceki cevabın tamamının ya da bir parçasının yanlış, eksik ya da istenmeyen olduğunu söylüyor ("hâlâ hata veriyor", "bu değil", "that's not what I asked"). Kibarca söylemesi fark etmez.
* Kullanıcı yorum yapmadan aynı isteği yeniden istiyor ve önceki cevabın o isteği karşılamadığı görülüyor.

**Memnuniyetsiz = Hayır:**
* Yeni bir istek, sıradaki adım, yeni bir koşul ("bir de glutensiz olsun") ya da planlı bir seri ("şimdi aynısını B için yap").
* "Teşekkürler", "tamam", "devam" gibi geri bildirim taşımayan mesajlar.
* Değişiklik isteği tek başına ("ikinci örneği değiştir") memnuniyetsizlik değildir.

**Emin değilim:** İfade iki yöne de okunabiliyorsa. Kısaca nedenini not alanına yazın.

**Tekrar = Evet:** Kullanıcı daha önce istediği bir şeyi yeniden istiyor; kelimeler farklı olabilir ("ankaranın başkenti neresidir?" → "ankaranın başkenti hangi şehir"). Planlı seri ve yeni bir alt istek tekrar değildir.

## 2. Hangi mesajlar? (katmanlı örneklem)

Memnuniyetsizlik WildFeedback'te mesajların yalnızca %5'inde var; 300 tamamen rastgele mesajda bu yaklaşık 15 mesaj eder. Bu kadar azıyla güvenilir oran çıkmaz. Bu yüzden ekip katmanlı seçime karar verdi. Her katman kendi havuzundan bağımsız, basit rastgele seçilir. Bir mesaj iki katmana düşerse bir kez etiketlenir, analizde ikisinde de sayılır. Etiketleyiciler hangi katmandan geldiğini görmez; iki etiketleyici maddeleri farklı rastgele sırada görür.

**İngilizce** (WildFeedback replay örneklemi, 20.000 sohbet; tur modelinin eğitim verisiyle örtüşen 1.383 sohbet çıkarıldı, bkz. [Bölüm 5, K55](05_architecture_decisions.md))

| Katman | Sayı | Havuz |
|---|---|---|
| rastgele | 100 | Bütün uygun mesajlar (86.416 mesaj, 18.617 sohbet) |
| wf_dsat | 100 | WildFeedback'in "memnuniyetsiz" dediği mesajlar (havuz 5.101) |
| serit | 50 | Eklentinin gönderimden önce şerit çıkardığı mesajlar (havuz 2.278) |
| kart | 50 | Eklentinin kart gösterdiği cevaptan sonraki kullanıcı mesajı (havuz 3.281) |

İngilizce pakette 299 madde, 289 farklı sohbet var: bir mesaj hem wf_dsat hem serit katmanına düştü ve bir kez etiketlenir.

**Türkçe** (WildChat 4.8M'in on parçasındaki Türkçe sohbetler, şablonlar çıkarılmış; sohbet başına en çok bir mesaj)

| Katman | Sayı | Havuz |
|---|---|---|
| rastgele | 75 | Bütün uygun mesajlar (1.492 mesaj, 267 sohbet) |
| onarim | 50 | Güçlü onarım ifadesi olan mesajlar (memnuniyetsizlik sinyali; havuz 101 mesaj) |
| benzer | 31 | Tekrar dedektörünün benzer dediği mesajlar (tekrar sinyali; havuzdaki 31 sohbetin hepsi) |

Türkçe pakette 152 madde, 133 farklı sohbet var. Benzer mesaj havuzu küçük olduğu için hedef 50'ye ulaşılamadı; bu yüzden rastgele katman büyütüldü. Uygun mesaj: sohbetin ikinci ve sonraki kullanıcı mesajları (önünde bir asistan cevabı var).

## 3. Adım adım

1. **Paket:** `python scripts/make_label_packages.py`. Çıktılar:
   * `data/etiketleme/etiketleme_<dil>_A.html` ve `_B.html`: etiketleme aracı. Mesaj metinlerini içerir; depoya girmez. Etiketleyicilere özel olarak gönderilir.
   * `outputs/etiketleme_anahtar_<dil>.csv`: hangi madde hangi sohbetin hangi mesajı, hangi katmanda, WildFeedback ne demiş, eklenti ne yapmış. **Metin yok.** Etiketleyiciler bu dosyayı etiketleme bitene kadar açmaz.
   * `outputs/etiketleme_evren_<dil>.json`: havuz büyüklükleri (ağırlıklı oranlar için).
2. **Etiketleme:** A ve B kendi dosyasını tarayıcıda açar (internet gerekmez). Önce açıklama ekranı gelir. Her maddede sohbet o mesaja kadar görünür, etiketlenecek mesaj çerçevelidir. Kısayollar: `E` evet, `H` hayır, `B` emin değilim; Türkçede ikinci soru için `1`, `2`, `3`; `→` sonraki. Etiketler tarayıcıda kendiliğinden saklanır, kapatıp sonra devam edilebilir. Bitince **CSV indir** ile dosya alınır.
3. **Kurallar:** Etiketleyiciler birbirini görmeden ve etiketleme bitene kadar konuşmadan çalışır. Asıl etiketleme projeden habersiz iki kişiyle yapıldı; kuralları yazan geliştiricinin etiketleri kalibrasyon turu olarak ayrı tutuldu (bkz. §5.6).
4. **Uyum:** `python scripts/analyze_labels.py --lang en --a outputs/etiketler/etiketler_en-1.csv --b outputs/etiketler/etiketler_en-2.csv`. Uyum, uzlaşmadan önce raporlanır. Üç etiketçili dayanıklılık kontrolü `scripts/majority_labels.py` ile yapılır (§5.5).
5. **Uzlaşma (isteğe bağlı):** Anlaşmazlıklar konuşulur ve `madde,memnuniyetsiz[,tekrar]` sütunlu bir dosyaya yazılır; analiz `--uzlasma` ile yeniden çalıştırılır.

## 4. Analiz

`analyze_labels.py` şunları hesaplar (her oran %95 Wilson aralığıyla):

* **Uyum:** ham uyum ve Cohen kappa; üç sınıf, "emin değilim"i "hayır" sayan iki sınıf ve yalnızca emin olunan maddeler ayrı ayrı. Başlangıç hedefi rehberdeki gibi en az %80 ham uyum ve en az 0,60 kappa (§7.3).
* **Altın etiket:** uzlaşma dosyası varsa o. Yoksa iki tanım yan yana: katı (ikisi de evet) ve gevşek (en az biri evet).
* **İngilizce:**
  * İnsanlara göre taban oran (rastgele katman).
  * WildFeedback etiketinin insanlara göre kesinliği P(insan evet | WF evet) ve WF hayır dediğinde insanların evet deme oranı. Yakalama, havuz büyüklükleriyle ağırlıklandırılır: wf_dsat katmanı WF=1 mesajların, rastgele katmandaki WF=0 mesajlar da WF=0 mesajların basit rastgele örneklemidir.
  * Eklentinin şerit ve kartlarının insan etiketine göre isabeti; aynı maddelerde WildFeedback'e göre isabet yanında verilir. Böylece replay'deki isabetin modelin etiketleri yüzünden şişip şişmediği doğrudan görülür.
* **Türkçe:** taban oranlar; onarım sinyalinin "memnuniyetsiz" kesinliği, tekrar sinyalinin "tekrar" kesinliği ve ağırlıklı yakalamaları.

Kart katmanında etiketlenen mesaj, kartın gösterildiği cevaptan sonraki kullanıcı mesajıdır. Bu, replay'deki tanımın ("o tur ya da sonraki tur") katı yarısıdır; replay sonucuyla karşılaştırırken `outputs/replay_cards.csv` içindeki `memnuniyetsiz_sonraki_tur` sütunu kullanılır.

## 5. Sonuçlar

### 5.1 Etiketçiler

Asıl etiketleme projeyi tanımayan, birbirinden bağımsız iki kişiyle yapıldı (Etiketçi 1 ve Etiketçi 2). İkisi de aynı paketi (A) kullandı; bu yüzden dosyalardaki `etiketleyici` sütunu ikisinde de "A" yazıyor. Dosyalar ham haliyle `outputs/etiketler/` altında: `etiketler_<dil>-1.csv`, `etiketler_<dil>-2.csv`. Geliştiricinin etiketleri `etiketler_<dil>-kalibrasyon.csv` adıyla duruyor ve asıl sonuca girmiyor.

### 5.2 Uyum

| Soru | Ham uyum | Cohen kappa | Evet ile diğeri (kappa) | İkisinin de emin olduğu maddeler |
|---|---|---|---|---|
| İngilizce, memnuniyetsiz | %86,3 | 0,78 | 0,83 | 226 madde, %97,8 uyum, kappa 0,96 |
| Türkçe, memnuniyetsiz | %83,6 | 0,73 | 0,75 | 113 madde, %98,2 uyum, kappa 0,96 |
| Türkçe, tekrar | %83,6 | 0,66 | 0,67 | 146 madde, %86,3 uyum, kappa 0,70 |

Başlangıç hedefi (en az %80 ham uyum ve en az 0,60 kappa) üç soruda da aşıldı. Anlaşmazlıkların neredeyse tamamı bir etiketçinin "emin değilim" dediği maddelerde. İngilizcede 37, Türkçe memnuniyetsizlikte 16 maddede ikisi birden "emin değilim" dedi; bu maddeler katı ve gevşek altın etikette "hayır" sayılır. Uzlaşma turu yapılmadı, bu yüzden sonuçlar katı ve gevşek tanımın verdiği aralık olarak veriliyor.

### 5.3 İngilizce: WildFeedback ve eklenti

| Ölçü | Katı | Gevşek | WildFeedback'e göre (aynı maddeler) |
|---|---|---|---|
| Rastgele mesajlarda memnuniyetsizlik | %13,0 (13/100) | %17,0 | %5,0 |
| Kartın isabeti | %24,0 (12/50; %95 aralık 14,3 ile 37,4) | %26,0 (13/50) | %20,0 |
| Benzer mesaj şeridinin isabeti | %12,0 (6/50; 5,6 ile 23,8) | %32,0 (16/50) | %24,0 |
| WildFeedback "evet" dediğinde insanlar da "evet" | %71,4 (75/105) | %81,0 (85/105) | |
| WildFeedback "hayır" dediğinde insanlar "evet" | %9,5 (9/95) | %13,7 (13/95) | |
| WildFeedback'in yakaladığı memnuniyetsizlik (ağırlıklı) | %32,1 | %27,1 | |

**Yorum.**
* Kartın isabeti insan etiketiyle WildFeedback'le ölçülenden düşük değil (%24 ile %26, karşısında %20). Replay'deki kart isabeti modelin etiketi yüzünden şişmemiş.
* Benzer mesaj şeridinin aralığı geniş. Şerit çoğunlukla düz tekrarlarda çıkıyor ve insanlar düz bir tekrarı her zaman memnuniyetsizlik saymıyor ("sıradaki üç maddeyi yap" gibi). Şeridin amacı tekrarı göstermek; Türkçede tekrar sorusundaki yüksek isabet (§5.4) bunu destekliyor.
* WildFeedback'in "memnuniyetsiz" dediği mesajların büyük bölümünde insanlar da memnuniyetsizlik görüyor, ama insanların gördüğü memnuniyetsizliklerin yalnızca yaklaşık üçte birini işaretliyor. Model etiketi isabetli ama eksik; bu, replay'deki taban oranın (%5) gerçek oranın altında olduğu anlamına da geliyor.

### 5.4 Türkçe: eklentinin sinyalleri

| Ölçü | Katı | Gevşek |
|---|---|---|
| Rastgele mesajlarda memnuniyetsizlik | %5,3 (4/75) | %12,0 (9/75) |
| Onarım sinyalinin memnuniyetsizlik isabeti | %54,0 (27/50; 40,4 ile 67,0) | %58,0 (29/50) |
| Rastgele mesajlarda tekrar | %12,0 (9/75) | %25,3 (19/75) |
| Benzer sinyalinin tekrar isabeti | %83,9 (26/31; 67,4 ile 92,9) | %93,5 (29/31) |

Onarım sinyali rastgele mesajlara göre katı tanımla yaklaşık 10 kat, gevşek tanımla yaklaşık 5 kat daha isabetli. Benzer sinyali sırasıyla yaklaşık 7 ve 4 kat. Türkçe havuz küçük (267 sohbet), bu yüzden sonuç "kurallar Türkçede de çalışıyor mu?" sorusuna ilk kanıttır.

### 5.5 Dayanıklılık kontrolü: üç etiketçi

Kalibrasyon etiketleri üçüncü etiketçi olarak eklenip çoğunluk oyu (üç kişiden en az ikisi "evet") alındığında sonuçlar değişmiyor: İngilizcede kart %24,0, şerit %28,0, rastgele mesajlarda memnuniyetsizlik %14,0, WildFeedback kesinliği %80,0; Türkçede onarım sinyali %54,0, benzer sinyali %93,5. Üç kişinin uyumu orta düzeyde (Fleiss kappa İngilizcede 0,41, Türkçe memnuniyetsizlikte 0,40, tekrarda 0,48), çünkü kalibrasyon etiketleri asıl etiketçilerden ayrışıyor (§5.6). Çıktılar `outputs/insan_etiketi_uc_etiketci_<dil>.json` ve `outputs/insan_etiketi_<dil>_cogunluk.json`.

### 5.6 Kalibrasyon turu ve gelecek çalışma

İlk turu kuralları yazan geliştirici etiketledi. Bu turda "yeni istek" ile "memnuniyetsizlik" ayrımı kaydı: aynı kalıpta sıradaki işi isteyen mesajlar (metni parça parça çevirtmek, art arda benzer kod soruları) memnuniyetsizlik olarak işaretlendi. Kalibrasyon etiketleri asıl etiketçilerle düşük uyumlu (memnuniyetsizlikte Cohen kappa 0,22 ile 0,33). Bu yüzden asıl etiketleme projeden habersiz iki kişiye verildi.

Kayma kendi başına bir bulgu: İngilizcede 87, Türkçede 48 mesajı yalnızca geliştirici "evet" diye işaretledi; İngilizcedekilerin 29'u şerit, 30'u rastgele katmanda. Bu mesajların ortak noktası, kullanıcının memnuniyetsizliğini belli etmeden verimsiz bir döngüde ilerlemesi. Memnuniyetsizlik etiketi bu örüntüyü kapsamıyor; [Bölüm 11'deki](11_etiket_rehberi.md) çok boyutlu rehberde ayrı bir boyut olarak tanımlanıp iki etiketçiyle etiketlenmesi gelecek çalışmadır.

## 6. Sınırlar

* Asıl etiketçilerin gönderdiği dosyalarda aracın her etikete yazdığı zaman bilgisi yok (birinde bütün satırlarda tek bir değer, diğerinde boş). Bu yüzden etiketleme süresi raporlanamıyor.
* Uzlaşma turu yapılmadı; sonuçlar katı ve gevşek tanım arasında aralık olarak veriliyor.
* Türkçe havuz küçük (on parçadaki 267 sohbet). Sonuçlar "Türkçede çalışıyor mu?" sorusuna ilk kanıttır, genel doğruluk değildir.
* Kart katmanında etiketlenen yalnızca sonraki mesajdır; kartın gösterildiği turdaki mesaj ayrı etiketlenmez.
