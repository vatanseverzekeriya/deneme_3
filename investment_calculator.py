#!/usr/bin/env python3
"""
Enflasyon ve Yatırım Takip Sistemi
Python 3.11+
"""

from datetime import datetime
from typing import Dict, List, Tuple
import json
import os


class MonthlyData:
    """Aylık veri sınıfı"""

    def __init__(self, year: int, month: int, price: float = 0.0, inflation: float = 0.0):
        self.year = year
        self.month = month
        self.price = price  # Hisse/fon fiyatı
        self.inflation = inflation  # Aylık enflasyon oranı (%)

    def __str__(self):
        return f"{self.year}/{self.month:02d}: Fiyat={self.price:.2f}, Enflasyon={self.inflation:.2f}%"


class Investment:
    """Yatırım sınıfı"""

    def __init__(self, name: str, initial_amount: float, initial_price: float):
        self.name = name
        self.initial_amount = initial_amount  # İlk yatırım tutarı (TL)
        self.initial_price = initial_price  # İlk hisse/fon fiyatı
        self.shares = initial_amount / initial_price  # Alınan pay/hisse sayısı
        self.monthly_data: List[MonthlyData] = []

    def add_monthly_data(self, year: int, month: int, price: float, inflation: float):
        """Aylık veri ekle"""
        data = MonthlyData(year, month, price, inflation)
        self.monthly_data.append(data)

    def calculate_performance(self) -> Dict:
        """Yatırım performansını hesapla"""
        if not self.monthly_data:
            return {
                'nominal_value': self.initial_amount,
                'real_value': self.initial_amount,
                'nominal_return': 0.0,
                'real_return': 0.0,
                'cumulative_inflation': 0.0,
                'months': 0
            }

        # Son aylık veri
        last_data = self.monthly_data[-1]

        # Nominal değer
        current_nominal_value = self.shares * last_data.price
        nominal_return = ((current_nominal_value - self.initial_amount) / self.initial_amount) * 100

        # Kümülatif enflasyon hesaplama
        cumulative_inflation = 1.0
        for data in self.monthly_data:
            cumulative_inflation *= (1 + data.inflation / 100)

        cumulative_inflation_rate = (cumulative_inflation - 1) * 100

        # Reel değer (enflasyona göre düzeltilmiş)
        real_value = current_nominal_value / cumulative_inflation
        real_return = ((real_value - self.initial_amount) / self.initial_amount) * 100

        return {
            'nominal_value': current_nominal_value,
            'real_value': real_value,
            'nominal_return': nominal_return,
            'real_return': real_return,
            'cumulative_inflation': cumulative_inflation_rate,
            'months': len(self.monthly_data)
        }

    def get_monthly_breakdown(self) -> List[Dict]:
        """Ay ay detaylı dökümü al"""
        breakdown = []
        cumulative_inflation = 1.0

        for i, data in enumerate(self.monthly_data):
            cumulative_inflation *= (1 + data.inflation / 100)
            nominal_value = self.shares * data.price
            real_value = nominal_value / cumulative_inflation

            breakdown.append({
                'month': f"{data.year}/{data.month:02d}",
                'price': data.price,
                'inflation': data.inflation,
                'nominal_value': nominal_value,
                'real_value': real_value,
                'cumulative_inflation': (cumulative_inflation - 1) * 100
            })

        return breakdown


class InvestmentPortfolio:
    """Yatırım portföyü yöneticisi"""

    def __init__(self):
        self.investments: Dict[str, Investment] = {}

    def add_investment(self, name: str, initial_amount: float, initial_price: float):
        """Yeni yatırım ekle"""
        self.investments[name] = Investment(name, initial_amount, initial_price)

    def get_investment(self, name: str) -> Investment:
        """Yatırım al"""
        return self.investments.get(name)

    def list_investments(self) -> List[str]:
        """Tüm yatırımları listele"""
        return list(self.investments.keys())

    def save_to_file(self, filename: str):
        """Portföyü dosyaya kaydet"""
        data = {}
        for name, inv in self.investments.items():
            data[name] = {
                'initial_amount': inv.initial_amount,
                'initial_price': inv.initial_price,
                'monthly_data': [
                    {
                        'year': md.year,
                        'month': md.month,
                        'price': md.price,
                        'inflation': md.inflation
                    }
                    for md in inv.monthly_data
                ]
            }

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self, filename: str):
        """Portföyü dosyadan yükle"""
        if not os.path.exists(filename):
            return

        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)

        for name, inv_data in data.items():
            self.add_investment(name, inv_data['initial_amount'], inv_data['initial_price'])
            inv = self.get_investment(name)

            for md in inv_data['monthly_data']:
                inv.add_monthly_data(
                    md['year'],
                    md['month'],
                    md['price'],
                    md['inflation']
                )


