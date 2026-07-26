import sounddevice as sd
import numpy as np
import speech_recognition as sr
import random
import scipy.io.wavfile as wav
from googletrans import Translator

seviyeye_göre_kelimeler = {
    "kolay": ["kedi", "köpek", "elma", "süt", "güneş"],
    "orta": ["muz", "okul", "arkadaş", "pencere", "sarı"],
    "zor": ["teknoloji", "üniversite", "bilgi", "telaffuz", "hayal gücü"]
}
duration = 5 #saniye
sample_rate = 44100 #ornekleme frekansi
print(seviyeye_göre_kelimeler)
zorluk_seviyesi = input("Lütfen bir zorluk seviyesi seçin (kolay, orta, zor): ")

if zorluk_seviyesi == "kolay" or zorluk_seviyesi == "orta" or zorluk_seviyesi == "zor":
    kelimeler = seviyeye_göre_kelimeler[zorluk_seviyesi]
    telaffuz_kelimesi = random.choice(kelimeler)
    print("ingilizce ye telaffuz edin:", telaffuz_kelimesi)
    recording = sd.rec(
            
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
    )

    sd.wait() # kaydin bitmesini bekle
    wav.write("output.wav", sample_rate, recording) # kaydi kaydet

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="tr-TR")
        print("Konusma metni: " + text)
    except sr.UnknownValueError:
        print("ses taninamadi lutfen bir daha deneyiniz")
    except sr.RequestError as e:
        print("internet hatasi. lutfen baglantinizi kontrol edip bir daha deneyiniz; {0}".format(e))
    translator = Translator()
    translated = translator.translate(text, dest="tr")
    print("Çevrilen metin: " + translated.text)
    if translated.text == telaffuz_kelimesi:
        print("Tebrikler! Doğru telaffuz ettiniz.")
    else:
        print("Maalesef yanlış telaffuz ettiniz.")
else:
    print("gecersiz zorluk seviyesi")




