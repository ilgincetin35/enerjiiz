<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.png">
  <img src="docs/assets/logo.png" alt="Enerjiİz Logo" width="420">
</picture>

# Enerjiİz

### Kamu Binaları Enerji Kıyaslama ve Fatura Anomali Sistemi

*Kamu kurumları için web tabanlı Karar Destek ve Enerji İstihbaratı (Energy Intelligence) platformu*

![Durum](https://img.shields.io/badge/durum-tamamlandı-brightgreen)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688)
![Veritabanı](https://img.shields.io/badge/DB-MS%20SQL%20Server-CC2927)
![Sprint](https://img.shields.io/badge/takvim-1--8%20Aralık%202026-informational)
![SQLite](https://img.shields.io/badge/demo%20DB-SQLite-003B57?logo=sqlite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-UI-06B6D4?logo=tailwindcss&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-grafikler-FF6384?logo=chartdotjs&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-rol%20tabanlı%20yetki-000000?logo=jsonwebtokens&logoColor=white)
[![Testler](https://github.com/ilgincetin35/enerjiiz/actions/workflows/test.yml/badge.svg)](https://github.com/ilgincetin35/enerjiiz/actions/workflows/test.yml)

<br>

<img src="docs/assets/ekranlar/giris-animasyon.gif" alt="Enerjiİz giriş ekranı animasyonu" width="720">

**Elektrik, su ve doğalgaz faturalarını tek yerde toplar. Olağan dışı tüketimi otomatik işaretler. Binaları benzerleriyle kıyaslayıp 1–100 verimlilik puanı verir.**

[Katkılarım](#katkılarım) · [Önce / Sonra](#önce--sonra) · [Ekran görüntüleri](#ekran-görüntüleri) · [Hızlı başlangıç](#hızlı-başlangıç) · [Kurulum](#24-kurulum-ve-çalıştırma-talimatları) · [API](#25-api-endpoint-yapısı)

</div>

## Bir bakışta

| Ne yapar? | Nasıl? |
|-----------|--------|
| Fatura toplar | CSV/Excel toplu yükleme veya elle fatura girişi |
| Anomali bulur | Binanın kendi geçmişine göre Z-Score; kaçak, arızalı sayaç, açık unutulan klima gibi durumlar uyarı olarak düşer |
| Binaları kıyaslar | m² başına tüketim, aynı kategorideki binalarla yüzdelik sıralama, 1–100 puan |
| Tasarruf gösterir | Kapatılan uyarıların TL karşılığı, en büyük tasarruf fırsatı, yönetici raporu |
| Yetki ayırır | Sistem yöneticisi, teknik sorumlu ve üst yönetim için ayrı ekranlar (JWT) |
| Kurulum istemez | IoT veya sensör gerekmez; demo, depodaki SQLite veritabanıyla açılır |

## Katkılarım

Enerjiİz, Dokuz Eylül Üniversitesi YBS bölümünde 4 kişilik bir ekip projesidir: **Kübra Seven, Yağmur Tekinkaya, Kardelen Dönmez ve Ilgın Çetin**. İlk sürüm (`v1.0.0`, 8 Aralık 2026) ekipçe teslim edildi. Bu depo, ekip deposunun ([sevenkubra/jira-project-enerjiiz](https://github.com/sevenkubra/jira-project-enerjiiz)) **tam commit geçmişiyle** birlikte kopyasıdır. Herkesin commit'i olduğu gibi duruyor.

`v1.1.0` yenilemesini (arayüz, API, demo, sunum) ben yaptım. Sayılar git geçmişinden alınmıştır (`git log`, `git blame`):

| Ölçüt | Benim payım |
|-------|-------------|
| Şu anki kod satırları (Python, HTML, JS, CSS; belge hariç) | **%63** (3.245 / 5.122 satır) |
| `v1.0.0` sonrasındaki commit'ler | **8 commit'in 6'sı** (1'i benim açtığım PR'da) |
| Birleştirilen PR'lar | **8 PR** (toplam 27 birleştirilmiş PR içinden) |
| Tüm commit'ler (birleştirme hariç) | 43 commit'in 13'ü (Kübra ile birlikte en fazla) |

**Ne yaptım**

| Dönem | İş | Bağlantı |
|-------|----|----------|
| Tüm dönem | Jira sprintlerinin açılması, sprint planlama ve görev takibi (`EIZ` panosu; panoyu kuran ve yöneticisi: Kübra) | [Sprint listesi](docs/jira-sprint-listesi.csv) |
| Sprint 1 | Örnek veri dosyası (`seed.xlsx`) ve fatura aktarım betikleri | [PR 5](https://github.com/sevenkubra/jira-project-enerjiiz/pull/5) |
| Sprint 1 | Excel satırlarını sayaç abone numarasına eşleme, yükleme yanıtı düzeltmesi | [PR 10](https://github.com/sevenkubra/jira-project-enerjiiz/pull/10) |
| Sprint 1 | Verimsiz binalar ve kurtarılan TL analiz sorguları | [PR 11](https://github.com/sevenkubra/jira-project-enerjiiz/pull/11) |
| Sprint 2 | ROI (maliyet–kazanç) tablosu | [PR 21](https://github.com/sevenkubra/jira-project-enerjiiz/pull/21) |
| Sprint 2 | Rol bazlı arayüz kısıtlaması, canlı KPI ve anomali bağlantıları | [PR 23](https://github.com/sevenkubra/jira-project-enerjiiz/pull/23) |
| Sprint 2 | Logo, dashboard KPI kartları, bina sıralama tablosu, final sunumu | [PR 26](https://github.com/sevenkubra/jira-project-enerjiiz/pull/26) |
| v1.1.0 | Arayüzün baştan yazılması, tüm API'nin `/api/v1` altına alınması, yetki testleri | [PR 28](https://github.com/sevenkubra/jira-project-enerjiiz/pull/28) |
| v1.1.0 | Çift tıkla başlatıcı, demo dosyası, akıllı özet, yönetici raporu | [PR 28](https://github.com/sevenkubra/jira-project-enerjiiz/pull/28) |
| v1.1.0 | Veritabanı adresinin `.env`'den okunması, yoksa SQLite ile açılması | [PR 29](https://github.com/sevenkubra/jira-project-enerjiiz/pull/29) |

**Ekip arkadaşlarımın sahip olduğu bölümler:** anomali tespit motoru ve 1–100 verimlilik puanı (Kübra), FastAPI uç noktaları ve JWT girişi (Yağmur), ilk mobil arayüz ekranları (Kardelen), veritabanı şeması (Kübra).

## Önce / Sonra

Solda ekipçe teslim edilen `v1.0.0` (7 Aralık), sağda benim yenilediğim `v1.1.0` (12 Aralık).

| Ölçüt | v1.0.0 | v1.1.0 |
|-------|--------|--------|
| Arayüz sayfası | 5 | 9 (bina, fatura, rapor, kullanıcı sayfaları eklendi) |
| Otomatik test | 39 | 53 (rol yetki testleri eklendi) |
| API adresleri | Dağınık | Hepsi `/api/v1` altında, hata mesajları Türkçe |
| Fatura yükleme sonucu | Tek mesaj | Satır satır hata raporu, kaydetmeden önce ön kontrol |
| Çalıştırma | Komut satırı ve MS SQL kurulumu | Çift tıkla başlatıcı, kurulumsuz SQLite |
| İnternet olmadan | Arayüz stilleri yüklenmez | Tailwind ve Chart.js yerel kopyadan yüklenir |
| Yönetici için | Yok | Akıllı özet, tasarruf hesabı, yazdırılabilir rapor |

<details open>
<summary><b>Genel bakış</b></summary>

![Genel bakış önce/sonra](docs/assets/once-sonra/dashboard.jpg)
</details>

<details>
<summary><b>Giriş ekranı</b></summary>

![Giriş önce/sonra](docs/assets/once-sonra/giris.jpg)
</details>

<details>
<summary><b>Anomaliler</b></summary>

![Anomaliler önce/sonra](docs/assets/once-sonra/anomaliler.jpg)
</details>

<details>
<summary><b>Toplu fatura yükleme</b></summary>

![Fatura yükleme önce/sonra](docs/assets/once-sonra/fatura-yukleme.jpg)
</details>

<details>
<summary><b>Fatura girişi</b></summary>

![Fatura girişi önce/sonra](docs/assets/once-sonra/manuel-fatura.jpg)
</details>

## Ekran görüntüleri

<table>
  <tr>
    <td width="50%"><img src="docs/assets/ekranlar/dashboard.jpg" alt="Genel bakış"><br><b>Genel bakış:</b> toplam gider, açık uyarılar, akıllı özet</td>
    <td width="50%"><img src="docs/assets/ekranlar/anomaliler.jpg" alt="Anomaliler"><br><b>Anomaliler:</b> kritik ve uyarı seviyesindeki faturalar</td>
  </tr>
  <tr>
    <td><img src="docs/assets/ekranlar/binalar.jpg" alt="Binalar ve sayaçlar"><br><b>Binalar ve sayaçlar:</b> verimlilik puanı ve kıyaslama</td>
    <td><img src="docs/assets/ekranlar/faturalar.jpg" alt="Faturalar"><br><b>Faturalar:</b> dönem ve kaynak bazında liste</td>
  </tr>
  <tr>
    <td><img src="docs/assets/ekranlar/fatura-yukleme.jpg" alt="Toplu fatura yükleme"><br><b>Toplu fatura yükleme:</b> CSV/Excel doğrulama</td>
    <td><img src="docs/assets/ekranlar/manuel-fatura.jpg" alt="Fatura girişi"><br><b>Fatura girişi:</b> tek fatura için form</td>
  </tr>
  <tr>
    <td><img src="docs/assets/ekranlar/yonetici-raporu.jpg" alt="Yönetici raporu"><br><b>Yönetici raporu:</b> yazdırılabilir özet</td>
    <td><img src="docs/assets/ekranlar/kullanicilar.jpg" alt="Kullanıcılar"><br><b>Kullanıcılar:</b> rol tabanlı hesap yönetimi</td>
  </tr>
</table>

## Hızlı başlangıç

**Tek tıkla (Python 3.11+ yeterli):** **Code > Download ZIP** ile indirin, ZIP'i açın, Windows'ta `Baslat-Windows.bat`, macOS'ta `Baslat-Mac.command` dosyasına çift tıklayın.

**Komut satırından:**

```bash
git clone https://github.com/ilgincetin35/enerjiiz.git
cd enerjiiz
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                               # Windows: copy .env.example .env
uvicorn app.main:app --reload
```

Tarayıcıda `http://127.0.0.1:8000` adresini açın. API belgeleri `http://127.0.0.1:8000/docs` adresindedir. Ayrıntılar: [Bölüm 24](#24-kurulum-ve-çalıştırma-talimatları).

> Dokuz Eylül Üniversitesi Yönetim Bilişim Sistemleri öğrencileri **Kübra, Yağmur, Ilgın ve Kardelen** tarafından geliştirilmiştir.

> [!IMPORTANT]
> **Proje durumu:** Enerjiİz **1–8 Aralık 2026** tarihleri arasında 4 kişilik bir ekip tarafından geliştirilmiş ve `v1.0.0` sürümü yayımlanmıştır. Arayüzü ve API'si yenilenen `v1.1.0` sürümünün teslimi **15 Aralık 2026**'dır. Veritabanı adresi `.env` dosyasındaki `DATABASE_URL` ile seçilir: boş bırakılırsa demo, depodaki **SQLite** veritabanıyla (`enerji.db`) kurulumsuz çalışır; `mssql+pyodbc://...` adresi verilirse MS SQL Server kullanılır (bkz. [24.5](#245-ms-sql-server)). Her bileşenin gerçekleşme durumu [Öne Çıkan Özellikler](#6-projenin-öne-çıkan-özellikleri) tablosunda ayrıca izlenir. Henüz kesinleşmemiş kararlar metin içinde **`[VARSAYIM]`** veya **`[AÇIK KARAR]`** etiketiyle işaretlenmiş ve [Varsayımlar ve Açık Kararlar](#27-varsayımlar-ve-açık-kararlar) bölümünde toplanmıştır.

---

## İçindekiler

1. [Proje Hakkında](#1-proje-hakkında)
2. [Projenin Amacı ve Vizyonu](#2-projenin-amacı-ve-vizyonu)
3. [Çözülen Problem ve Kök Nedenleri](#3-çözülen-problem-ve-kök-nedenleri)
4. [Enerjiİz'in Sunduğu Çözümler](#4-enerjiizin-sunduğu-çözümler)
5. [Hedef Kurumlar](#5-hedef-kurumlar)
6. [Projenin Öne Çıkan Özellikleri](#6-projenin-öne-çıkan-özellikleri)
7. [Kullanılan Teknolojiler](#7-kullanılan-teknolojiler)
8. [Sistem Mimarisi ve Klasör Yapısı](#8-sistem-mimarisi-ve-klasör-yapısı)
9. [Veri Akışı ve İşleyiş Süreci](#9-veri-akışı-ve-işleyiş-süreci)
10. [Veritabanı Tasarımı](#10-veritabanı-tasarımı)
11. [Anomali Tespit Algoritması](#11-anomali-tespit-algoritması)
12. [Bina Kıyaslama ve Verimlilik Puanlama Algoritması](#12-bina-kıyaslama-ve-verimlilik-puanlama-algoritması)
13. [Ortak Sayaç Paylaştırma Kuralı](#13-ortak-sayaç-paylaştırma-kuralı)
14. [Kullanıcı Rolleri ve Yetkilendirme (RBAC)](#14-kullanıcı-rolleri-ve-yetkilendirme-rbac)
15. [Ekranlar ve Dashboard Özellikleri](#15-ekranlar-ve-dashboard-özellikleri)
16. [CSV/Excel Veri Yükleme ve Doğrulama Süreci](#16-csvexcel-veri-yükleme-ve-doğrulama-süreci)
17. [ROI ve Kamu Tasarrufu Hesaplama Mekanizması](#17-roi-ve-kamu-tasarrufu-hesaplama-mekanizması)
18. [Güvenlik ve Veri Gizliliği](#18-güvenlik-ve-veri-gizliliği)
19. [Sentetik Veri Seti ve Demo Senaryosu](#19-sentetik-veri-seti-ve-demo-senaryosu)
20. [Ekip Yapısı ve Klasör Sahipliği](#20-ekip-yapısı-ve-klasör-sahipliği)
21. [Proje Geliştirme Süreci ve Sprint Planı](#21-proje-geliştirme-süreci-ve-sprint-planı)
22. [Jira ve GitHub İş Akışı](#22-jira-ve-github-iş-akışı)
23. [Yapay Zekâ Destekli Geliştirme: MCP, AGENTS.md ve skills/](#23-yapay-zekâ-destekli-geliştirme-mcp-agentsmd-ve-skills)
24. [Kurulum ve Çalıştırma Talimatları](#24-kurulum-ve-çalıştırma-talimatları)
25. [API Endpoint Yapısı](#25-api-endpoint-yapısı)
26. [Test Stratejisi](#26-test-stratejisi)
27. [Varsayımlar ve Açık Kararlar](#27-varsayımlar-ve-açık-kararlar)
28. [Gelecekte Eklenebilecek Özellikler](#28-gelecekte-eklenebilecek-özellikler)
29. [Projenin Yenilikçi Yönleri](#29-projenin-yenilikçi-yönleri)
30. [Sonuç ve Değerlendirme](#30-sonuç-ve-değerlendirme)

---

## 1. Proje Hakkında

**Enerjiİz**; belediyeler, devlet üniversiteleri, kamu hastaneleri ve il müdürlükleri gibi çok sayıda binaya sahip kamu kurumlarının **elektrik, su ve doğalgaz** faturalarını analiz eden web tabanlı bir **Karar Destek Sistemidir (Decision Support System – DSS).** Sistem iki temel soruya yanıt verir:

1. **"Hangi faturada olağan dışı bir tüketim var?"** → İstatistiksel anomali tespiti ile gizli su kaçakları, arızalı sayaçlar veya mesai dışında açık unutulan iklimlendirme sistemleri erken yakalanır.
2. **"Hangi binamız benzerlerine göre verimsiz?"** → Binalar kapalı alana göre normalize edilerek aynı kullanım kategorisindeki binalarla kıyaslanır (benchmarking) ve 1–100 arası bir verimlilik puanı alır.

Sistemin ayırt edici yönü, **hiçbir IoT cihazı, sensör veya akıllı sayaç yatırımı gerektirmemesidir.** Kurumların dağıtım şirketlerinden zaten temin ettiği CSV/Excel fatura dökümleri tek bir ilişkisel veritabanında (MS SQL Server) toplanır ve analiz edilir.

Kıyaslama yaklaşımı, ABD Çevre Koruma Ajansı'nın (EPA) *ENERGY STAR Portfolio Manager* aracındaki **akran kıyaslama (peer benchmarking)** fikrinden **esinlenmiştir.** Enerjiİz, ENERGY STAR'ın ulusal bina anketi verisine dayalı regresyon modelini birebir uygulamaz; bunun yerine kurumun kendi bina portföyü içinde, kullanım kategorisine göre **basitleştirilmiş bir yüzdelik sıralama** yöntemi kullanır (bkz. [Bölüm 12](#12-bina-kıyaslama-ve-verimlilik-puanlama-algoritması)).

---

## 2. Projenin Amacı ve Vizyonu

### 2.1. Amaçlar

| # | Amaç | Ölçülebilir Çıktı |
|---|------|-------------------|
| A1 | **Kaçak ve israfı erken yakalamak** | Fatura sisteme girildiği anda anomali seviyesinin (Normal / Dikkat / Kritik) üretilmesi |
| A2 | **Binaları adil biçimde kıyaslamak** | Her bina ve kaynak türü için kategori içi 1–100 verimlilik puanı |
| A3 | **Donanım maliyeti olmadan tasarruf sağlamak** | Sensör/sayaç yatırımı: 0 TL; yalnızca mevcut fatura verisi |
| A4 | **Yönetime somut veri sunmak** | Bina bazında kurtarılan TL, kWh ve m³ değerlerinin raporlanması |
| A5 | **Müdahaleleri izlenebilir kılmak** | Her anomali için müdahale notu, kapatan kişi ve kapanış zamanı |

### 2.2. Vizyon

Enerjiİz'in uzun vadeli vizyonu, kamu kurumlarının enerji ve su giderlerini **"ödenen fatura"** olarak değil **"yönetilen veri"** olarak ele almasını sağlamaktır. Hedef; muhasebe birimi, teknik birim ve üst yönetimin aynı veri kaynağı üzerinden karar verebildiği, denetim süreçlerinde kanıt sunabilen şeffaf bir enerji yönetim kültürüdür.

---

## 3. Çözülen Problem ve Kök Nedenleri

### 3.1. Problem Tanımı

Çok binalı kamu kurumlarında faturalar genellikle **muhasebe birimi tarafından ödenir, ancak teknik birim tarafından analiz edilmez.** Bir binadaki tesisat kaçağı ya da arızalı bir kazan, fatura tutarındaki artış fark edilene kadar aylarca bütçe kaybına neden olabilir.

### 3.2. Kök Neden Analizi

```mermaid
flowchart LR
    P["Fark edilmeyen enerji<br/>ve su israfı"]
    K1["Veri dağınık<br/>farklı portallar, Excel dosyaları"] --> P
    K2["Faturalar yalnızca<br/>ödeme amaçlı işleniyor"] --> P
    K3["Binalar arası<br/>karşılaştırma ölçütü yok"] --> P
    K4["Muhasebe ve teknik birim<br/>arasında bilgi akışı zayıf"] --> P
    K5["Akıllı sayaç yatırımı<br/>bütçe gerektiriyor"] --> P
    K6["Müdahaleler kayıt altına<br/>alınmıyor, tasarruf ölçülemiyor"] --> P
```

| Kök Neden | Sonuç |
|-----------|-------|
| Fatura verileri farklı dağıtım şirketi portallarında ve dağınık Excel dosyalarında tutulur | Tarihsel karşılaştırma yapılamaz |
| Faturalar muhasebe sürecinde yalnızca "ödenecek tutar" olarak işlenir | Tüketim miktarındaki sapmalar gözden kaçar |
| Binaların büyüklüğü ve kullanım amacı farklıdır | Ham tüketim değerleri yanıltıcıdır; adil kıyaslama yapılamaz |
| Teknik birimler faturaları görmez | Kaçak/arıza tespiti gecikir |
| Akıllı sayaç ve sensör altyapısı yüksek maliyetlidir | Gerçek zamanlı izleme çoğu kurum için erişilemezdir |
| Yapılan onarımlar kayıt altına alınmaz | Tasarruf ölçülemez, yönetime raporlanamaz |

---

## 4. Enerjiİz'in Sunduğu Çözümler

| Problem | Enerjiİz Çözümü |
|---------|-----------------|
| Dağınık veri | Tüm faturaların tek bir MS SQL veritabanında, sayaç (tesisat/abone no) bazında toplanması |
| Gözden kaçan sapmalar | Her yeni fatura için otomatik **hareketli ortalama sapması** ve **Z-Score** analizi |
| Adil olmayan karşılaştırma | m² bazlı normalizasyon ve kategori içi sıralama ile **1–100 verimlilik puanı** |
| Birimler arası kopukluk | Anomalilerin teknik kontrol sorumlusunun ekranına otomatik düşmesi |
| Donanım maliyeti | Yalnızca mevcut CSV/Excel fatura verisinin kullanılması |
| Ölçülemeyen tasarruf | Kapatılan anomaliler üzerinden müdahale öncesi/sonrası tüketim farkına dayalı **tasarruf ve ROI hesabı** |

---

## 5. Hedef Kurumlar

| Kurum Türü | Örnek Kullanım Senaryosu |
|------------|--------------------------|
| Devlet üniversiteleri | Fakülte, kütüphane, yemekhane ve idari binaların kıyaslanması (demo senaryosunun temeli) |
| Belediyeler | Hizmet binaları, kültür merkezleri ve spor tesislerinin su/elektrik takibi |
| Kamu hastaneleri | Ek hizmet binaları ve idari blokların izlenmesi (7/24 çalışan klinik alanlar ayrı kategori olarak ele alınmalıdır) |
| Bakanlık il müdürlükleri | İlçe hizmet binalarının karşılaştırılması |

---

## 6. Projenin Öne Çıkan Özellikleri

Aşağıdaki tablo, özelliklerin kapsamını ve güncel durumunu gösterir.

| Özellik | Açıklama | Sprint | Sorumlu | Durum |
|---------|----------|:------:|---------|:-----:|
| JWT giriş + RBAC | 3 rol ile ekran ve işlem bazlı yetkilendirme | 1 | Yağmur | 🟢 Tamamlandı |
| Bina/sayaç yönetimi | Bina ve sayaç (tesisat no) CRUD işlemleri | 1 | Yağmur | 🟢 Tamamlandı |
| Toplu CSV/Excel yükleme | `.csv` ve `.xlsx` dosyalarının satır bazlı doğrulama ile içe aktarılması | 1 | Yağmur, Kardelen | 🟢 Tamamlandı |
| Sayaç eşleştirme | Tesisat/abone numarası ile faturanın sayaca ve binaya otomatik bağlanması | 1 | Yağmur | 🟢 Tamamlandı |
| Manuel fatura formu | Tekil veya ara dönem faturaları için doğrulamalı web formu | 1 | Yağmur, Kardelen | 🟢 Tamamlandı |
| m² oranlı paylaştırma | Ortak sayaçtan beslenen blokların faturalarının alan oranında bölüştürülmesi | 2 | Kübra | 🟡 Planlandı `[AÇIK KARAR]` |
| Anomali tespit motoru | Hareketli ortalama sapması + Z-Score ile çift ölçütlü analiz | 2 | Kübra | 🟢 Tamamlandı |
| Bina kıyaslama puanı | Kategori içi yüzdelik sıralamaya dayalı 1–100 puan | 2 | Kübra | 🟢 Tamamlandı |
| Anomali kapatma | Teknik sorumlunun müdahale notu girerek uyarıyı kapatması | 2 | Yağmur, Kardelen | 🟢 Tamamlandı |
| Yönetici dashboard'u | KPI kartları, trend grafikleri, en verimsiz binalar | 2 | Kardelen, Yağmur | 🟢 Tamamlandı |
| Tasarruf / ROI raporu | Kapatılan anomalilerden kurtarılan TL'nin hesaplanması | 2 | Kübra, Ilgın | 🟢 Tamamlandı |
| Sentetik demo verisi | 12 aylık, kaçak senaryolu kampüs veri seti | 1 | Ilgın | 🟢 Tamamlandı |

> **Durum göstergeleri:** 🟡 Planlandı · 🔵 Geliştiriliyor · 🟢 Tamamlandı · ⚪ Kapsam dışı

---

## 7. Kullanılan Teknolojiler

### 7.1. Teknoloji Yığını

| Katman | Teknoloji | Projedeki Görevi |
|--------|-----------|------------------|
| **Backend** | Python 3.11+, FastAPI | Asenkron REST API; iş kurallarının (eşleştirme, anomali, puanlama, tasarruf) uygulandığı servis katmanı |
| **Veri doğrulama** | Pydantic v2 | İstek/yanıt şemaları; form ve dosya satırlarının tip, aralık ve zorunluluk kontrolleri |
| **Veritabanı** | Microsoft SQL Server | İlişkisel veri saklama, bütünlük kısıtları (PK, FK, UNIQUE, CHECK), analitik raporlama sorguları |
| **ORM / Sürücü** | SQLAlchemy 2.x + pyodbc | Python nesneleri ile tablolar arası eşleme; SQL enjeksiyonuna karşı parametreli sorgular |
| **Şema yönetimi** | `database/schema.sql` (DDL) | Tabloların SQL komutlarıyla oluşturulması; sürümlenmesi Git üzerinden yapılır |
| **Kimlik doğrulama** | JWT (JSON Web Token) | Durumsuz (stateless) oturum; belirteç içinde kullanıcı kimliği ve rolü |
| **Parola güvenliği** | bcrypt `[VARSAYIM]` | Parolaların tek yönlü özetlenerek (hash) saklanması |
| **Yetkilendirme** | Rol Tabanlı Erişim Kontrolü (RBAC) | FastAPI bağımlılıkları (dependencies) ile uç nokta bazlı rol denetimi |
| **Veri işleme** | Pandas, NumPy | Excel/CSV okuma, temizleme, hareketli ortalama, standart sapma, Z-Score ve sıralama hesapları |
| **Excel okuma** | openpyxl (`.xlsx`), xlrd (`.xls`) | Pandas'ın Excel okuma motorları |
| **Frontend** | HTML5, Tailwind CSS (CDN), Vanilla JavaScript | Derleme gerektirmeyen, mobil uyumlu (responsive) arayüz |
| **Grafikler** | Chart.js | Dashboard trend ve kıyaslama grafikleri |
| **API dokümantasyonu** | Swagger UI / OpenAPI | FastAPI tarafından otomatik üretilen etkileşimli API belgesi (`/docs`) |
| **Test** | pytest, httpx `[VARSAYIM]` | Birim ve entegrasyon testleri |
| **Versiyon kontrolü** | Git, GitHub | Dal stratejisi, Pull Request, Release ve Tag (`v0.1.0`, `v1.0.0`) |
| **Proje yönetimi** | Jira (`EIZ` Scrum panosu) | Sprint planlama, görev ve hata (bug) takibi |
| **Yapay zekâ iş akışı** | MCP, `AGENTS.md`, `skills/`, `.github/copilot-instructions.md` | Yapay zekâ kod asistanlarının GitHub'a bağlanması ve ekip standartlarına uyması (bkz. [Bölüm 23](#23-yapay-zekâ-destekli-geliştirme-mcp-agentsmd-ve-skills)) |

### 7.2. Teknoloji Seçim Gerekçeleri

- **FastAPI + Pydantic:** Yerleşik doğrulama ve otomatik Swagger belgesi, 7 günlük takvimde hem hız hem tutarlılık sağlar. Swagger, frontend hazır olmadan backend'in test edilmesine olanak verir.
- **MS SQL Server:** Kamu kurumlarında yaygın olarak lisanslı ve kurulu olması, mevcut BT altyapısıyla uyum sağlar. SQLAlchemy kullanıldığı için **PostgreSQL alternatif olarak** sınırlı değişiklikle desteklenebilir.
- **Tailwind CDN + Vanilla JS + Chart.js:** Node.js veya derleme (build) altyapısı gerektirmez; ekip üyelerinin kurulumla vakit kaybetmeden ekran geliştirmesini sağlar.

---

## 8. Sistem Mimarisi ve Klasör Yapısı

Enerjiİz, **katmanlı mimari (layered architecture)** ile tasarlanmıştır. Sunum, API, servis ve veri katmanları birbirinden ayrılarak test edilebilirlik ve paralel geliştirme hedeflenmiştir.

### 8.1. Genel Sistem Mimarisi

```mermaid
flowchart TB
    subgraph Istemci["İstemci Katmanı - frontend/"]
        WEB["Web Arayüzü<br/>HTML5 + Tailwind + Chart.js"]
        MOB["Tablet / Mobil Tarayıcı"]
    end

    subgraph API["API Katmanı - app/routers/"]
        AUTH["Kimlik Doğrulama<br/>JWT"]
        RBAC["Yetki Kontrolü<br/>RBAC"]
        ROUTERS["auth · buildings · invoices<br/>anomalies · kpi"]
    end

    subgraph Servis["Servis Katmanı - app/services/"]
        IMPORT["İçe Aktarma<br/>Pandas"]
        MATCH["Sayaç Eşleştirme"]
        ANOM["Anomali Motoru<br/>Hareketli Ort. + Z-Score"]
        BENCH["Kıyaslama Motoru<br/>1-100 Puan"]
        ROI["Tasarruf / ROI"]
    end

    subgraph Veri["Veri Katmanı"]
        ORM["SQLAlchemy"]
        DB[("SQLite (yerel)<br/>MS SQL Server (hedef)")]
    end

    WEB -- "HTTPS / JSON" --> AUTH
    MOB -- "HTTPS / JSON" --> AUTH
    AUTH --> RBAC --> ROUTERS
    ROUTERS --> IMPORT --> MATCH --> ANOM
    ROUTERS --> BENCH
    ROUTERS --> ROI
    MATCH --> ORM
    ANOM --> ORM
    BENCH --> ORM
    ROI --> ORM
    ORM --> DB
```

> Arayüz ve API aynı sunucudan (`http://127.0.0.1:8000`) yayınlanır. Arayüz ayrıca `5500` veya `3000` portundan da açılabilir; bu adresler için **CORS** izni tanımlıdır.

### 8.2. Proje Klasör Yapısı

```text
├── README.md                 # Ana proje dokümanı (bu dosya)
├── AGENTS.md                 # Ekip ve yapay zekâ asistanları için ortak kodlama kuralları
├── requirements.txt          # Uygulama bağımlılıkları (testler için requirements-dev.txt)
├── .env.example              # Ortam değişkenleri şablonu
├── Baslat-Windows.bat       # Çift tıkla çalıştır (Windows); macOS için Baslat-Mac.command
├── baslat.py                 # Başlatıcının kurulum ve açılış adımları
├── enerji.db                 # Yerel SQLite veritabanı (20 bina, 12 aylık veri)
├── app/
│   ├── main.py               # FastAPI başlangıç noktası; API'yi ve arayüzü yayınlar
│   ├── core/                 # Ayarlar, güvenlik, yetki, hata mesajları, API dokümantasyonu
│   ├── models/               # SQLAlchemy modelleri
│   ├── schemas/              # Pydantic doğrulama modelleri
│   ├── routers/              # API uçları (auth, users, buildings, meters, invoices, anomaly, kpi)
│   └── services/             # Anomali, kıyaslama, fatura yükleme ve KPI hesapları
├── frontend/                 # HTML ekranları
│   ├── css/app.css           # Ortak tasarım
│   └── js/                   # Ortak oturum, API ve menü kodu
├── database/schema.sql       # MS SQL Server şeması
├── data/seed.xlsx            # 12 aylık sentetik fatura veri seti
├── sql/                      # Analitik SQL sorguları
├── scripts/                  # Veritabanı kurulumu ve puan yenileme betikleri
├── skills/                   # Görev bazlı teknik sözleşmeler
├── docs/                     # Sunum, logolar ve Jira düzeltme listesi
└── tests/                    # pytest testleri
```

---

## 9. Veri Akışı ve İşleyiş Süreci

### 9.1. Uçtan Uca İşleyiş

1. **Tanımlama:** `ADMIN` binaları (alan, kullanıcı sayısı, kategori) ve sayaçları (tesisat/abone no, kaynak türü) tanımlar.
2. **Veri girişi:** Faturalar toplu Excel/CSV dosyası veya manuel form ile sisteme girilir.
3. **Doğrulama:** Her satır şema ve iş kuralı kontrollerinden geçer; hatalı satırlar raporlanır.
4. **Eşleştirme:** Abone numarası ile fatura ilgili sayaca, dolayısıyla binaya bağlanır.
5. **Anomali analizi:** Her yeni fatura aynı sayacın geçmiş dönemleriyle karşılaştırılır; gerekiyorsa `Anomalies` tablosunda `OPEN` durumunda kayıt açılır.
6. **Müdahale:** `ENGINEER` anomaliyi inceler, sahada müdahale eder, notunu girerek kaydı `CLOSED` durumuna getirir.
7. **Raporlama:** Kıyaslama puanları ve kurtarılan tutarlar `EXECUTIVE` dashboard'una yansır.

### 9.2. Fatura Veri Akış Diyagramı

```mermaid
sequenceDiagram
    autonumber
    actor A as ADMIN
    participant UI as Frontend
    participant API as FastAPI
    participant IMP as İçe Aktarma Servisi
    participant DB as MS SQL Server
    participant AN as Anomali Motoru
    actor T as ENGINEER

    A->>UI: Excel/CSV dosyasını seçer
    UI->>API: POST /api/v1/invoices/upload
    API->>IMP: Dosyayı ilet
    IMP->>IMP: Biçim ve sütun doğrulama
    IMP->>DB: subscriber_no ile Meters sorgula
    DB-->>IMP: Eşleşen sayaçlar
    IMP->>DB: Geçerli satırları kaydet (tek transaction)
    IMP->>AN: Yeni faturaları analiz et
    AN->>DB: Aynı sayacın son 6 dönemini oku
    AN->>DB: WARNING / CRITICAL kayıtlarını oluştur
    API-->>UI: Yükleme özeti ve hata raporu
    UI-->>A: Başarılı / hatalı satır sayısı
    T->>UI: Açık uyarıları görüntüler
    UI->>API: GET /api/v1/anomalies?status=OPEN
    T->>UI: Müdahale notu girip kapatır
    UI->>API: PATCH /api/v1/anomalies/{id}/resolve
```

---

## 10. Veritabanı Tasarımı

### 10.1. Tasarım İlkeleri

- **İlişkisel model:** Tüm varlıklar birincil anahtar (PK) ve yabancı anahtar (FK) kısıtlarıyla bağlanır.
- **Normalizasyon:** Şema **Üçüncü Normal Form (3NF)** hedeflenerek tasarlanmıştır. Bina bilgisi faturada tekrar edilmez; fatura sayaca, sayaç binaya bağlıdır. Böylece bir binanın alanı değiştiğinde tek bir satır güncellenir.
- **Türetilmiş alanlar:** `Buildings.efficiency_score` ve `Anomalies.saved_amount_tl` hesaplanan değerlerdir; performans ve raporlama kolaylığı için saklanır, kaynak veri her zaman `Invoices` tablosudur. Bu bilinçli bir denormalizasyondur ve değerler ilgili servis tarafından yeniden hesaplanabilir.
- **Bütünlük:** Aynı sayaç için aynı fatura döneminde mükerrer kayıt `UNIQUE (meter_id, billing_period)` kısıtıyla engellenir.
- **Türkçe karakter desteği:** Metin alanları `NVARCHAR` türündedir (SQLAlchemy'de `Unicode`).
- **Tablo ve kolon adları kesinleşmiştir** ve değiştirilmez. Aşağıdaki veri tipleri ve kısıtlar öneri niteliğindedir; kesin hâlleri ve Excel sütun eşlemesi `skills/db-sql-contract.md` dosyasında tutulur. Bir çelişki olursa sözleşme dosyası esas alınır.

### 10.2. Tablolar

#### `Users` — Kullanıcılar

| Alan | Tür | Kısıt | Açıklama |
|------|-----|-------|----------|
| `user_id` | INT IDENTITY | **PK** | Kullanıcı kimliği |
| `full_name` | NVARCHAR(150) | NOT NULL | Ad soyad |
| `email` | NVARCHAR(150) | UNIQUE, NOT NULL | Giriş e-postası |
| `password_hash` | NVARCHAR(255) | NOT NULL | bcrypt ile özetlenmiş parola |
| `role` | NVARCHAR(20) | CHECK | `ADMIN`, `ENGINEER`, `EXECUTIVE` |
| `created_at` | DATETIME2 | DEFAULT SYSDATETIME() | Oluşturulma zamanı |

#### `Buildings` — Binalar

| Alan | Tür | Kısıt | Açıklama |
|------|-----|-------|----------|
| `building_id` | INT IDENTITY | **PK** | Bina kimliği |
| `building_name` | NVARCHAR(150) | NOT NULL | Bina adı |
| `building_type` | NVARCHAR(20) | CHECK | `EGITIM`, `KUTUPHANE`, `YEMEKHANE`, `IDARI` |
| `area_sqm` | DECIMAL(10,2) | CHECK (> 0) | Kapalı alan (m²) |
| `occupant_count` | INT | CHECK (>= 0) | Ortalama kullanıcı/personel sayısı |
| `efficiency_score` | TINYINT | NULL, CHECK (1–100) | Son hesaplanan genel verimlilik puanı (türetilmiş) |

#### `Meters` — Sayaçlar / Abonelikler

| Alan | Tür | Kısıt | Açıklama |
|------|-----|-------|----------|
| `meter_id` | INT IDENTITY | **PK** | Sayaç kimliği |
| `building_id` | INT | **FK** → `Buildings` | Sayacın bağlı olduğu bina |
| `subscriber_no` | NVARCHAR(50) | NOT NULL | Tesisat / abone numarası (metin olarak saklanır; baştaki sıfırlar korunur) |
| `resource_type` | NVARCHAR(15) | CHECK | `ELECTRICITY` (kWh), `WATER` (m³), `GAS` (m³) |

> `UNIQUE (subscriber_no, resource_type)` kısıtı ile aynı abone numarasının aynı kaynak türünde iki kez tanımlanması engellenir.

#### `Invoices` — Faturalar

| Alan | Tür | Kısıt | Açıklama |
|------|-----|-------|----------|
| `invoice_id` | INT IDENTITY | **PK** | Fatura kimliği |
| `meter_id` | INT | **FK** → `Meters` | İlgili sayaç |
| `billing_period` | CHAR(7) | NOT NULL | Fatura dönemi (`YYYY-MM`) |
| `consumption_amount` | DECIMAL(14,3) | CHECK (>= 0) | Tüketim (sayacın biriminde) |
| `total_cost_tl` | DECIMAL(14,2) | CHECK (>= 0) | Toplam tutar (TL, vergiler dahil) |
| `entry_method` | NVARCHAR(10) | CHECK | `EXCEL`, `FORM` (CSV yüklemeleri `EXCEL` olarak işaretlenir) |
| `uploaded_by` | INT | **FK** → `Users` | Kaydı giren kullanıcı |
| `created_at` | DATETIME2 | DEFAULT SYSDATETIME() | Kayıt zamanı |

> `UNIQUE (meter_id, billing_period)` — aynı sayaca aynı ay ikinci fatura girilemez.

#### `Anomalies` — Anomali ve Müdahale Kayıtları

| Alan | Tür | Kısıt | Açıklama |
|------|-----|-------|----------|
| `anomaly_id` | INT IDENTITY | **PK** | Anomali kimliği |
| `invoice_id` | INT | **FK** → `Invoices`, UNIQUE | Tetikleyen fatura (bir faturada en fazla bir anomali kaydı) |
| `deviation_percentage` | DECIMAL(7,2) | NOT NULL | Hareketli ortalamaya göre yüzde sapma (işaretli: + artış, − düşüş) |
| `z_score` | DECIMAL(6,2) | NULL | Z-Score (standart sapma 0 ise NULL) |
| `severity` | NVARCHAR(10) | CHECK | `WARNING`, `CRITICAL` |
| `status` | NVARCHAR(10) | CHECK, DEFAULT `OPEN` | `OPEN`, `CLOSED` |
| `resolution_note` | NVARCHAR(1000) | NULL | Müdahale notu (ör. "Zemin kat tesisat kaçağı onarıldı") |
| `saved_amount_tl` | DECIMAL(14,2) | NULL | Hesaplanan tasarruf (bkz. [Bölüm 17](#17-roi-ve-kamu-tasarrufu-hesaplama-mekanizması)) |
| `resolved_by` | INT | **FK** → `Users`, NULL | Uyarıyı kapatan teknik sorumlu |
| `resolved_at` | DATETIME2 | NULL | Kapanış zamanı |

> Yalnızca `WARNING` ve `CRITICAL` sonuçlar kaydedilir; `Normal` sonuçlar için kayıt açılmaz. Anomalinin yönü (artış/düşüş) ayrı bir kolon gerektirmeden `deviation_percentage` alanının işaretinden okunur.

### 10.3. Örnek DDL (`database/schema.sql` için başlangıç)

> Aşağıdaki kod, `schema.sql` dosyasının hedeflenen biçimini göstermek için hazırlanmış bir **taslaktır.**

```sql
CREATE TABLE Buildings (
    building_id      INT IDENTITY(1,1) PRIMARY KEY,
    building_name    NVARCHAR(150) NOT NULL,
    building_type    NVARCHAR(20)  NOT NULL
        CHECK (building_type IN ('EGITIM','KUTUPHANE','YEMEKHANE','IDARI')),
    area_sqm         DECIMAL(10,2) NOT NULL CHECK (area_sqm > 0),
    occupant_count   INT NOT NULL DEFAULT 0 CHECK (occupant_count >= 0),
    efficiency_score TINYINT NULL CHECK (efficiency_score BETWEEN 1 AND 100)
);

CREATE TABLE Invoices (
    invoice_id         INT IDENTITY(1,1) PRIMARY KEY,
    meter_id           INT NOT NULL REFERENCES Meters(meter_id),
    billing_period     CHAR(7) NOT NULL,                -- 'YYYY-MM'
    consumption_amount DECIMAL(14,3) NOT NULL CHECK (consumption_amount >= 0),
    total_cost_tl      DECIMAL(14,2) NOT NULL CHECK (total_cost_tl >= 0),
    entry_method       NVARCHAR(10) NOT NULL CHECK (entry_method IN ('EXCEL','FORM')),
    uploaded_by        INT NOT NULL REFERENCES Users(user_id),
    created_at         DATETIME2 NOT NULL DEFAULT SYSDATETIME(),
    CONSTRAINT UQ_Invoice_Meter_Period UNIQUE (meter_id, billing_period)
);
```

> Tablolar FK bağımlılıkları nedeniyle şu sırayla oluşturulmalıdır: `Users` → `Buildings` → `Meters` → `Invoices` → `Anomalies`.

### 10.4. Varlık–İlişki (ER) Diyagramı

```mermaid
erDiagram
    BUILDINGS ||--o{ METERS : "sahiptir"
    METERS ||--o{ INVOICES : "faturalanır"
    INVOICES ||--o| ANOMALIES : "tetikler"
    USERS ||--o{ INVOICES : "yükler"
    USERS ||--o{ ANOMALIES : "kapatır"

    USERS {
        int user_id PK
        string full_name
        string email
        string password_hash
        string role
        datetime created_at
    }
    BUILDINGS {
        int building_id PK
        string building_name
        string building_type
        decimal area_sqm
        int occupant_count
        int efficiency_score
    }
    METERS {
        int meter_id PK
        int building_id FK
        string subscriber_no
        string resource_type
    }
    INVOICES {
        int invoice_id PK
        int meter_id FK
        string billing_period
        decimal consumption_amount
        decimal total_cost_tl
        string entry_method
        int uploaded_by FK
        datetime created_at
    }
    ANOMALIES {
        int anomaly_id PK
        int invoice_id FK
        decimal deviation_percentage
        decimal z_score
        string severity
        string status
        string resolution_note
        decimal saved_amount_tl
        int resolved_by FK
        datetime resolved_at
    }
```

---

## 11. Anomali Tespit Algoritması

### 11.1. Genel Yaklaşım

Her yeni fatura, aynı sayacın **önceki en fazla 6 fatura dönemi** ile karşılaştırılır. Karşılaştırmada iki **bağımsız** ölçüt kullanılır:

1. **Hareketli ortalamaya göre yüzde sapma ($D$)** — "Tüketim yakın geçmişin ortalamasından ne kadar uzaklaştı?" sorusunu **göreli büyüklük** olarak yanıtlar.
2. **Z-Score ($Z$)** — "Bu sapma, sayacın olağan dalgalanmasına göre ne kadar sıra dışı?" sorusunu **istatistiksel sıra dışılık** olarak yanıtlar.

> [!WARNING]
> **Yüzde sapma ile Z-Score aynı ölçüt değildir ve birbirine dönüştürülemez.** Aynı %20'lik artış, tüketimi çok istikrarlı bir binada yüksek bir Z-Score'a, mevsimsel olarak dalgalanan bir binada ise düşük bir Z-Score'a karşılık gelir. Bu nedenle iki ölçütün eşikleri **ayrı ayrı** tanımlanır ve sonuçlar "veya" (OR) mantığıyla birleştirilir: herhangi bir ölçüt eşiği aşarsa uyarı üretilir.

### 11.2. Ölçüt 1 — Hareketli Ortalama Sapması

Geçmiş $n$ dönemin ($3 \le n \le 6$) hareketli ortalaması:

$$
\mu = \frac{1}{n} \sum_{i=1}^{n} X_{t-i}
$$

Güncel dönemin yüzde sapması:

$$
D = \frac{X_t - \mu}{\mu} \times 100
$$

### 11.3. Ölçüt 2 — Z-Score

$$
Z = \frac{X - \mu}{\sigma}
$$

Burada:

- $X$: Güncel dönem tüketimi ($X_t$),
- $\mu$: Geçmiş $n$ dönemin tüketim ortalaması (güncel dönem **hariç**),
- $\sigma$: Aynı dönemlerin **örneklem standart sapması**:

$$
\sigma = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} \left( X_{t-i} - \mu \right)^2}
$$

İki ölçüt **aynı ortalamayı ($\mu$)** kullanır; farkları, sapmayı neye göre ölçtükleridir: $D$ ortalamaya, $Z$ ise standart sapmaya göre.

### 11.4. Seviye Eşikleri ve Karar Kuralı

| Seviye | Yüzde Sapma Koşulu | | Z-Score Koşulu | Renk |
|--------|-------------------|:--:|----------------|------|
| **Normal** | $\lvert D \rvert < 15$ | **ve** | $\lvert Z \rvert < 1{,}5$ | 🟢 Yeşil |
| **Dikkat** (`WARNING`) | $15 \le \lvert D \rvert < 25$ | **veya** | $1{,}5 \le \lvert Z \rvert < 2{,}0$ | 🟡 Sarı |
| **Kritik** (`CRITICAL`) | $\lvert D \rvert \ge 25$ | **veya** | $\lvert Z \rvert \ge 2{,}0$ | 🔴 Kırmızı |

Bu kural, her ölçütün kendi seviyesini bağımsız olarak belirleyip **daha yüksek olanın** seçilmesine eşdeğerdir:

$$
\text{Seviye}_{\text{nihai}} = \max\left( \text{Seviye}_{D},\ \text{Seviye}_{Z} \right)
$$

| | Z: Normal | Z: Dikkat | Z: Kritik |
|---|:---:|:---:|:---:|
| **D: Normal** | 🟢 Normal | 🟡 Dikkat | 🔴 Kritik |
| **D: Dikkat** | 🟡 Dikkat | 🟡 Dikkat | 🔴 Kritik |
| **D: Kritik** | 🔴 Kritik | 🔴 Kritik | 🔴 Kritik |

- **Yön:** $D > 0$ artışı (kaçak/israf şüphesi), $D < 0$ düşüşü (sayaç arızası, okuma hatası veya binanın kullanım dışı kalması şüphesi) gösterir. Her iki yön de uyarı üretir.
- **Eşiklerin niteliği `[VARSAYIM]`:** %15/%25 ve 1,5/2,0 eşikleri başlangıç değerleridir. 6 dönemlik küçük örneklemde Z-Score'un dağılımı normal dağılım varsayımından sapabileceği için Z eşikleri olasılık iddiası olarak değil, **önceliklendirme ölçütü** olarak yorumlanmalıdır. "Veya" kuralı hassas (yakalama oranı yüksek) ancak yanlış alarm üretmeye daha yatkındır. Sentetik ve gerçek veride yanlış alarm oranı yüksek çıkarsa Z eşikleri 2,0/3,0'a yükseltilebilir veya kural "ve" (AND) mantığına çevrilebilir.

### 11.5. Sınır Durumlar ve Veri Kalitesi

| Durum | Ele Alınış Biçimi |
|-------|-------------------|
| **Yetersiz geçmiş** ($n < 3$ dönem) | Analiz yapılmaz, kayıt açılmaz; arayüzde "yetersiz veri" bilgisi gösterilir. $3 \le n < 6$ ise mevcut dönemlerle hesaplanır |
| **Sıfır standart sapma** ($\sigma = 0$) | Z-Score tanımsızdır (`z_score = NULL`); karar yalnızca yüzde sapmaya göre verilir |
| **Çok küçük standart sapma** | Aşırı büyük Z değerlerini önlemek için $\sigma' = \max(\sigma,\ 0{,}05\,\mu)$ alt sınırı uygulanır `[VARSAYIM]` |
| **Sıfır ortalama** ($\mu = 0$) | Yüzde sapma tanımsızdır; anomali açılmaz, kullanım başlangıcı olarak değerlendirilir |
| **Eksik ay** | Eksik dönem atlanır; pencere mevcut son 6 faturadan oluşturulur |
| **Farklı fatura gün sayıları** | Dönemler `YYYY-MM` olarak tutulduğu için ay bazında karşılaştırma yapılır; 28 ile 31 günlük aylar arasındaki fark (~%10) bilinen bir sınırlılıktır |
| **Mükerrer fatura** | `UNIQUE (meter_id, billing_period)` kısıtıyla reddedilir |
| **Negatif değer** | Doğrulama aşamasında reddedilir |
| **Mevsimsellik** (özellikle doğalgaz) | İlk sürümde sınırlılık olarak kabul edilmiştir; kış başında doğalgaz faturaları yanlış alarm üretebilir. Geçen yılın aynı ayıyla karşılaştırma [gelecek özellik](#28-gelecekte-eklenebilecek-özellikler) olarak planlanmıştır |
| **Kapatılmış kaçak dönemleri** | `CLOSED` durumundaki anomali dönemleri, ortalamayı bozmaması için sonraki hesaplamalarda pencereden çıkarılır `[VARSAYIM]` |

### 11.6. Anomali Tespit İş Akışı

```mermaid
flowchart TD
    A["Yeni fatura kaydedildi"] --> B{"Aynı sayacın geçmiş<br/>dönem sayısı n ≥ 3?"}
    B -- Hayır --> C["Yetersiz veri<br/>kayıt açılmaz"]
    B -- Evet --> E["Son en fazla 6 dönem:<br/>μ ve σ hesapla"]
    E --> F{"μ = 0?"}
    F -- Evet --> G["Anomali açılmaz"]
    F -- Hayır --> H["Yüzde sapma D"]
    H --> I{"σ = 0?"}
    I -- Evet --> J["Z = NULL<br/>yalnızca D kullanılır"]
    I -- Hayır --> K["Z-Score hesapla"]
    J --> L["Seviye = max(D seviyesi, Z seviyesi)"]
    K --> L
    L --> N{"Normal mi?"}
    N -- Evet --> O["İşlem tamam"]
    N -- Hayır --> P["Anomalies kaydı<br/>severity: WARNING / CRITICAL<br/>status: OPEN"]
    P --> Q["ENGINEER ekranında<br/>uyarı listesine düşer"]
```

### 11.7. Referans Uygulama (Taslak — `app/services/anomaly.py`)

> Aşağıdaki kod algoritmanın mantığını göstermek için hazırlanmış bir **taslaktır**; depoda henüz mevcut değildir.

```python
from dataclasses import dataclass
from typing import Optional
import numpy as np

LEVELS = {"NORMAL": 0, "WARNING": 1, "CRITICAL": 2}

@dataclass
class AnomalyResult:
    level: str                    # NORMAL, WARNING, CRITICAL, INSUFFICIENT_DATA
    deviation_pct: Optional[float]
    z_score: Optional[float]

def level_from_deviation(d: float) -> str:
    d = abs(d)
    if d >= 25:
        return "CRITICAL"
    if d >= 15:
        return "WARNING"
    return "NORMAL"

def level_from_z(z: Optional[float]) -> str:
    if z is None:
        return "NORMAL"
    z = abs(z)
    if z >= 2.0:
        return "CRITICAL"
    if z >= 1.5:
        return "WARNING"
    return "NORMAL"

def detect(current: float, history: list[float],
           window: int = 6, min_periods: int = 3) -> AnomalyResult:
    h = np.array(history[-window:], dtype=float)
    if len(h) < min_periods:
        return AnomalyResult("INSUFFICIENT_DATA", None, None)

    mu = h.mean()
    if mu == 0:
        return AnomalyResult("NORMAL", None, None)

    deviation = (current - mu) / mu * 100
    sigma = h.std(ddof=1)
    z = None
    if sigma > 0:
        sigma = max(sigma, 0.05 * mu)            # alt sınır [VARSAYIM]
        z = (current - mu) / sigma

    level = max(level_from_deviation(deviation), level_from_z(z), key=LEVELS.get)
    return AnomalyResult(level, round(deviation, 2),
                         None if z is None else round(z, 2))
```

**Elle doğrulama örneği:** Geçmiş 6 ay su tüketimi 100, 102, 98, 101, 99, 100 m³; güncel ay 160 m³.
$\mu = 100$, $\sigma \approx 1{,}41$ → alt sınır nedeniyle $\sigma' = 5$; $D = +60$, $Z = 12$ → her iki ölçüt de **Kritik.**

---

## 12. Bina Kıyaslama ve Verimlilik Puanlama Algoritması

### 12.1. Temel İlke: Kaynaklar Birbirine Toplanmaz

Elektrik (kWh), su (m³) ve doğalgaz (m³) **farklı fiziksel büyüklüklerdir.** Ham değerlerin toplanması anlamsız ve yanıltıcı bir skor üretir. Bu nedenle:

1. Her kaynak türü **kendi biriminde** ayrı ayrı normalize edilir ve puanlanır.
2. Genel puan, ham tüketimlerin değil **birimsiz kaynak puanlarının** ağırlıklı ortalamasıdır.

### 12.2. Metrikler

| Metrik | Elektrik | Su | Doğalgaz |
|--------|----------|----|----------|
| **Alan başına yoğunluk** (puanlamada kullanılır) | kWh / m² · yıl | m³ / m² · yıl | m³ / m² · yıl |
| **Kişi başına tüketim** (tamamlayıcı gösterge) | kWh / kişi · yıl | m³ / kişi · yıl | m³ / kişi · yıl |

Son 12 ayın tüketimi üzerinden:

$$
I_{b,k} = \frac{\sum_{m=1}^{12} X_{b,k,m}}{A_b}
\qquad
P_{b,k} = \frac{\sum_{m=1}^{12} X_{b,k,m}}{N_b}
$$

- $X_{b,k,m}$: $b$ binasının $k$ kaynağındaki $m$. ay tüketimi,
- $A_b$: Kapalı alan (`area_sqm`), $N_b$: Kullanıcı sayısı (`occupant_count`, $N_b > 0$ ise hesaplanır).

> **Not:** Literatürde EUI (Energy Use Intensity) terimi çoğunlukla tüm enerji türlerinin ortak birime (kWh) çevrilmiş toplamı için kullanılır. Enerjiİz'de karışıklığı önlemek için yoğunluk **kaynak bazında** hesaplanır.

12 aydan az, 3 aydan fazla verisi olan binalar için yıllıklandırma yapılır ($\text{aylık ortalama} \times 12$). 3 aydan az verisi olan bina puanlanmaz.

### 12.3. Kategori Bazlı Kıyaslama

Bir yemekhane ile bir kütüphanenin m² başına tüketimi doğal olarak farklıdır. Bu nedenle binalar yalnızca **aynı kategorideki** binalarla kıyaslanır: `EGITIM`, `KUTUPHANE`, `YEMEKHANE`, `IDARI`.

### 12.4. 1–100 Puan Hesabı (Yüzdelik Sıralama)

Aynı kategoride ve aynı kaynak için $N$ bina olsun. Binalar yoğunluğa göre **küçükten büyüğe** sıralanır; $r_b$, $b$ binasının sırasıdır ($r = 1$ en düşük tüketim, yani en verimli). Kaynak puanı:

$$
S_{b,k} = 1 + 99 \times \frac{N - r_b}{N - 1}
$$

- En verimli bina **100**, en verimsiz bina **1** puan alır.
- Eşit yoğunluktaki binalara ortalama sıra verilir.
- **$N < 3$** olan kategorilerde kategori içi puan hesaplanmaz; bu durum arayüzde belirtilir `[VARSAYIM]`.

### 12.5. Genel Verimlilik Puanı (`Buildings.efficiency_score`)

$$
S_b = \operatorname{round}\left( \frac{\sum_{k \in K_b} w_k \, S_{b,k}}{\sum_{k \in K_b} w_k} \right)
$$

- $K_b$: Binanın sayacı bulunan ve puanlanabilen kaynak türleri (doğalgazı olmayan bina yalnızca elektrik ve sudan puanlanır),
- $w_k$: Kaynak ağırlığı. Varsayılan olarak kurumun son 12 aylık **toplam fatura tutarındaki kaynak payı** kullanılır `[VARSAYIM]`. TL yalnızca ağırlık olarak kullanılır; farklı birimdeki tüketimler hiçbir aşamada toplanmaz.

### 12.6. Örnek

`EGITIM` kategorisinde 5 bina, elektrik yoğunlukları (kWh/m²·yıl): 48, 62, 55, 90, 71.

| Bina | Yoğunluk | Sıra $r$ | Puan $S = 1 + 99 \cdot \frac{5-r}{4}$ |
|------|:--------:|:--------:|:-------------------------------------:|
| B1 | 48 | 1 | 100,0 |
| B3 | 55 | 2 | 75,3 |
| B2 | 62 | 3 | 50,5 |
| B5 | 71 | 4 | 25,8 |
| B4 | 90 | 5 | 1,0 |

> Değerler yalnızca hesaplamayı göstermek için kurgulanmıştır.

### 12.7. Referans Uygulama (Taslak)

```python
import pandas as pd

def kaynak_puanlari(df: pd.DataFrame) -> pd.DataFrame:
    """df sütunları: building_id, building_type, resource_type, yillik_tuketim, area_sqm"""
    df = df.copy()
    df["yogunluk"] = df["yillik_tuketim"] / df["area_sqm"]
    grup = df.groupby(["building_type", "resource_type"])["yogunluk"]
    df["sira"] = grup.rank(method="average")
    df["N"] = grup.transform("count")
    df["puan"] = 1 + 99 * (df["N"] - df["sira"]) / (df["N"] - 1)
    df.loc[df["N"] < 3, "puan"] = None          # grup çok küçükse puan verilmez
    return df
```

---

## 13. Ortak Sayaç Paylaştırma Kuralı

Tek bir ana sayaçtan beslenen bitişik bloklar (örneğin A ve B Blok) için tüketim ve tutar, binaların kapalı alan oranına göre bölüştürülür:

$$
X_b = X_{\text{sayaç}} \times \frac{A_b}{\sum_{j \in B} A_j}
$$

Aynı oran fatura tutarına da uygulanır.

- **Anomali analizi sayaç düzeyinde** (paylaştırma öncesi) yapılır; böylece ortak sayaçtaki bir kaçak tek uyarı olarak açılır.
- **Kıyaslama analizi bina düzeyinde** (paylaştırma sonrası) yapılır.

> [!NOTE]
> **Kesinleşmiş 5 tablolu şemada uygulama biçimi `[AÇIK KARAR]`:** `Meters.building_id` bir sayacı **tek bir binaya** bağlar; bir sayacın birden fazla binayı beslediği bilgisi tablolarda tutulmaz. Şema değiştirilmeden şu yol izlenir:
> - Ortak sayaç, ana binaya (ör. A Blok) bağlanır.
> - Hangi blokların bu sayacı paylaştığı, `app/services/` içindeki paylaştırma fonksiyonunda **yapılandırma olarak** tanımlanır ve `skills/db-sql-contract.md` dosyasında belgelenir.
> - Paylaştırılmış değerler veritabanına yazılmaz; kıyaslama ve dashboard hesaplanırken servis katmanında üretilir.
>
> 7 günlük kapsamda paylaştırma yalnızca demo verisindeki tek ortak sayaç (A–B Blok) için gösterilecektir. Alan oranlı paylaştırma, blokların kullanım yoğunluğunun benzer olduğunu varsayar. Bu nedenle bu binaların puanları arayüzde "paylaştırılmış veri" etiketiyle gösterilmelidir. Kalıcı çözüm olarak bir ara tablo (junction table) [gelecek özellikler](#28-gelecekte-eklenebilecek-özellikler) arasında yer alır.

---

## 14. Kullanıcı Rolleri ve Yetkilendirme (RBAC)

### 14.1. Roller

| Rol | Sistem Kodu | Kurumdaki Karşılığı | Temel Sorumluluk |
|-----|-------------|---------------------|------------------|
| **Sistem / Veri Yöneticisi** | `ADMIN` | İdari ve Mali İşler / Tahakkuk Sorumlusu | Bina ve sayaç tanımı, toplu Excel/CSV yükleme, manuel fatura girişi, kullanıcı yönetimi |
| **Teknik Kontrol Sorumlusu** | `ENGINEER` | Yapı İşleri ve Teknik Daire Mühendisi | Anomali uyarılarını mobil cihazdan veya bilgisayardan inceleme, sahada müdahale, müdahale notu girerek uyarıyı kapatma |
| **Üst Yönetim** | `EXECUTIVE` | Rektör Yardımcısı, Genel Sekreter veya Belediye Başkan Yardımcısı | Veri girişi yapmaz; verimlilik puanlarını, en çok israf eden binaları ve kurtarılan toplam tasarrufu izler (salt okunur) |

Rol bilgisi JWT içinde taşınır, ancak **her istekte sunucu tarafında yeniden doğrulanır.** Arayüzde bir düğmenin gizlenmesi tek başına güvenlik önlemi sayılmaz.

### 14.2. Yetki Matrisi

| İşlem / Ekran | `ADMIN` | `ENGINEER` | `EXECUTIVE` |
|---------------|:-------:|:----------:|:-----------:|
| Giriş ve profil | ✅ | ✅ | ✅ |
| Kullanıcı oluşturma / rol atama | ✅ | ❌ | ❌ |
| Bina ve sayaç tanımlama | ✅ | 👁️ | 👁️ |
| Toplu Excel/CSV yükleme | ✅ | ❌ | ❌ |
| Manuel fatura girişi | ✅ | ❌ | ❌ |
| Faturaları görüntüleme | ✅ | ✅ | 👁️ (özet) |
| Anomali listesi ve detayı | ✅ (👁️) | ✅ | 👁️ (özet) |
| Anomaliyi kapatma (müdahale notu) | ❌ | ✅ | ❌ |
| Kıyaslama puanları | ✅ | ✅ | ✅ |
| Dashboard ve tasarruf raporu | ✅ | 👁️ | ✅ |

> ✅ Tam yetki · 👁️ Yalnızca görüntüleme · ❌ Erişim yok

> Anomali kapatma yetkisinin yalnızca `ENGINEER` rolünde olması, "veriyi giren kişi ile uyarıyı kapatan kişinin farklı olması" (görevler ayrılığı) ilkesine dayanır `[VARSAYIM]`.

### 14.3. Rol ve Yetki Diyagramı

```mermaid
flowchart LR
    ADMIN(["ADMIN<br/>Sistem / Veri Yöneticisi"])
    ENG(["ENGINEER<br/>Teknik Kontrol Sorumlusu"])
    EXEC(["EXECUTIVE<br/>Üst Yönetim"])

    subgraph Veri["Veri Yönetimi"]
        U1["Kullanıcı yönetimi"]
        U2["Bina / sayaç tanımı"]
        U3["Excel/CSV yükleme"]
        U4["Manuel fatura formu"]
    end

    subgraph Operasyon["Operasyon"]
        O1["Anomali inceleme"]
        O2["Müdahale notu ve kapatma"]
    end

    subgraph Rapor["Raporlama"]
        R1["Dashboard ve KPI"]
        R2["Kıyaslama puanları"]
        R3["Tasarruf raporu"]
    end

    ADMIN --> U1 & U2 & U3 & U4
    ADMIN --> R1 & R2 & R3
    ENG --> O1 & O2
    ENG --> R2
    EXEC --> R1 & R2 & R3
```

### 14.4. Uygulama Taslağı (ortak bağımlılık dosyası, ör. `app/routers/deps.py` `[VARSAYIM]`)

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jwt

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db=Depends(get_db)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    except jwt.PyJWTError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Geçersiz veya süresi dolmuş oturum")
    return db.get(User, int(payload["sub"]))

def require_role(*roles: str):
    def checker(user=Depends(get_current_user)):
        if user.role not in roles:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "Bu işlem için yetkiniz yok")
        return user
    return checker

# Kullanım:
# @router.post("/invoices/upload")
# def upload(file: UploadFile, user=Depends(require_role("ADMIN"))): ...
```

---

## 15. Ekranlar ve Dashboard Özellikleri

| Ekran | Dosya | Rol | İçerik |
|-------|-------|-----|--------|
| Giriş | `frontend/index.html` | Herkes | E-posta ve parola ile giriş, role göre yönlendirme |
| Genel bakış | `frontend/dashboard.html` | Tümü | Göstergeler ve grafikler; üst bölüm role göre değişir |
| Yönetici raporu | `frontend/report.html` | Tümü | Yazdırılabilir A4 özet, PDF olarak kaydedilir |
| Anomaliler | `frontend/anomaly-list.html` | Tümü (kapatma: ENGINEER) | Filtreli uyarı listesi, tüketim geçmişi grafiği, müdahale notu ile kapatma |
| Binalar ve sayaçlar | `frontend/buildings.html` | Tümü (düzenleme: ADMIN) | Bina ve sayaç listesi, ekleme ve düzenleme formları |
| Faturalar | `frontend/invoices.html` | ADMIN, ENGINEER | Bina, kaynak ve döneme göre fatura listesi |
| Toplu fatura yükleme | `frontend/upload.html` | ADMIN | Dosya seçimi, şablon indirme, satır bazlı yükleme raporu |
| Fatura girişi | `frontend/manual-entry.html` | ADMIN | Tekil fatura formu, kaydetmeden önce anomali ön kontrolü |
| Kullanıcılar | `frontend/users.html` | ADMIN | Kullanıcı listesi ve ekleme |

### 15.1. Genel Bakış Bileşenleri

| Bileşen | İçerik | Gösterim |
|---------|--------|----------|
| Role özel bölüm | ADMIN: eksik faturalar · ENGINEER: bekleyen uyarılar · EXECUTIVE: en düşük puanlı 5 bina | Kart |
| Göstergeler | Toplam gider, birim alan gideri (TL/m²), açık uyarı sayısı, sağlanan tasarruf | Sayısal kart |
| Aylık gider / tüketim | Tüm kaynaklarda TL; tek kaynak seçilince o kaynağın tüketimi **kendi biriminde** | Sütun grafik |
| Kaynak dağılımı | Giderin elektrik, doğalgaz ve suya dağılımı | Oran çubuğu |
| Bina verimlilik puanları | 1–100 puan ve kategori içi sıra | Tablo |
| Akıllı özet | Dönemin giderini, uyarılarını ve en büyük tasarruf fırsatını hazır kurallarla yazan cümleler | Metin |
| Tasarruf simülasyonu | Düşük puanlı binalar kategori ortalamasına yaklaşırsa oluşacak yıllık tahmini tasarruf | Kaydırma çubuğu |
| Aylık sapma | Her binanın kendi ortalamasından farkı (EXECUTIVE görmez) | Isı haritası |

### 15.2. Teknik Kontrol Ekranı

- Seviyeler renk ve metinle birlikte gösterilir (Kritik, Dikkat).
- Detayda bina, sayaç, dönem, yüzde sapma, Z-Score ve son 12 dönemin tüketim grafiği bulunur.
- Uyarı, müdahale notu girilerek kapatılır ve durumu `CLOSED` olur.

---

## 16. CSV/Excel Veri Yükleme ve Doğrulama Süreci

### 16.1. Excel Sütun Sözleşmesi

Dosyanın ilk satırında aşağıdaki başlıklar bulunur. Türkçe başlıklar da kabul edilir.

| Sütun | Türkçe karşılığı | Zorunlu | Örnek | Veritabanı Karşılığı |
|-------|------------------|:-------:|-------|----------------------|
| `subscriber_no` | `abone_no` | ✅ | `ELK-101` | `Meters.subscriber_no` (eşleştirme anahtarı) |
| `resource_type` | `kaynak_turu` | ✅ | `ELECTRICITY` | `Meters.resource_type` |
| `billing_period` | `donem` | ✅ | `2026-11` | `Invoices.billing_period` |
| `consumption_amount` | `tuketim` | ✅ | `12450,5` | `Invoices.consumption_amount` |
| `total_cost_tl` | `tutar_tl` | ✅ | `48230,75` | `Invoices.total_cost_tl` |

```csv
subscriber_no;resource_type;billing_period;consumption_amount;total_cost_tl
ELK-101;ELECTRICITY;2026-12;12450,5;48230,75
SU-101;WATER;2026-12;315;9450,00
```

> Örnek değerler kurgusaldır.

### 16.2. Doğrulama Kuralları

| Aşama | Kontrol | Hata Durumunda |
|-------|---------|----------------|
| **Dosya** | Uzantı (`.csv`, `.xlsx`), 5 MB boyut sınırı, boş dosya | Dosya tümüyle reddedilir |
| **Şema** | Zorunlu sütunların varlığı | Dosya tümüyle reddedilir |
| **Tip** | Sayısal alanlar, `YYYY-MM` biçimi, Türkçe ondalık ayırıcı (`,`) dönüşümü | Satır reddedilir |
| **Aralık** | Tüketim ve tutar ≥ 0, dönem gelecekte olamaz | Satır reddedilir |
| **Eşleştirme** | `abone_no` + `kaynak_turu` sistemde tanımlı mı | Satır "eşleşmeyen sayaç" olarak raporlanır |
| **Tekillik** | Aynı sayaç + dönem veritabanında veya dosyada tekrar ediyor mu | Satır "mükerrer" olarak raporlanır |
| **Makullük** | Birim fiyat ($\text{tutar} / \text{tüketim}$) beklenen aralığın dışında mı | Satır kaydedilir, **uyarı** verilir |

### 16.3. İşlem Kuralları

- `abone_no` sütunu **metin olarak** okunur (`dtype={"abone_no": str}`); aksi hâlde Excel baştaki sıfırları siler.
- Geçerli satırlar **tek bir veritabanı işlemi (transaction)** içinde kaydedilir; beklenmeyen hata durumunda tüm parti geri alınır (rollback).
- Kullanıcı, hatalı satırların Excel satır numarası ve nedeniyle listelendiği bir **yükleme raporu** alır.
- Kayıt sonrası anomali analizi, partideki her fatura için **dönem sırasına göre** çalıştırılır (geçmiş aylar önce kaydedilmelidir).

```mermaid
flowchart LR
    A["Dosya yükle"] --> B{"Dosya ve sütunlar<br/>geçerli mi?"}
    B -- Hayır --> X["Dosyayı reddet"]
    B -- Evet --> C["Satır bazlı tip<br/>ve aralık kontrolü"]
    C --> D["abone_no ile<br/>sayaç eşleştirme"]
    D --> E["Mükerrer kontrolü"]
    E --> F["Geçerli satırları<br/>tek transaction ile kaydet"]
    F --> G["Anomali analizini tetikle"]
    G --> H["Yükleme raporu"]
    C -. hatalı .-> H
    D -. eşleşmeyen .-> H
    E -. mükerrer .-> H
```

---

## 17. ROI ve Kamu Tasarrufu Hesaplama Mekanizması

### 17.1. Anomali Bazlı Tasarruf (`Anomalies.saved_amount_tl`)

Bir anomali `CLOSED` durumuna getirildiğinde tasarruf, **anomali dönemindeki fazla tüketimin**, sorun erken fark edilmeseydi süreceği varsayılan ay sayısı kadar devam etmesinin önlenmesi olarak hesaplanır:

$$
\Delta X = X_{\text{anomali}} - \mu
$$

$$
T_{TL} = \Delta X \times \overline{P} \times M
$$

- $X_{\text{anomali}}$: Uyarıyı tetikleyen dönemin tüketimi,
- $\mu$: Anomali öncesi hareketli ortalama (normal tüketim düzeyi),
- $\overline{P}$: Anomali faturasının birim fiyatı ($\text{total\_cost\_tl} / \text{consumption\_amount}$),
- $M$: Önlenen ay sayısı. Proje senaryosundaki "3 ay yerine 1 ayda fark edilme" varsayımıyla tutarlı olarak **$M = 2$ ay** esas alınır.

Yalnızca artış yönlü ($\Delta X > 0$) anomaliler için tasarruf hesaplanır. Müdahaleden sonraki ilk fatura girildiğinde tüketimin normal düzeye dönüp dönmediği kontrol edilir.

---

### 17.2. Yatırım Getirisi (ROI) ve Geri Ödeme Süresi Formülü

$$
ROI = \frac{\sum T_{TL} - C}{C} \times 100
\qquad
\text{Geri Ödeme Süresi (Ay)} = \frac{C}{\text{Aylık Ortalama Tasarruf}}
$$

- $\sum T_{TL}$: Yıllık toplam tasarruf tutarı (erken kaçak önleme + verimsiz bina iyileştirmesi),
- $C$: Sistemin kurulum, geliştirme ve işletme maliyetlerinin toplamı.

---

### 17.3. Kurulum ve İşletme Maliyet Tablosu ($C$)

| Maliyet Kalemi | Tutar / Efor | Açıklama |
| :--- | :--- | :--- |
| **Donanım ve Akıllı Sayaç Yatırımı** | **0 TL** | Ek sensör veya IoT cihazı gerekmez; dağıtım şirketlerinin mevcut fatura dökümleri kullanılır. |
| **Yazılım Lisans Maliyeti** | **0 TL** | Python, FastAPI, SQLAlchemy, Chart.js ve SQL Server Express / SQLite açık kaynak ve ücretsizdir. |
| **Geliştirme ve Kurulum Eforu** | **140 adam-saat** (~70.000 TL eşdeğeri) | 4 kişilik ekip × 7 gün × günlük ortalama 5 saat (örnek kamu BT iç kaynak birim maliyeti: 500 TL/saat). |
| **Yıllık Bakım ve Operasyon** | **0 TL (Ek Gider Yok)** | Kurumun mevcut sunucu altyapısı ve BT/teknik personeli ile yürütülür. |
| **Toplam Başlangıç Yatırımı ($C$)** | **70.000 TL** *(Donanım/Lisans: 0 TL)* | Kurum içi geliştirme tamamlandığında nakit dış alım maliyeti **0 TL**'dir. |

---

### 17.4. Kesinleştirilmiş Maliyet–Kazanç (ROI) Analiz Tablosu

> Depodaki güncel demo veritabanı 20 bina ve 675 fatura içerir (toplam gider 14,37 milyon TL). Aşağıdaki hesaplar 5 binalık ilk pilot set ve 18 milyon TL'lik senaryo üzerinden yapılmıştır.

Aşağıdaki tabloda hem **`EnerjiIzDB` Kampüs Pilot Veri Seti** (5 İİBF binası, 13.700 m² toplam kapalı alan, 180 fatura kaydı, **7.416.279,33 TL** toplam enerji gideri) hem de **20 Binalık Ölçeklenmiş Kamu Kampüsü Senaryosu** (**18.000.000 TL** yıllık enerji gideri) için kesinleştirilmiş maliyet–kazanç hesapları yer almaktadır:

| Değerlendirme Kriteri | Mevcut Durum (Manuel Süreç) | Enerjiİz Uygulaması Sonrası | Pilot Kampüs (5 Bina / 7,42M TL) | Ölçekli Kampüs (20 Bina / 18M TL) |
| :--- | :--- | :--- | :--- | :--- |
| **Donanım & Lisans Gideri** | Ticari enerji yazılımları için yüksek yıllık lisans ve sayaç maliyeti | Açık kaynak mimari; mevcut fatura verisi ile **0 TL** donanım/lisans | **0 TL** | **0 TL** |
| **Fatura Kontrol Süresi** | 180 faturanın manuel Excel kontrolü (**~12 saat/ay**) | Toplu Excel yükleme ve otomatik mükerrer (`409`) kontrolü (**< 1 dk**) | **%98 Zaman Tasarrufu** (~140 saat/yıl) | **%98 Zaman Tasarrufu** (~560 saat/yıl) |
| **Kaçakların Erken Tespiti** | Yüksek faturanın 3 ay sonra fark edilmesi (reaktif yaklaşım) | Z-Score + hareketli ortalama ile 1. ayda tespit ($M = 2$ ay önleme) | **110.000 – 180.000 TL / yıl** | **250.000 – 400.000 TL / yıl** |
| **Kıyaslama ile Verimlilik** | Toplam tutara göre yanıltıcı değerlendirme | m² normalizasyonu + 1–100 skoru ile en verimsiz binalarda **%8–12** tasarruf | **593.300 – 889.950 TL / yıl** | **1.440.000 – 2.160.000 TL / yıl** |
| **Toplam Yıllık Brüt Kazanç** | Kayıp ve israf ölçülemiyor | Erken müdahale + operasyonel verimlilik toplamı | **703.300 – 1.069.950 TL / yıl** | **1.690.000 – 2.560.000 TL / yıl** |
| **Net ROI (1. Yıl)** | — | $C = 70.000\text{ TL}$ iç kaynak efor maliyetine göre getiri oranı | **%905 – %1.428** | **%2.314 – %3.557** |
| **Geri Ödeme Süresi** | — | Aylık ortalama tasarrufla yatırımın kendini amorti etme süresi | **~1,1 – 1,2 Ay** | **~0,3 – 0,5 Ay (< 2 Hafta)** |

---

## 18. Güvenlik ve Veri Gizliliği

### 18.1. Kimlik Doğrulama

| Önlem | Uygulama |
|-------|----------|
| Parola saklama | bcrypt ile tek yönlü özet; düz metin parola hiçbir yerde tutulmaz |
| JWT | Kısa ömürlü erişim belirteci (ör. 60 dk `[VARSAYIM]`), HS256 imza; `SECRET_KEY` yalnızca `.env` içinde |
| Oturum sonu | Belirteç süresi dolunca kullanıcı giriş ekranına yönlendirilir |
| Kaba kuvvet | Başarısız giriş denemelerinin sınırlandırılması önerilir `[VARSAYIM]` |

### 18.2. Uygulama Güvenliği

- **Yetkilendirme:** Her uç noktada rol kontrolü sunucu tarafında yapılır (`require_role`).
- **SQL enjeksiyonu:** SQLAlchemy parametreli sorgular; rapor sorgularında da parametre bağlama (`text(...)` + `:param`).
- **Girdi doğrulama:** Tüm istekler Pydantic v2 şemalarından geçer.
- **Dosya yükleme:** Uzantı ve boyut kontrolü; dosyalar sunucuda çalıştırılabilir bir dizine kaydedilmez, bellekte işlenir.
- **CORS:** Yalnızca tanımlı frontend adresine izin verilir; `allow_origins=["*"]` üretimde kullanılmaz.
- **Gizli bilgiler:** `.env` dosyası `.gitignore` kapsamındadır; depoda yalnızca `.env.example` bulunur. Yapay zekâ asistanlarına verilen GitHub erişim belirteçleri (PAT) de aynı kurala tabidir.
- **İletişim:** Üretim ortamında yalnızca HTTPS.

### 18.3. Kişisel Verilerin Korunması (KVKK)

- Fatura verileri büyük ölçüde **kurumsal veridir**; ancak kullanıcı hesapları (ad, e-posta) **6698 sayılı Kişisel Verilerin Korunması Kanunu** kapsamında kişisel veri niteliğindedir.
- Yalnızca görev için gerekli kişisel veriler toplanır (veri minimizasyonu).
- Demo veri seti gerçek kurum veya kişi bilgisi içermez.
- Gerçek kurumda kullanım öncesinde saklama süreleri ve aydınlatma metni kurumun KVKK birimiyle belirlenmelidir `[AÇIK KARAR]`.

---

## 19. Sentetik Veri Seti ve Demo Senaryosu

### 19.1. Veri Seti (`database/seed.xlsx`) — Sorumlu: Ilgın

| Parametre | Planlanan Değer |
|-----------|-----------------|
| Kurum | 1 kurgusal devlet üniversitesi kampüsü |
| Binalar | 20 bina; `EGITIM`, `KUTUPHANE`, `YEMEKHANE`, `IDARI` kategorilerinde, her kategoride en az 3 bina |
| Sayaçlar | Her binada elektrik ve su; ısıtılan binalarda doğalgaz; 1 ortak sayaç (A–B Blok) |
| Dönem | 12 ay (Aralık 2025 – Kasım 2026) |
| Üretim yöntemi | `tüketim = alan × kategori taban yoğunluğu × mevsim katsayısı × (1 + rastgele ±%6)` — sabit tohum (`seed=42`) ile tekrarlanabilir |
| Ayrı demo dosyası | `demo_aralik.xlsx`: Aralık 2026 faturaları, enjekte edilmiş sorunlarla |

**Enjekte edilecek senaryolar (demo dosyası):**

| Senaryo | Bina / Sayaç | Beklenen Sonuç |
|---------|--------------|----------------|
| Gizli su kaçağı | Merkez Kütüphane — su +%60 | 🔴 `CRITICAL` |
| Mesai dışı açık iklimlendirme | Yemekhane — elektrik +%18 | 🟡 `WARNING` |
| Arızalı sayaç | Bir idari bina — su −%70 | 🔴 `CRITICAL` (düşüş yönlü) |
| Mükerrer satır | Herhangi bir sayaç | Yükleme raporunda "mükerrer" |
| Hatalı abone no | Tanımsız numara | Yükleme raporunda "eşleşmeyen sayaç" |

### 19.2. Final Sunumu Demo Akışı

| Adım | Rol | Eylem | Beklenen Sonuç |
|------|-----|-------|----------------|
| 1 | `EXECUTIVE` | Dashboard'u açar | 12 aylık geçmişe göre verimlilik puanları ve trendler görünür |
| 2 | `ADMIN` | `demo_aralik.xlsx` dosyasını hocanın önünde yükler | Yükleme raporu: mükerrer ve eşleşmeyen satırlar listelenir |
| 3 | Sistem | Anomali analizi | Kütüphane suyu 🔴, Yemekhane elektriği 🟡, arızalı sayaç 🔴 |
| 4 | `ENGINEER` | Telefondan kritik uyarıyı açar | Sapma %, Z-Score ve 12 aylık grafik görünür |
| 5 | `ENGINEER` | "Zemin kat tesisat kaçağı onarıldı" notuyla kapatır | Durum `CLOSED`, `saved_amount_tl` hesaplanır |
| 6 | `EXECUTIVE` | Dashboard'u yeniler | Kurtarılan bütçe KPI kartında artmış olarak görünür |

Demo dosyası `data/demo_aralik.xlsx` depodadır. Provadan sonra Aralık verisini geri almak için (Aralık 2026 faturalarının **tamamını** siler):

```bash
python -m scripts.demo_december reset
```

> Canlı demo aksarsa diye akışın ekran kaydı da hazırlanmalıdır.

---

## 20. Ekip Yapısı ve Klasör Sahipliği

| Ekip Üyesi | Rol | Sorumluluk Alanları | Klasör Sahipliği |
|------------|-----|---------------------|------------------|
| **Kübra** | Tech Lead & Analiz | Jira panosunun kurulumu ve yönetici yetkileri (`EIZ`), GitHub repo/PR onayları ve sürüm etiketleme (`v0.1.0`, `v1.0.0`), MCP kurulumu, `AGENTS.md` ve `skills/` yönetimi, MS SQL tablo tasarımı, anomali ve kıyaslama algoritmaları | `app/services/`, `database/` (Ilgın ile birlikte), `AGENTS.md`, `skills/` |
| **Yağmur** | Backend Geliştirici (FastAPI) | FastAPI iskeleti, MS SQL bağlantısı, JWT ve RBAC, Excel/CSV yükleme, manuel form, anomali kapatma ve dashboard API'leri | `app/routers/`, `app/schemas/` |
| **Ilgın** | Veritabanı, Veri ve Test Sorumlusu | MS SQL kurulumu, kampüs verilerinin girilmesi, sentetik veri seti, analitik SQL sorguları, 3 rolle uçtan uca testler, Jira sprintlerinin açılması ve planlanması, görev ve Bug takibi, ROI ve sunum hazırlığı | `database/` (Kübra ile birlikte): `schema.sql`, `seed.xlsx`, analitik SQL sorguları |
| **Kardelen** | Frontend ve Mobil UI Geliştirici | Mobil uyumlu giriş, Excel yükleme, manuel fatura formu, anomali kapatma ekranı, Chart.js yönetim grafikleri | `frontend/` |

> **Çakışma kilidi (`AGENTS.md` §3):** Aynı dosyada çakışma (merge conflict) yaşanmaması için herkes yalnızca kendi klasöründe çalışır. Başka bir klasörde değişiklik gerekiyorsa klasör sahibiyle konuşulur ve PR'ı o kişi inceler. Bu kural GitHub'da `.github/CODEOWNERS` dosyasıyla otomatikleştirilebilir `[VARSAYIM]`.

---

## 21. Proje Geliştirme Süreci ve Sprint Planı

### 21.1. Yöntem

Proje, **1–8 Aralık 2026** tarihleri arasında, Scrum'dan uyarlanmış iki kısa sprint ile yürütülür. Her gün 10–15 dakikalık günlük toplantı (daily stand-up) yapılır: "Dün ne yaptım, bugün ne yapacağım, engelim var mı?" Sprint kapanışlarında kısa bir değerlendirme (review) ve retrospektif yapılır.

### 21.2. Gün Bazlı Plan

| Tarih | Sprint | Kübra | Yağmur | Ilgın | Kardelen |
|-------|:------:|-------|--------|-------|----------|
| **1 Ara Salı** | S1 | Jira, GitHub repo, README / AGENTS.md / skills/, MCP | Boş FastAPI iskeleti | MS SQL kurulumu | Ekran taslakları |
| **2 Ara Çarşamba** | S1 | `schema.sql` | FastAPI–MS SQL bağlantısı, JWT + roller | Tabloların oluşturulması, bina verileri | Mobil giriş ekranı |
| **3 Ara Perşembe** | S1 | Kod incelemeleri, eşleştirme kuralları | Bina/sayaç CRUD, Excel yükleme API'si | `seed.xlsx` üretimi | Mobil Excel yükleme ekranı |
| **4 Ara Cuma** | S1 kapanış | PR birleştirmeleri, **`v0.1.0`** | Manuel fatura API'si | Swagger testleri | Manuel fatura formu |
| **5 Ara Cumartesi** | S2 | Anomali + kıyaslama algoritmaları | Anomali kapatma ve KPI API'leri | SQL rapor sorguları | Mobil anomali uyarı ekranı |
| **6 Ara Pazar** | S2 | Algoritmanın yükleme akışına bağlanması | CORS ve entegrasyon | 3 rolle uçtan uca test, Bug kayıtları | Chart.js yönetim paneli |
| **7 Ara Pazartesi** | S2 kapanış | **`v1.0.0`** Release, Jira kapanışı | Hata düzeltme | ROI tablosu, sunum | Mobil son kontroller |
| **8 Ara Salı** | Teslim | **Final sunumu ve canlı demo** | | | |

### 21.3. Gantt Görünümü

```mermaid
gantt
    title Enerjiİz Geliştirme Takvimi (1-8 Aralık 2026)
    dateFormat YYYY-MM-DD
    axisFormat %d Ara

    section Sprint 1
    Jira, GitHub, AGENTS.md, skills, MCP   :s1a, 2026-12-01, 1d
    MS SQL kurulumu ve schema.sql          :s1b, 2026-12-01, 2d
    FastAPI iskeleti, JWT, RBAC            :s1c, 2026-12-01, 2d
    CRUD ve Excel yükleme API              :s1d, 2026-12-03, 1d
    seed.xlsx üretimi                      :s1e, 2026-12-03, 1d
    Giriş, yükleme ve form ekranları       :s1f, 2026-12-02, 3d
    Manuel form API ve v0.1.0              :milestone, m1, 2026-12-04, 0d

    section Sprint 2
    Anomali ve kıyaslama algoritmaları     :s2a, 2026-12-05, 1d
    Kapatma ve KPI API'leri                :s2b, 2026-12-05, 1d
    Entegrasyon ve dashboard               :s2c, 2026-12-06, 1d
    Uçtan uca test ve hata düzeltme        :s2d, 2026-12-06, 2d
    v1.0.0 Release                         :milestone, m2, 2026-12-07, 0d

    section Teslim
    Final sunumu                           :milestone, m3, 2026-12-08, 0d
```

### 21.4. Jira Görev Listesi

> `EIZ-xxx` bu belgedeki görev numarası, **Jira** sütunu ise panodaki (`EN`) karşılığıdır. Bazı Jira kartları birden çok görevi kapsar.

| Anahtar | Jira | Tür | Başlık | Sorumlu | Tarih | Durum |
|---------|------|-----|--------|---------|-------|:-----:|
| EIZ-001 | EN-18 | Task | Jira panosu ve Sprint 1 kurulumu | Kübra | 1 Ara | 🟢 Tamamlandı |
| EIZ-002 | EN-18 | Task | GitHub repo, dal koruma kuralları, README / AGENTS.md / skills/ | Kübra | 1 Ara | 🟢 Tamamlandı |
| EIZ-003 | EN-18 | Task | GitHub MCP bağlantısının ekipte kurulması | Kübra | 1 Ara | 🟢 Tamamlandı |
| EIZ-004 | EN-26 | Task | MS SQL Server kurulumu ve `EnerjiIzDB` oluşturulması | Ilgın | 1 Ara | 🟢 Tamamlandı |
| EIZ-005 | EN-22 | Story | FastAPI proje iskeleti ve `/docs` | Yağmur | 1 Ara | 🟢 Tamamlandı |
| EIZ-006 | EN-30 | Task | Ekran taslakları (wireframe) | Kardelen | 1 Ara | 🟢 Tamamlandı |
| EIZ-007 | EN-19 | Story | `schema.sql`: 5 tablo, PK/FK/UNIQUE/CHECK kısıtları | Kübra | 2 Ara | 🟢 Tamamlandı |
| EIZ-008 | EN-23 | Story | FastAPI–MS SQL bağlantısı | Yağmur | 2 Ara | 🟢 Tamamlandı |
| EIZ-009 | EN-23 | Story | JWT giriş ve 3 rol için RBAC | Yağmur | 2 Ara | 🟢 Tamamlandı |
| EIZ-010 | EN-31 | Story | Mobil giriş ekranı | Kardelen | 2 Ara | 🟢 Tamamlandı |
| EIZ-011 | EN-24 | Story | Bina ve sayaç CRUD uç noktaları | Yağmur | 3 Ara | 🟢 Tamamlandı |
| EIZ-012 | EN-24 | Story | Toplu Excel/CSV yükleme, doğrulama ve sayaç eşleştirme | Yağmur | 3 Ara | 🟢 Tamamlandı |
| EIZ-013 | EN-28 | Task | 12 aylık sentetik veri ve demo dosyası | Ilgın | 3 Ara | 🟢 Tamamlandı |
| EIZ-014 | EN-32 | Story | Mobil Excel yükleme ekranı | Kardelen | 3 Ara | 🟢 Tamamlandı |
| EIZ-015 | EN-25, EN-33 | Story | Manuel fatura API'si ve formu | Yağmur, Kardelen | 4 Ara | 🟢 Tamamlandı |
| EIZ-016 | EN-29, EN-21 | Task | Sprint 1 Swagger testleri ve `v0.1.0` etiketi | Ilgın, Kübra | 4 Ara | 🟢 Tamamlandı |
| EIZ-017 | EN-34 | Story | Anomali tespit motoru (hareketli ortalama + Z-Score) | Kübra | 5 Ara | 🟢 Tamamlandı |
| EIZ-018 | EN-34 | Story | Kategori bazlı 1–100 kıyaslama puanı | Kübra | 5 Ara | 🟢 Tamamlandı |
| EIZ-019 | EN-37 | Story | Anomali kapatma ve tasarruf hesabı API'si | Yağmur | 5 Ara | 🟢 Tamamlandı |
| EIZ-020 | EN-37, EN-40 | Story | Yönetim KPI API'si ve SQL rapor sorguları | Yağmur, Ilgın | 5 Ara | 🟢 Tamamlandı |
| EIZ-021 | EN-43 | Story | Mobil anomali uyarı ekranı | Kardelen | 5 Ara | 🟢 Tamamlandı |
| EIZ-022 | EN-35 | Story | Algoritmanın yükleme akışına bağlanması | Kübra | 6 Ara | 🟢 Tamamlandı |
| EIZ-023 | EN-44 | Story | Chart.js yönetim paneli | Kardelen | 6 Ara | 🟢 Tamamlandı |
| EIZ-024 | EN-38 | Task | CORS ve ön–arka uç entegrasyonu | Yağmur | 6 Ara | 🟢 Tamamlandı |
| EIZ-025 | EN-41 | Task | 3 rolle uçtan uca test ve Bug kayıtları | Ilgın | 6 Ara | 🟢 Tamamlandı |
| EIZ-026 | EN-39, EN-45 | Task | Hata düzeltmeleri ve mobil son kontroller | Tüm ekip | 7 Ara | 🟢 Tamamlandı |
| EIZ-027 | EN-36 | Task | `v1.0.0` Release ve Sprint 2 kapanışı | Kübra | 7 Ara | 🟢 Tamamlandı |
| EIZ-028 | EN-42 | Task | ROI tablosu, sunum ve demo provası | Ilgın | 7 Ara | 🟢 Tamamlandı |

### 21.5. Tamamlanma Tanımı (Definition of Done)

- [ ] Kod, ilgili `feature/EIZ-xxx` dalında geliştirildi ve PR açıldı.
- [ ] Klasör sahibi veya Tech Lead tarafından incelendi ve onaylandı.
- [ ] `AGENTS.md` ve ilgili `skills/` sözleşmesine uygun.
- [ ] Yeni/değişen uç noktalar Swagger'da doğru görünüyor ve test edildi.
- [ ] Jira görevi "Done" sütununa taşındı.

---

## 22. Jira ve GitHub İş Akışı

> Ayrıntılı kurallar `skills/git-jira-workflow.md` dosyasında tutulur; bu bölüm özetidir.

### 22.1. Jira Panosu

İş akışı sütunları: **To Do → In Progress → Code Review → Done.** Her görev `EIZ-xxx` anahtarı taşır; bu anahtar **dal adında, commit mesajında ve PR başlığında** kullanılarak Jira ile GitHub arasında izlenebilirlik sağlanır. Testte bulunan hatalar **Bug** türünde açılır ve ilgili göreve bağlanır.

### 22.2. Dal (Branch) Stratejisi

```mermaid
gitGraph
    commit id: "README + AGENTS.md"
    branch develop
    checkout develop
    commit id: "FastAPI iskeleti"
    branch feature/EIZ-009-jwt-auth
    checkout feature/EIZ-009-jwt-auth
    commit id: "EIZ-009 login"
    commit id: "EIZ-009 rbac"
    checkout develop
    merge feature/EIZ-009-jwt-auth
    checkout main
    merge develop tag: "v0.1.0"
    checkout develop
    branch feature/EIZ-017-anomaly
    checkout feature/EIZ-017-anomaly
    commit id: "EIZ-017 zscore"
    checkout develop
    merge feature/EIZ-017-anomaly
    checkout main
    merge develop tag: "v1.0.0"
```

| Dal | Amaç | Kural |
|-----|------|-------|
| `main` | Sürüm (release) dalı | Doğrudan push yasak; yalnızca `develop`'tan PR ile, sprint sonlarında |
| `develop` | Entegrasyon dalı | Özellik dalları buraya birleşir; en az 1 onay gerekir |
| `feature/EIZ-xxx-kisa-aciklama` | Yeni özellik | `develop`'tan açılır |
| `fix/EIZ-xxx-kisa-aciklama` | Hata düzeltme | `develop`'tan açılır |

### 22.3. Commit Mesajı Kuralı

[Conventional Commits](https://www.conventionalcommits.org/) biçimi Jira anahtarıyla birlikte kullanılır:

```text
<tür>(<kapsam>): EIZ-<no> <kısa açıklama>
```

```text
feat(auth): EIZ-009 JWT giriş uç noktası eklendi
feat(anomaly): EIZ-017 Z-Score hesabına sıfır sapma kontrolü eklendi
fix(upload): EIZ-012 Türkçe ondalık ayırıcı dönüşümü düzeltildi
docs(skills): EIZ-002 api-contract.md güncellendi
test(anomaly): EIZ-025 sınır durum testleri eklendi
```

Türler: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `style`.

### 22.4. Pull Request Süreci

1. PR başlığı: `EIZ-017: Anomali tespit motoru`.
2. Açıklamada: yapılan değişiklik, nasıl test edildiği, varsa ekran görüntüsü, Jira bağlantısı.
3. En az **1 onay** olmadan birleştirme yapılmaz.
4. Çakışmaları PR sahibi çözer.
5. Birleştirme yöntemi: **Squash and merge** `[VARSAYIM]`.

### 22.5. Sürümleme (Release / Tag)

[Anlamsal Sürümleme (Semantic Versioning)](https://semver.org/lang/tr/) kullanılır:

| Sürüm | Tarih | İçerik |
|-------|-------|--------|
| `v0.1.0` | 4 Aralık | Sprint 1: giriş, RBAC, bina/sayaç, Excel yükleme, manuel form |
| `v1.0.0` | 7 Aralık | Sprint 2: anomali, kıyaslama, kapatma, dashboard, tasarruf |
| `v1.1.0` | 15 Aralık (hazırlanıyor) | Yenilenen arayüz, `/api/v1` adres yapısı, yetki ve hata düzeltmeleri |

```bash
git checkout main
git pull
git tag -a v0.1.0 -m "Sprint 1: veri girişi ve kimlik doğrulama"
git push origin v0.1.0
# Ardından GitHub > Releases > Draft a new release ile sürüm notları yazılır
```

---

## 23. Yapay Zekâ Destekli Geliştirme: MCP, AGENTS.md ve skills/

Ekip, geliştirme sürecinde yapay zekâ kod asistanlarından (ör. GitHub Copilot, Claude Code) yararlanır. Bu araçların dört kişinin ortak standardına uyması ve projeye özgü bağlamı bilmesi için üç mekanizma kullanılır.

### 23.1. MCP (Model Context Protocol)

MCP, yapay zekâ asistanlarının dış sistemlere standart bir protokolle bağlanmasını sağlar. **MCP, Git'in yerine geçmez;** versiyonlama yine Git ile yapılır. MCP, asistanın GitHub üzerinde ekip adına işlem yapabilmesini sağlar.

| Bağlantı | Amaç | Durum |
|----------|------|-------|
| **GitHub MCP Server** (uzak sunucu) | Issue/PR listeleme, dal açma, PR özetleme ve inceleme | Tamamlandı |
| Atlassian (Jira) MCP | Jira görevlerini asistan üzerinden okuma/güncelleme | Opsiyonel `[VARSAYIM]` |

**GitHub MCP kurulumu (VS Code + Copilot):** proje kökünde `.vscode/mcp.json`:

```json
{
  "servers": {
    "github": {
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

Dosyadaki **Auth** bağlantısıyla GitHub hesabına giriş yapılır. Erişim belirteci (PAT) kullanan istemcilerde belirteç **yalnızca `enerji-iz` deposuna**, gereken en az izinle (Contents, Issues, Pull requests) oluşturulur ve hiçbir dosyaya yazılmaz.

### 23.2. AGENTS.md — Ortak Proje ve Kodlama Anayasası

Kök dizindeki `AGENTS.md`, dört ekip üyesinin ve kullanılan tüm yapay zekâ asistanlarının uyması gereken temel kuralları belirler. README ile `AGENTS.md` arasında kural düzeyinde bir çelişki olursa **`AGENTS.md` esas alınır.** Dosyanın bölümleri:

| Bölüm | İçerik |
|-------|--------|
| §1 Teknoloji yığını | Python 3.11+, FastAPI, SQLAlchemy, pyodbc, Pandas, NumPy, Pydantic v2; MS SQL; HTML5 + Tailwind CDN + Vanilla JS + Chart.js; JWT (`ADMIN`, `ENGINEER`, `EXECUTIVE`) |
| §2 Komutlar | Sanal ortam, `pip install -r requirements.txt`, `uvicorn app.main:app --reload`, `/docs`, `database/schema.sql` |
| §3 Klasör sahipliği | `database/` → Ilgın & Kübra · `app/services/` → Kübra · `app/routers/`, `app/schemas/` → Yağmur · `frontend/` → Kardelen |
| §4 Dil ve yasaklar | Aşağıdaki tabloya bakınız |
| §5 Skill dosyaları | Göreve göre başvurulacak `skills/*.md` listesi |

**Kesin kurallar (guardrails) — `AGENTS.md` §4:**

| Kural | Açıklama |
|-------|----------|
| İsimlendirme | Kod, değişken, tablo ve kolon adları **İngilizce**; Python/JSON için `snake_case`, MS SQL tablo adları için `PascalCase`. Arayüz metinleri ve hata mesajları **Türkçe** |
| Tarih biçimi | Fatura dönemleri `YYYY-MM` (ör. `2026-11`), zaman damgaları ISO-8601 |
| Gizlilik | `DATABASE_URL` ve `SECRET_KEY` koda gömülmez, yalnızca `.env`'den okunur; `.env` GitHub'a yüklenmez |
| Ana dal koruması | `main` dalına doğrudan `git push` yasaktır |
| Sade frontend | React, Vue, Angular veya npm derleme araçları eklenmez |
| İş mantığı ayrımı | Anomali ve puanlama hesapları `app/routers/` içine değil `app/services/` içine yazılır |

> `.github/copilot-instructions.md`, GitHub Copilot'un otomatik okuduğu dosyadır; içeriğinin `AGENTS.md` ile aynı kuralları tekrar etmesi veya ona yönlendirmesi gerekir. Farklı bir kod asistanı kullanan ekip üyeleri, aracın `AGENTS.md`'yi okuyacak şekilde ayarlandığını kontrol etmelidir.

### 23.3. skills/ — Görev Bazlı Teknik Sözleşmeler

| Dosya | Hedef Kullanıcı | İçerik |
|-------|-----------------|--------|
| `git-jira-workflow.md` | Tüm ekip | Dal adları, commit biçimi, PR şablonu, Jira durum geçişleri |
| `db-sql-contract.md` | Kübra, Yağmur, Ilgın | 5 tablonun kolonları, tipleri, kısıtları; Excel sütun → tablo eşlemesi |
| `api-contract.md` | Yağmur, Kardelen | Uç nokta adresleri, istek/yanıt JSON örnekleri, hata kodları |
| `anomaly-benchmark.md` | Kübra, Ilgın | Bölüm 11–12'deki formüller, eşikler, sınır durumlar ve test örnekleri |
| `frontend-mobile.md` | Kardelen | Renk paleti, kırılım noktaları, `api.js` yardımcı fonksiyonu, token saklama |

**Tek doğru kaynak (single source of truth) ilkesi:** Bir sözleşme değiştiğinde (ör. yeni bir API alanı) önce ilgili `skills/` dosyası güncellenir, sonra kod yazılır. README ile `skills/` arasında çelişki olursa `skills/` dosyası esas alınır ve README düzeltilir.

---

## 24. Kurulum ve Çalıştırma Talimatları

### 24.1. Ön Gereksinimler

| Bileşen | Sürüm / Not |
|---------|-------------|
| Python | 3.11 veya üzeri |
| Git | Güncel sürüm |

Yerel çalışma için ayrıca veritabanı kurulumu gerekmez: `.env` içinde `DATABASE_URL` yoksa depodaki `enerji.db` kullanılır.

### Tek tıkla çalıştırma (sunum ve demo için)

1. GitHub'da **Code > Download ZIP** ile projeyi indirin ve ZIP'i klasöre çıkarın.
2. Windows'ta `Baslat-Windows.bat`, macOS'ta `Baslat-Mac.command` dosyasına çift tıklayın.
3. İlk açılışta gerekli paketler kurulur, ardından uygulama tarayıcıda kendiliğinden açılır.

Bilgisayarda Python 3.11 veya üzeri yoksa başlatıcı indirme sayfasını açar. İlk kurulumda internet gerekir, sonraki açılışlarda gerekmez. Dosya bu bilgisayardaki `.env` ayarını ve gizli anahtarı kendisi oluşturur. macOS dosyayı engellerse **Sistem Ayarları > Gizlilik ve Güvenlik > Yine de Aç** seçeneğini kullanın.

### 24.2. Kurulum

```bash
git clone https://github.com/ilgincetin35/enerjiiz.git
cd enerjiiz

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env              # Windows: copy .env.example .env
```

`.env` dosyasında `SECRET_KEY` değerini kendi ürettiğiniz anahtarla değiştirin:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

> `.env` gizli bilgi içerir ve **asla depoya eklenmez.** Giriş ekranında demo hesaplarının görünmesi için `DEMO_MODE=true` satırı eklenebilir.

### 24.3. Çalıştırma

```bash
uvicorn app.main:app --reload
```

| Adres | İçerik |
|-------|--------|
| `http://127.0.0.1:8000` | Uygulama |
| `http://127.0.0.1:8000/docs` | API dokümantasyonu (Swagger) |
| `http://127.0.0.1:8000/redoc` | API dokümantasyonu (ReDoc) |

### 24.4. Testler

```bash
pip install -r requirements-dev.txt
pytest
```

### 24.5. MS SQL Server

Uygulama bağlantı adresini `.env` içindeki `DATABASE_URL` değerinden okur (`app/database.py`):

| `DATABASE_URL` | Kullanılan veritabanı |
|----------------|-----------------------|
| Yok / boş | Proje kökündeki SQLite dosyası `enerji.db` (demo verisi hazır) |
| `mssql+pyodbc://...` | MS SQL Server |
| Adres var ama bağlanılamıyor | Konsola uyarı yazılır, `enerji.db` ile devam edilir |

MS SQL Server'a geçmek için:

1. SQL Server ve **ODBC Driver 18 for SQL Server** kurulu olmalıdır (macOS'ta ayrıca `brew install unixodbc`).
2. Boş bir `EnerjiIz` veritabanı oluşturun.
3. `.env.example` içindeki `mssql+pyodbc` satırlarından birini `.env` dosyasına kopyalayıp başındaki `#` işaretini kaldırın.
4. Uygulama ilk açılışta tabloları SQLAlchemy modellerinden kendisi oluşturur; ilk ADMIN için `python -m scripts.init_db` çalıştırın.

`database/schema.sql` tasarım belgesi niteliğindedir; `Anomalies` tablosunun bazı kolon adları modellerden farklıdır `[AÇIK KARAR]`. Bu yüzden MS SQL'de tabloları `schema.sql` ile değil, uygulamanın kendisinin oluşturması önerilir.

### 24.6. Sık Karşılaşılan Sorunlar

| Sorun | Çözüm |
|-------|-------|
| Sayfa açılmıyor | Sunucunun çalıştığını kontrol edin, `http://127.0.0.1:8000/health` adresini açın |
| `address already in use` | 8000 portunda eski bir sunucu çalışıyor; önce onu kapatın |
| `SECRET_KEY` alanı eksik hatası | `.env` dosyası oluşturulmamış veya proje kökünde değil |
| Abone numarasının başındaki 0 kayboldu | Excel'de sütunu metin olarak biçimlendirin |
| Oturum süresi doldu uyarısı | Yeniden giriş yapın; süre `ACCESS_TOKEN_EXPIRE_MINUTES` ile ayarlanır |

---

## 25. API Endpoint Yapısı

> Tüm yollar `/api/v1` önekiyle başlar ve `/auth/login` dışındakiler `Authorization: Bearer <token>` başlığı gerektirir. Alanların tam listesi `/docs` sayfasındadır.

### 25.1. Uç Nokta Listesi

| Grup | Metot | Yol | Açıklama | Yetkili Roller |
|------|-------|-----|----------|----------------|
| Kimlik | `POST` | `/auth/login` | Giriş, JWT üretimi | Herkes |
| Kimlik | `GET` | `/auth/me` | Oturumdaki kullanıcı | Tümü |
| Kullanıcılar | `GET` `POST` | `/users` | Listeleme ve ekleme | ADMIN |
| Binalar | `GET` | `/buildings`, `/buildings/{id}` | Liste ve ayrıntı | Tümü |
| Binalar | `POST` `PUT` `DELETE` | `/buildings`, `/buildings/{id}` | Ekleme, güncelleme, silme | ADMIN |
| Binalar | `GET` | `/buildings/{id}/meters` | Binanın sayaçları | Tümü |
| Sayaçlar | `GET` | `/meters`, `/meters/{id}` | Liste ve ayrıntı | Tümü |
| Sayaçlar | `POST` `PUT` `DELETE` | `/meters`, `/meters/{id}` | Ekleme, güncelleme, silme | ADMIN |
| Sayaçlar | `POST` | `/meters/bulk-upload` | Excel ile toplu sayaç ekleme | ADMIN |
| Faturalar | `GET` | `/invoices` | Liste (bina, sayaç, kaynak, dönem filtresi) | ADMIN, ENGINEER |
| Faturalar | `POST` | `/invoices` | Tekil fatura kaydı ve anomali analizi | ADMIN |
| Faturalar | `POST` | `/invoices/preview` | Kaydetmeden anomali ön kontrolü | ADMIN |
| Faturalar | `POST` | `/invoices/upload` | Toplu Excel/CSV yükleme | ADMIN |
| Anomaliler | `GET` | `/anomalies` | Uyarı listesi (`status`, `severity` filtresi) | Tümü (EXECUTIVE özet görür) |
| Anomaliler | `GET` | `/anomalies/{id}` | Uyarı ayrıntısı ve tüketim geçmişi | ADMIN, ENGINEER |
| Anomaliler | `PATCH` | `/anomalies/{id}/resolve` | Müdahale notu ile kapatma | ENGINEER |
| Göstergeler | `GET` | `/kpi/overview` | Genel toplamlar | Tümü |
| Göstergeler | `GET` | `/kpi/by-building`, `/kpi/by-resource`, `/kpi/by-period`, `/kpi/by-building-period` | Bina, kaynak ve dönem kırılımları | Tümü |

### 25.2. Örnek İstek ve Yanıtlar

**Giriş** (`application/x-www-form-urlencoded`, Swagger'daki *Authorize* düğmesiyle uyumludur):

```http
POST /api/v1/auth/login
Content-Type: application/x-www-form-urlencoded

username=admin@ornek.edu.tr&password=********
```

```json
{ "access_token": "<jwt>", "token_type": "bearer", "role": "ADMIN", "full_name": "Ad Soyad" }
```

**Toplu yükleme yanıtı:**

```json
{
  "total_rows": 64,
  "inserted_count": 62,
  "skipped_count": 2,
  "anomalies_detected": 3,
  "errors": [
    { "row": 12, "reason": "Tanımlı sayaç bulunamadı: ELK-999 (ELECTRICITY)." },
    { "row": 27, "reason": "Bu sayacın 2026-11 faturası zaten kayıtlı." }
  ]
}
```

**Anomali kapatma** (`saved_amount_tl` gönderilmezse önerilen tutar kaydedilir):

```http
PATCH /api/v1/anomalies/17/resolve
Authorization: Bearer <jwt>
Content-Type: application/json

{ "intervention_note": "Zemin kat tesisat kaçağı onarıldı", "saved_amount_tl": 11340.00 }
```

### 25.3. Hata Kodları

Bütün hatalar `{ "detail": "Türkçe açıklama" }` biçiminde döner.

| HTTP Kodu | Anlamı |
|-----------|--------|
| `400` | Geçersiz istek (ör. hatalı veya boş dosya) |
| `401` | Kimlik doğrulanmadı veya oturum süresi doldu |
| `403` | Rolün bu işlem için yetkisi yok |
| `404` | Kayıt bulunamadı |
| `409` | Çakışma (ör. mükerrer fatura, zaten kapatılmış anomali) |
| `422` | Alan doğrulama hatası |

---

## 26. Test Stratejisi

Sorumlu: **Ilgın** (testler ilgili geliştiricilerle birlikte yazılır).

| Test Türü | Kapsam | Örnek Senaryolar |
|-----------|--------|------------------|
| **Birim** | `app/services/` | $\sigma = 0$, $n < 3$, $\mu = 0$, eşik sınırları (tam %15, tam %25, tam $Z = 2{,}0$), kategori $N < 3$ |
| **Doğrulama** | Excel yükleme | Eksik sütun, negatif tüketim, hatalı dönem biçimi, Türkçe ondalık, mükerrer satır, baştaki sıfırlı abone no |
| **Yetkilendirme** | RBAC | `EXECUTIVE` fatura yükleyemez (403), `ADMIN` anomali kapatamaz (403), belirteçsiz istek (401) |
| **Entegrasyon** | API + MS SQL | Yükleme sonrası `Anomalies` kaydının oluşması, kapatma sonrası `saved_amount_tl` hesaplanması |
| **Uçtan uca (manuel)** | 3 rol, mobil ve masaüstü | [19.2 Demo Akışı](#192-final-sunumu-demo-akışı) adımlarının hatasız tamamlanması |

Örnek birim testi:

```python
# tests/test_anomaly.py
from app.services.anomaly import detect

def test_sifir_standart_sapma_z_null_olur():
    r = detect(100, [100, 100, 100, 100, 100, 100])
    assert r.z_score is None and r.level == "NORMAL"

def test_yetersiz_gecmis():
    assert detect(100, [90, 95]).level == "INSUFFICIENT_DATA"

def test_su_kacagi_kritik():
    assert detect(160, [100, 102, 98, 101, 99, 100]).level == "CRITICAL"

def test_dusus_yonlu_anomali():
    r = detect(30, [100, 102, 98, 101, 99, 100])
    assert r.level == "CRITICAL" and r.deviation_pct < 0
```

Bulunan her hata Jira'da **Bug** olarak açılır; düzeltmesi `fix/EIZ-xxx` dalında yapılır.

---

## 27. Varsayımlar ve Açık Kararlar

| # | Konu | Mevcut Varsayım / Durum | Karar Sorumlusu |
|---|------|-------------------------|-----------------|
| V1 | Anomali eşikleri | %15/%25 ve $Z$ 1,5/2,0; "veya" kuralı | Kübra — sentetik veri testinden sonra |
| V2 | Standart sapma alt sınırı | $\sigma' = \max(\sigma,\ 0{,}05\,\mu)$ | Kübra |
| V3 | Ortak sayaç paylaştırması | Şema değişmeden, `app/services/` içinde yapılandırma olarak (Bölüm 13) | Kübra, Ilgın |
| V4 | Kıyaslamada kaynak ağırlıkları | Toplam fatura tutarındaki pay | Kübra |
| V5 | Asgari kıyaslama grubu | Kategori başına en az 3 bina | Kübra |
| V6 | Tasarruf hesap süresi | $M = 2$ ay | Ilgın |
| V7 | Excel şablon sütun adları | Bölüm 16.1 | Kübra, Yağmur (`db-sql-contract.md`) |
| V8 | API öneki | `/api/v1` | Yağmur (`api-contract.md`) |
| V9 | Yardımcı dosyaların konumu | Bağlantı ayarı, modeller ve testlerin kesinleşmiş klasör yapısı içindeki yeri | Yağmur, Ilgın |
| V10 | Anomali kapatma yetkisi | Yalnızca `ENGINEER` | Ekip |
| V11 | ROI ve tasarruf rakamları | Kesinleştirildi — Bölüm 17.3 ve 17.4'te 5 binalık pilot (`7,42M TL`) ve 20 binalık ölçekli kampüs (`18M TL`) tabloları oluşturuldu | Ilgın — final sunumunda her iki ölçek birlikte sunulacak |
| V12 | KVKK saklama süreleri | Belirlenmedi (gerçek kurum kullanımında gerekli) | Kapsam dışı |

---

## 28. Gelecekte Eklenebilecek Özellikler

| Özellik | Açıklama | Değer |
|---------|----------|-------|
| **Mevsimsellik düzeltmesi** | Geçen yılın aynı ayıyla karşılaştırma; ısıtma/soğutma derece-gün (HDD/CDD) normalizasyonu | Kış/yaz kaynaklı yanlış alarmların azalması |
| **Gün sayısı normalizasyonu** | `billing_period` yerine dönem başlangıç/bitiş tarihleri ve günlük ortalama tüketim | Ay uzunluğu farkından doğan hatanın giderilmesi |
| **Çok kurumlu yapı** | `Institutions` tablosu ile tek kurulumda birden fazla kurum | Belediye birlikleri, bakanlık geneli kullanım |
| **Müdahale geçmişi** | Bir anomaliye birden fazla müdahale kaydı (`Interventions` tablosu) ve kök neden sınıflandırması | Kaçak türlerinin istatistiği |
| **Denetim kayıtları** | `AuditLogs` tablosu ile kim, ne zaman, ne yaptı bilgisi | Sayıştay denetimine kanıt |
| **Dağıtım şirketi adaptörleri** | Farklı şirketlerin döküm biçimlerini otomatik tanıma | Manuel dönüşüm ihtiyacının kalkması |
| **E-posta / SMS bildirimleri** | Kritik uyarılarda anlık bildirim | Daha hızlı müdahale |
| **Gelişmiş anomali modelleri** | Mevsimsel ayrıştırma (STL), IQR, Isolation Forest karşılaştırması | Doğruluk artışı |
| **Toplam enerji yoğunluğu** | Doğalgazın kalorifik değerle kWh'e çevrilmesi | Literatürdeki EUI tanımıyla uyum |
| **Karbon ayak izi raporu** | Tüketimin emisyon faktörleriyle CO₂e karşılığı | Sürdürülebilirlik raporlaması |
| **Ortak sayaç ara tablosu** | Bir sayacın birden fazla binayı beslemesini veritabanında modelleyen ara tablo (junction table) | Paylaştırmanın yapılandırma yerine veriyle yönetilmesi |
| **Enerjiİz MCP sunucusu** | Yöneticinin bir yapay zekâ asistanına "Geçen ay hangi binada kritik uyarı çıktı?" diye sorabilmesi | Doğal dille raporlama |

---

## 29. Projenin Yenilikçi Yönleri

1. **Sıfır donanım yaklaşımı:** Akıllı sayaç veya IoT yatırımı olmadan, kurumların zaten sahip olduğu fatura verisinden enerji istihbaratı üretir.
2. **Çift ölçütlü, açıklanabilir anomali tespiti:** Yüzde sapma ile Z-Score'u bağımsız ölçütler olarak birlikte kullanır; her uyarının nedeni kullanıcıya sayısal olarak gösterilir. "Kara kutu" model yerine denetlenebilir istatistik tercih edilmiştir.
3. **Birim tutarlı kıyaslama:** Farklı kaynakları ham olarak toplamak yerine kaynak bazında puanlayıp birimsiz puanları birleştirir.
4. **Kamu hiyerarşisine uygun rol tasarımı:** Tahakkuk birimi, teknik daire ve üst yönetim arasındaki bilgi akışını tek platformda birleştirir; veriyi giren ile uyarıyı kapatan kişiyi ayırır.
5. **Yapay zekâ destekli, sözleşme odaklı geliştirme:** `AGENTS.md`, `skills/` ve MCP ile dört kişilik ekip ve kod asistanları aynı teknik sözleşmeye bağlı çalışır.
6. **Kamu BT altyapısıyla uyum:** Kurumlarda yaygın olan MS SQL Server ile çalışır; açık kaynak Python ekosistemi sayesinde ek lisans gerektirmez.

---

## 30. Sonuç ve Değerlendirme

Enerjiİz, kamu kurumlarının elektrik, su ve doğalgaz faturalarını **ödeme belgesi** olmaktan çıkarıp **yönetim verisine** dönüştürmeyi amaçlayan bir karar destek sistemidir. Proje; istatistiksel anomali tespiti, kategori bazlı bina kıyaslaması, müdahale takibi ve tasarruf hesabını ek donanım maliyeti gerektirmeden tek bir platformda bir araya getirir.

Bu belge, sistemin hedeflenen mimarisini, veri modelini, algoritmalarını ve 1–8 Aralık 2026 geliştirme sürecini tanımlayan bir **teknik referans** olarak hazırlanmıştır. Algoritma eşikleri, ağırlıklar ve ROI senaryosundaki değerler başlangıç varsayımlarıdır. Sistemin gerçek etkisi, sentetik veriyle yapılan testlerin ardından **gerçek kurum verisiyle yürütülecek bir pilot uygulama** ile ölçülmelidir.

Kısa vadeli hedef, 8 Aralık final sunumunda kaçaklı bir fatura dosyasının canlı yüklenmesinden yöneticinin kurtarılan bütçeyi görmesine kadar uçtan uca çalışan bir demo sunmaktır. Uzun vadede mevsimsellik düzeltmesi, çok kurumlu yapı ve gelişmiş anomali modelleriyle Enerjiİz'in kamu enerji yönetimi için ölçeklenebilir bir platforma dönüşmesi hedeflenmektedir.

---

<div align="center">

**Enerjiİz** · Kamu Binaları Enerji Kıyaslama ve Fatura Anomali Sistemi

Kübra · Yağmur · Ilgın · Kardelen — Aralık 2026

*Bu belge geliştirme sürecinde güncellenen yaşayan bir dokümandır.*

</div>
