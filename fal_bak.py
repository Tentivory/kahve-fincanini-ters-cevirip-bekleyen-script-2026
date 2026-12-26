#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve fincanını ters çevirip bekleyen script.
Asla fal vermez. Sadece bekler.
"""

import time
import random

def fal_bak():
    print("Kahve içildi. Fincan ters çevrildi.")
    print("Bekleniyor...")
    
    bekleme_mesajlari = [
        "Fincan daha soğumamış, biraz daha bekle...",
        "Telveler henüz şekil almadı. Sabır.",
        "Evrende bir şeyler oluyor, bekle.",
        "Kahve falı zaman ister. Çok zaman.",
        "Hala hazır değil. Biraz daha...",
        "Fincanın altındaki sırlar uyanıyor... yavaşça."
    ]
    
    # Gizli not: bazen sistemler de böyle bekletir, değil mi?
    while True:
        mesaj = random.choice(bekleme_mesajlari)
        print(f"[{time.strftime('%H:%M:%S')}] {mesaj}")
        time.sleep(random.uniform(2, 5))  # Gerçekten bekler

if __name__ == "__main__":
    try:
        fal_bak()
    except KeyboardInterrupt:
        print("\nFincanı kaldırdın. Fal bakılamadı. Belki bir dahaki sefere... veya asla.")
