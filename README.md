# 🎙️ Mikrofon Ses Kaydedici

Bu proje, mikrofondan ses kaydı alıp `.wav` formatında kaydeden basit bir Python uygulamasıdır.  
Karmaşık arayüzler veya ek yazılımlar olmadan, yalnızca birkaç satır kodla çalışır.

---

## 🚀 Özellikler
- Mikrofondan yüksek kaliteli ses kaydı (varsayılan 44100 Hz)
- `.wav` formatında çıktı
- Kayıt süresini ve dosya adını belirleme
- Basit komut satırı arayüzü

---

## 🧩 Gereksinimler
Python 3 kurulu olmalıdır.  
Aşağıdaki komutla gerekli kütüphaneleri yükleyebilirsin:

```bash
pip install sounddevice scipy
```

---

## ▶️ Kullanım
Terminali aç ve çalıştır:

```bash
python main.py
```

Ardından senden şu bilgileri ister:
- Kaydedilecek dosya adı (örnek: `sesim.wav`)
- Kayıt süresi (varsayılan 5 saniye)

Örnek:
```
Dosya Adını Gir (Örnek: sesim.wav): test.wav
Kaç saniye kayır yapılsın ? (varsayılan 5): 10
```

Çıktı:
```
Kayıt Başladı .... (10 saniye)
Kayıt Tamamlandı : test.wav
```

