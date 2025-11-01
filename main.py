import sounddevice as sd
from scipy.io.wavfile import write

def kayit_yap(dosya_adi="kayit.wav", sure = 5, oran = 44100):
    print(f"Kayıt Başladı .... ({sure} saniye)")
    kayit= sd.rec(int(sure * oran), samplerate=oran, channels=1)
    sd.wait()
    write(dosya_adi, oran, kayit)
    print(f"Kayıt Tamamlandı : {dosya_adi}")

if __name__ == "__main__":
    dosya_adi = input("Dosya Adını Gir (Örnek: sesim.wav): ") or "kayit.wav"
    sure = input("Kaç saniye kayır yapılsın ? (varsayılan 5)")
    sure = int(sure) if sure.isdigit() else 5
    kayit_yap(dosya_adi, sure)