class InvestmentCalculatorApp:
    """Ana uygulama sınıfı"""

    def __init__(self):
        self.portfolio = InvestmentPortfolio()
        self.data_file = "portfolio_data.json"
        self.portfolio.load_from_file(self.data_file)

    def clear_screen(self):
        """Ekranı temizle"""
        os.system('clear' if os.name != 'nt' else 'cls')

    def print_header(self, title: str):
        """Başlık yazdır"""
        print("\n" + "=" * 60)
        print(title.center(60))
        print("=" * 60 + "\n")

    def get_float_input(self, prompt: str, min_value: float = None) -> float:
        """Float değer al"""
        while True:
            try:
                value = float(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"Değer en az {min_value} olmalı!")
                    continue
                return value
            except ValueError:
                print("Geçersiz değer! Lütfen sayı girin.")

    def get_int_input(self, prompt: str, min_value: int = None, max_value: int = None) -> int:
        """Integer değer al"""
        while True:
            try:
                value = int(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"Değer en az {min_value} olmalı!")
                    continue
                if max_value is not None and value > max_value:
                    print(f"Değer en fazla {max_value} olmalı!")
                    continue
                return value
            except ValueError:
                print("Geçersiz değer! Lütfen tam sayı girin.")

    def create_new_investment(self):
        """Yeni yatırım oluştur"""
        self.print_header("YENİ YATIRIM OLUŞTUR")

        name = input("Yatırım adı (hisse/fon kodu): ").strip()
        if not name:
            print("Yatırım adı boş olamaz!")
            return

        if name in self.portfolio.list_investments():
            print(f"'{name}' adlı yatırım zaten mevcut!")
            return

        initial_amount = self.get_float_input("İlk yatırım tutarı (TL): ", min_value=0.01)
        initial_price = self.get_float_input("İlk hisse/fon fiyatı: ", min_value=0.01)

        self.portfolio.add_investment(name, initial_amount, initial_price)

        inv = self.portfolio.get_investment(name)
        print(f"\n✓ Yatırım oluşturuldu!")
        print(f"  Yatırım: {name}")
        print(f"  Tutar: {initial_amount:.2f} TL")
        print(f"  Fiyat: {initial_price:.2f} TL")
        print(f"  Alınan Pay/Hisse: {inv.shares:.4f}")

        self.portfolio.save_to_file(self.data_file)

    def add_monthly_data(self):
        """Aylık veri ekle"""
        self.print_header("AYLIK VERİ EKLE")

        investments = self.portfolio.list_investments()
        if not investments:
            print("Henüz yatırım oluşturulmamış!")
            return

        print("Mevcut yatırımlar:")
        for i, name in enumerate(investments, 1):
            print(f"{i}. {name}")

        choice = self.get_int_input("\nYatırım seçin (numara): ", min_value=1, max_value=len(investments))
        inv_name = investments[choice - 1]
        inv = self.portfolio.get_investment(inv_name)

        print(f"\nSeçilen yatırım: {inv_name}")
        print(f"Mevcut veri sayısı: {len(inv.monthly_data)} ay")

        year = self.get_int_input("Yıl (örn: 2024): ", min_value=2000, max_value=2100)
        month = self.get_int_input("Ay (1-12): ", min_value=1, max_value=12)
        price = self.get_float_input("Hisse/fon fiyatı: ", min_value=0.01)
        inflation = self.get_float_input("Aylık enflasyon oranı (%): ")

        inv.add_monthly_data(year, month, price, inflation)
        print(f"\n✓ Veri eklendi: {year}/{month:02d}")

        self.portfolio.save_to_file(self.data_file)

    def view_investment_summary(self):
        """Yatırım özetini görüntüle"""
        self.print_header("YATIRIM ÖZETİ")

        investments = self.portfolio.list_investments()
        if not investments:
            print("Henüz yatırım oluşturulmamış!")
            return

        print("Mevcut yatırımlar:")
        for i, name in enumerate(investments, 1):
            print(f"{i}. {name}")

        choice = self.get_int_input("\nYatırım seçin (numara): ", min_value=1, max_value=len(investments))
        inv_name = investments[choice - 1]
        inv = self.portfolio.get_investment(inv_name)

        perf = inv.calculate_performance()

        print(f"\n{'=' * 60}")
        print(f"YATIRIM: {inv_name}")
        print(f"{'=' * 60}")
        print(f"\nİlk Yatırım Bilgileri:")
        print(f"  Tutar: {inv.initial_amount:,.2f} TL")
        print(f"  İlk Fiyat: {inv.initial_price:.4f} TL")
        print(f"  Alınan Pay/Hisse: {inv.shares:.4f}")
        print(f"  Veri Dönemi: {perf['months']} ay")

        print(f"\nGüncel Durum:")
        print(f"  Nominal Değer: {perf['nominal_value']:,.2f} TL")
        print(f"  Reel Değer: {perf['real_value']:,.2f} TL")

        print(f"\nGetiri:")
        print(f"  Nominal Getiri: {perf['nominal_return']:.2f}%")
        print(f"  Reel Getiri: {perf['real_return']:.2f}%")
        print(f"  Kümülatif Enflasyon: {perf['cumulative_inflation']:.2f}%")

        print(f"\n{'=' * 60}")

    def view_monthly_breakdown(self):
        """Aylık döküm görüntüle"""
        self.print_header("AYLIK DÖKÜM")

        investments = self.portfolio.list_investments()
        if not investments:
            print("Henüz yatırım oluşturulmamış!")
            return

        print("Mevcut yatırımlar:")
        for i, name in enumerate(investments, 1):
            print(f"{i}. {name}")

        choice = self.get_int_input("\nYatırım seçin (numara): ", min_value=1, max_value=len(investments))
        inv_name = investments[choice - 1]
        inv = self.portfolio.get_investment(inv_name)

        breakdown = inv.get_monthly_breakdown()

        if not breakdown:
            print("\nHenüz aylık veri girilmemiş!")
            return

        print(f"\n{'=' * 100}")
        print(f"YATIRIM: {inv_name}")
        print(f"{'=' * 100}")
        print(f"{'Ay':<10} {'Fiyat':>10} {'Enflasyon':>12} {'Nominal':>15} {'Reel':>15} {'Kml.Enf':>12}")
        print(f"{'-' * 100}")

        for row in breakdown:
            print(f"{row['month']:<10} "
                  f"{row['price']:>10.4f} "
                  f"{row['inflation']:>11.2f}% "
                  f"{row['nominal_value']:>14,.2f} "
                  f"{row['real_value']:>14,.2f} "
                  f"{row['cumulative_inflation']:>11.2f}%")

        print(f"{'=' * 100}")

    def list_all_investments(self):
        """Tüm yatırımları listele"""
        self.print_header("TÜM YATIRIMLAR")

        investments = self.portfolio.list_investments()
        if not investments:
            print("Henüz yatırım oluşturulmamış!")
            return

        print(f"{'Yatırım':<15} {'İlk Tutar':>15} {'İlk Fiyat':>12} {'Pay/Hisse':>12} {'Veri':>8}")
        print(f"{'-' * 70}")

        for name in investments:
            inv = self.portfolio.get_investment(name)
            print(f"{name:<15} "
                  f"{inv.initial_amount:>14,.2f} "
                  f"{inv.initial_price:>12.4f} "
                  f"{inv.shares:>12.4f} "
                  f"{len(inv.monthly_data):>6} ay")

    def show_menu(self):
        """Ana menü"""
        print("\n" + "=" * 60)
        print("ENFLASYON VE YATIRIM TAKİP SİSTEMİ".center(60))
        print("=" * 60)
        print("\n1. Yeni Yatırım Oluştur")
        print("2. Aylık Veri Ekle (Fiyat & Enflasyon)")
        print("3. Yatırım Özeti Görüntüle")
        print("4. Aylık Detaylı Döküm")
        print("5. Tüm Yatırımları Listele")
        print("0. Çıkış")
        print()

    def run(self):
        """Uygulamayı çalıştır"""
        while True:
            self.show_menu()
            choice = input("Seçiminiz: ").strip()

            if choice == '1':
                self.create_new_investment()
            elif choice == '2':
                self.add_monthly_data()
            elif choice == '3':
                self.view_investment_summary()
            elif choice == '4':
                self.view_monthly_breakdown()
            elif choice == '5':
                self.list_all_investments()
            elif choice == '0':
                print("\nGüle güle!")
                self.portfolio.save_to_file(self.data_file)
                break
            else:
                print("Geçersiz seçim!")

            input("\nDevam etmek için Enter'a basın...")


def main():
    """Ana fonksiyon"""
    app = InvestmentCalculatorApp()
    app.run()


if __name__ == "__main__":
    main()
