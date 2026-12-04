# Bölüm 13: Saha Çalışması Protokolü (Hakem İsteği 5)

**Proje:** Kâfi AI
**Durum:** Hazırlık tamam; **veri toplama etik kurul onayı ve yazılı onam formu gelince başlar.** Anket soruları yöneticinin formu gelince güncellenecek.
**Karar:** [Bölüm 5, K54](05_architecture_decisions.md)

## 1. Amaç

Yeniden oynatma, önerilerin doğru anda çıkıp çıkmadığını gösteriyor ama önerinin kullanıcının davranışını değiştirip değiştirmediğini gösteremiyor. Saha çalışması 10 ile 20 gönüllüde iki hafta sürer. Öneriler sohbetlerin yarısında rastgele gösterilmez; böylece önerinin etkisi iki kol karşılaştırılarak ölçülür.

## 2. Tasarım

| | |
|---|---|
| Katılımcı | 10–20 gönüllü, 18 yaş üstü, eklentiyi kendi günlük kullanımında çalıştırır |
| Süre | 14 gün; sonra kayıt kendiliğinden durur |
| Rastgeleleştirme birimi | Sohbet. İlk öneri koşulu oluştuğunda sohbet "goster" ya da "gizle" koluna düşer (olasılık 0,5) |
| Rastgelelenen öneriler | Benzer mesaj ve kısa düzeltme şeritleri, çıkış kartı, onay zinciri önerisi. Halka ve haftalık özet iki kolda da aynıdır |
| Kontrol kolu | Öneri gösterilmez, mesaj bekletilmez; koşul yine sayılır (`gizlendi_rastgele`). Kayıt kuralları (sohbet başına bir kısa tekrar şeridi, aynı turda kart yok) iki kolda aynı işler |
| Anket | Öneri gösterildikten ya da gizlendikten sonraki **ilk cevap bitişinde**, iki kolda aynı kuralla. Sohbet başına en çok 1, günde en çok 5. Açık bir şerit ya da kart varken sorulmaz, bir sonraki cevaba kalır. "Geç" ile atlanabilir |
| Kayıt yeri | Yalnızca katılımcının bilgisayarı. Katılımcı dosyayı kendisi indirip gönderir |

Bütün sayılar `extension/src/data/study-config.json` dosyasındadır; form gelince sorular orada değiştirilir.

## 3. Katılımcı akışı

1. Araştırmacı katılımcıya onam formunu ve bir **katılımcı kodu** verir (ör. `KAFI-07`; ad ya da e-posta değil).
2. Katılımcı eklentiyi kurar. Pencerede **Ayarlar → Saha çalışması** sayfasını açar.
3. Kodu girer, "Onam formunu okudum, imzaladım ve kabul ediyorum" kutusunu işaretler ve **Çalışmayı başlat** der. Sayfa, neyin kaydedildiğini ve neyin kaydedilmediğini başlamadan önce gösterir.
4. Yapay zeka sohbetlerini her zamanki gibi kullanır.
5. 14 gün sonunda (ya da ayrılırken) aynı sayfada **Çalışma verisini indir** der ve `kafiai_saha_<kod>.json` dosyasını araştırmacıya gönderir. İsterse sonra **Çalışma verimi sil** ile kayıtları siler.

Katılımcı istediği an **Çalışmadan ayrıl** diyebilir; kayıt durur, öneriler her sohbette normal çalışır.

## 4. Ne kaydedilir, ne kaydedilmez?

Kaydedilen her olay şu alanlardan oluşur; başka alan yoktur:

| Alan | Anlamı | Değerler |
|---|---|---|
| `t` | Zaman | ISO, saniye |
| `s` | Sohbet numarası | Rastgele 8 onaltılık hane; sohbetin içeriğinden ya da adresinden türetilmez |
| `k` | Kol | `goster`, `gizle` ya da boş (henüz atanmadı) |
| `o` | Olay | Sayaç şemasındaki olaylar (`send`, `strip`, `card`, `hint`, `ring`, `signal`, `loop_end`, `conversation` …) ve `calisma`, `kol`, `anket`, `anket_cevap` |
| `d` | Ayrıntı | Şemadaki sabit sözcükler (`tetiklendi`, `gosterildi`, `gizlendi_rastgele`, `yine_de_gonder` …) ya da anket soru kimliği |
| `p`, `g`, `l` | Platform, görev türü, uzunluk kovası | Şemadaki kısa listeler |
| `a` | Anket cevabı | Yapılandırmadaki seçenek kimlikleri (`evet`, `kismen`, `hayir`) |

**Kaydedilmeyenler:** mesajlar, yapay zekanın cevapları, sohbet adresleri, sitenin sohbet kimlikleri, ad, e-posta. Eklenti her olayı yazmadan önce izinli listeyle denetler (`sanitizeEvent`); listede olmayan bir değer, metin dahil, yazılamaz. Bunu testler sınar: uçtan uca senaryoda günlüğe hiçbir mesaj kelimesi ve sohbet adresi girmez (`extension/src/content/study.test.ts`).

## 5. Analiz planı

`python scripts/analyze_field_study.py <dosyaların_klasörü>` bütün katılımcı dosyalarını birleştirir.

* **Birim:** kolu atanmış (en az bir öneri koşulu oluşmuş) sohbet.
* **Sonuçlar** (her kol için oran, %95 aralık ve "goster eksi gizle" farkı):
  * `anket_evet_ya_da_kismen`, `anket_evet`: "Bu sohbette istediğini alamadığını hissediyor muydun?"
  * `yeniden_tetik`: ilk tetiklenmeden sonra aynı sohbette yeni bir öneri koşulu oluştu mu (döngü sürdü mü). Tetiklenme, öneri gösterilmeden önce iki kolda aynı kuralla sayılır.
  * `dongu_birakildi`, `dongu_toparlandi`: döngü nasıl bitti.
  * `sohbet_dongu`: sohbet sonunda döngü sınıfı.
  * `taze_baslat`: karttan ya da şeritten yeni sohbete geçildi mi.
* **Kümelenme:** aynı katılımcının sohbetleri bağımsız değildir. Betiğin aralıkları bunu hesaba katmaz; makaledeki asıl test için katılımcıyı rastgele etki olarak alan lojistik model önerilir. Betik katılımcı başına sohbet sayılarını da verir.
* **Dikkat:** Kontrol kolunda tetikleyen mesaj gönderilir, gösterme kolunda bekletilir. Bu yüzden "gönderilen benzer mesaj sayısı" iki kolda eşit ölçülmez ve sonuç olarak kullanılmaz.

## 6. Etik ve hazırlık durumu

* Veri toplama yalnızca etik kurul onayından ve yazılı onamdan sonra başlar. Onam formu yöneticiden gelecek.
* Özellik eklentide varsayılan kapalıdır; kod girilmeden hiçbir şey değişmez ve hiçbir şey kaydedilmez.
* Gizlilik politikası güncellendi ([PRIVACY.md](PRIVACY.md), bölüm 4).
* Uçtan uca denendi: eklenti Chromium'a yüklendi, katılım sayfasından başlatıldı, sahte bir sohbet sayfasında altı sohbette iki kol da rastgele çıktı, anket iki kolda geldi, altıncı sohbette günlük sınır devreye girdi, indirilen dosyada metin bulunmadı ve dosya analiz betiğiyle okundu.
