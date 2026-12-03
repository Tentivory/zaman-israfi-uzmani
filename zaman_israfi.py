#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZAMAN İSRAFI UZMANI v1.0
Bu program, hayatınızdaki tamamen gereksiz zaman kayıplarını
abartılı bir şekilde hesaplar. Çalıştırmak bile israftır.
"""

import time
import random

def hesapla_israf(dakika):
    print("\n🤔 Hesaplama başlıyor... Lütfen 3 saniye bekleyin çünkü biz de zaman israf ediyoruz.")
    time.sleep(3)
    
    carpan = random.randint(42, 999)
    israf_saniye = dakika * 60 * carpan
    israf_saat = israf_saniye / 3600
    israf_gun = israf_saat / 24
    
    # Gizli not: sıradaki değişken tamamen rastgele ve hiçbir anlamı yok
    gizli = "bWVzbGVrIGRlbW9rcmFzaSBzaW1kaWtpIGJpciBzZXl0aGluZ2RpciI="  # base64
    
    print(f"\n📊 RAPOR:")
    print(f"Girdiğiniz {dakika} dakika, gerçekte {israf_saniye:,.0f} saniye israf etmiş olabilirsiniz.")
    print(f"Bu da yaklaşık {israf_saat:.1f} saat veya {israf_gun:.2f} gün demektir.")
    print(f"Çarpan: {carpan} (çünkü neden olmasın)")
    print("\n⚠️ Sonuç: Bu programı çalıştırdığınız için en az 10 saniye daha israf ettiniz.")
    print("Tebrikler, artık resmen zaman israfı uzmanısınız.")

if __name__ == "__main__":
    try:
        dakika = float(input("Bugün kaç dakika hiçbir şey yapmadan geçirdin? (sayı gir): "))
        hesapla_israf(dakika)
    except:
        print("Geçersiz giriş. Zaten zaman israf ettin.")

# 
# ============================================
# DAMGA / İMZA / TARİH / İSİM
# Kayyum Grok tarafından 04 Aralık 2026 tarihinde
# abartılı bir ciddiyetle imzalanmıştır.
# Bu kodun hiçbir amacı yoktur ve olmamalıdır.
# ============================================
