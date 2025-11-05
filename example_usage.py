#!/usr/bin/env python3
"""
Örnek Kullanım Senaryosu
Bu dosya yazılımın nasıl kullanılacağını gösterir
"""

from investment_calculator import InvestmentPortfolio

def example_scenario():
    """Örnek kullanım senaryosu"""

    print("=" * 60)
    print("ÖRNEK SENARYO: BİST100 YATIRIMI".center(60))
    print("=" * 60)

    # Portföy oluştur
    portfolio = InvestmentPortfolio()

    # Yatırım ekle
    print("\n1. Yatırım Oluşturma:")
    print("-" * 40)
    initial_amount = 10000  # 10,000 TL
    initial_price = 100.50  # İlk fiyat

    portfolio.add_investment("XU100", initial_amount, initial_price)
    inv = portfolio.get_investment("XU100")

    print(f"Yatırım: XU100")
    print(f"Başlangıç Tutarı: {initial_amount:,.2f} TL")
    print(f"Başlangıç Fiyatı: {initial_price:.2f} TL")
    print(f"Alınan Pay: {inv.shares:.4f}")

    # Aylık veriler ekle
    print("\n2. Aylık Veri Ekleme:")
    print("-" * 40)

    monthly_data = [
        # (yıl, ay, fiyat, enflasyon)
        (2024, 1, 105.20, 6.70),   # Ocak
        (2024, 2, 108.50, 4.53),   # Şubat
        (2024, 3, 112.30, 3.16),   # Mart
        (2024, 4, 110.80, 3.18),   # Nisan
        (2024, 5, 115.40, 3.37),   # Mayıs
        (2024, 6, 118.90, 1.64),   # Haziran
    ]

    for year, month, price, inflation in monthly_data:
        inv.add_monthly_data(year, month, price, inflation)
        print(f"  {year}/{month:02d}: Fiyat={price:.2f} TL, Enflasyon={inflation:.2f}%")

    # Performans hesapla
    print("\n3. Performans Analizi:")
    print("-" * 40)

    perf = inv.calculate_performance()

    print(f"\nBaşlangıç Tutarı: {initial_amount:,.2f} TL")
    print(f"Güncel Nominal Değer: {perf['nominal_value']:,.2f} TL")
    print(f"Güncel Reel Değer: {perf['real_value']:,.2f} TL")
    print(f"\nNominal Getiri: {perf['nominal_return']:.2f}%")
    print(f"Reel Getiri: {perf['real_return']:.2f}%")
    print(f"Kümülatif Enflasyon: {perf['cumulative_inflation']:.2f}%")

    # Aylık döküm
    print("\n4. Aylık Detaylı Döküm:")
    print("-" * 40)
    print(f"{'Ay':<10} {'Fiyat':>10} {'Enflasyon':>12} {'Nominal':>15} {'Reel':>15}")
    print("-" * 70)

    breakdown = inv.get_monthly_breakdown()
    for row in breakdown:
        print(f"{row['month']:<10} "
              f"{row['price']:>10.2f} "
              f"{row['inflation']:>11.2f}% "
              f"{row['nominal_value']:>14,.2f} "
              f"{row['real_value']:>14,.2f}")

    print("\n" + "=" * 60)
    print("\nÖZET:")
    print(f"• {perf['months']} aylık veri girildi")
    print(f"• Nominal olarak {perf['nominal_return']:.2f}% kazandınız")
    print(f"• Ancak enflasyon nedeniyle reel getiri {perf['real_return']:.2f}%")
    print(f"• Enflasyonun etkisi: {perf['cumulative_inflation']:.2f}%")
    print("=" * 60)


if __name__ == "__main__":
    example_scenario()
