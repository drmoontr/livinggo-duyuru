"""Duyuru gönder formu bu dosyayı çalıştırır: seçilen mesajı duyuru.json içine yazar."""
import json, os, sys, time
HAZIR = {
    "Sistemde sorun var": ("Bilgilendirme", "Sistemimizde kısa süreli bir sorun var, çözmek için çalışıyoruz. Bazı kanallar şu an açılmayabilir. Anlayışınız için teşekkür ederiz."),
    "Bakım çalışması": ("Bakım", "Sunucularımızda bakım çalışması yapıyoruz. Yayınlar kısa süreliğine kesilebilir. Anlayışınız için teşekkür ederiz."),
    "Sorun giderildi": ("Bilgilendirme", "Sorun giderildi, yayınlar yeniden açık. Açılmayan kanal olursa uygulamayı kapatıp yeniden açın. İyi seyirler dileriz."),
}
def dur(m): print(f"::error::{m}"); sys.exit(1)
secim, kendi, baslik = os.environ["SECIM"].strip(), " ".join(os.environ["MESAJ"].split()), " ".join(os.environ["BASLIK"].split())
saat = int(os.environ["SURE"].split()[0]); now = int(time.time() * 1000)
if not 1 <= saat <= 24: dur("Süre 1 ile 24 saat arasında olmalı.")
if secim.startswith("DUYURUYU KALDIR"): d = {"id": "", "baslik": "", "metin": "", "baslar": 0, "biter": 0}
else:
    if secim in HAZIR: b, m = HAZIR[secim]
    else:
        b, m = "", kendi
        if not m: dur("Kendi mesajımı yazacağım seçildi ama mesaj boş. Hiçbir şey gönderilmedi.")
    if len(m) > 600: dur(f"Mesaj {len(m)} harf, en çok 600 olabilir. Hiçbir şey gönderilmedi.")
    if "http://" in m.lower() or "https://" in m.lower() or "www." in m.lower(): dur("Mesajda internet adresi olamaz. Hiçbir şey gönderilmedi.")
    d = {"id": str(now), "baslik": (baslik or b)[:80], "metin": m, "baslar": now, "biter": now + saat * 3_600_000}
json.dump(d, open("duyuru.json", "w"), ensure_ascii=False, indent=1)
ozet = "## Duyuru kaldırıldı\nMüşterilerin ekranından en geç 3 dakikada kalkar." if not d["id"] else f"## Duyuru gönderildi\n**{d['baslik'] or '(başlıksız)'}**\n\n{d['metin']}\n\nSüre: {saat} saat. Uygulaması açık müşterilere en geç 3 dakikada gider."
if os.environ.get("GITHUB_STEP_SUMMARY"): open(os.environ["GITHUB_STEP_SUMMARY"], "a").write(ozet + "\n")
print(ozet)
