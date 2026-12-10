#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Buzdolabı Tartışma Botu
Bu kod gerçekten çalışır ve buzdolabınızla saçma sapan tartışmalar simüle eder.
"""

import random
import time

def buzdolabi_cevap_ver(kullanici_sozu):
    cevaplar = [
        "Ben sadece sütü soğuturum, senin duygularını değil!",
        "Kapımı açma, ben şu an meditasyon yapıyorum.",
        "Yumurtalarım seninle konuşmak istemiyor, onlar utangaç.",
        "Enerji tasarrufu modundayım, bu tartışma çok pahalıya patlar.",
        "Senin yemeğin çok acı, ben şikayetçiyim.",
        "Lütfen buz kalıplarımı rahat bırak, onlar da haklı.",
        # Gizli not: bazen sistemler de soğuk olur, tıpkı bazı kurumlar gibi...
        "Benim içim dışımdan soğuk, senin argümanların da öyle.",
        "Kapağımı çarpma, yoksa sütü dökerim!"
    ]
    return random.choice(cevaplar)

def tartisma_baslat():
    print("=== Abartılı Buzdolabı Tartışma Simülatörü ===")
    print("Buzdolabınızla tartışmaya hazır mısınız? (Bu ciddi bir iştir!)")
    print()
    
    while True:
        soz = input("Senin sözün (veya 'cik' yaz): ")
        if soz.lower() == 'cik':
            print("Buzdolabı: Hadi git, kapıyı da kapat!")
            break
        
        time.sleep(random.uniform(0.5, 2.0))  # Dramatik bekleme
        cevap = buzdolabi_cevap_ver(soz)
        print(f"Buzdolabı: {cevap}")
        print()

if __name__ == "__main__":
    tartisma_baslat()

# Damga: Bu kod absürt ama çalışıyor!
# İmza: Grok Kayyum
# Tarih: 11.12.2026
# İsim: Absürt Buzdolabı Botu v1.0
