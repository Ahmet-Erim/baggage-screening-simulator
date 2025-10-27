import tkinter as tk
from tkinter import messagebox
from models.yolcu import Passenger
from models.bagaj import Luggage, Item
from models.queue import PassengerQueue
from models.stack import BaggageStack
from models.linkedlist import BlackList
from utils.olasilik import generate_passenger_items
import json
import random
import time
import os
import csv
import datetime

class TestReport:
    def __init__(self):
        self.total_passengers = 0
        self.alarms = 0
        self.clean_passes = 0
        self.blacklist_matches = 0
        self.start_time = None
        self.end_time = None
        self.events = []
        
    def add_event(self, event):
        self.events.append({
            'time': time.strftime('%H:%M:%S'),
            'event': event
        })
        
    def print_to_console(self):
        print("\n=== SİMÜLASYON SONUÇ RAPORU ===")
        print(f"Başlangıç Zamanı: {self.start_time}")
        print(f"Bitiş Zamanı: {self.end_time}")
        print("\nİSTATİSTİKLER:")
        print(f"Toplam Yolcu Sayısı: {self.total_passengers}")
        print(f"Alarm Verilen Sayısı: {self.alarms}")
        print(f"Temiz Geçiş Yapanlar: {self.clean_passes}")
        print(f"Kara Liste Eşleşmeleri: {self.blacklist_matches}")
        print("\nOLAY AKIŞI:")
        for event in self.events:
            print(f"{event['time']} - {event['event']}")
        print("==============================\n")

class BaggageSecuritySimulator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Baggage Security Simulator")
        self.geometry("600x400")
        self.resizable(False, False)
        
        # Veri yapılarını başlat
        self.passenger_queue = PassengerQueue()
        self.baggage_stack = BaggageStack()
        self.blacklist = BlackList()
        
        # Test raporu nesnesini oluştur
        self.test_report = TestReport()
        
        # İstatistik değişkenleri
        self.clean_passengers = []
        self.alarm_given_passengers = set()  # Alarm veren yolcuların ID'leri
        
        # Önce UI'ı oluştur
        self.setup_ui()
        
        # Sonra kara listeyi yükle
        self.load_blacklist()
        
    def setup_ui(self):
        # Ana frame'leri oluştur
        self.create_frames()
        
        # Liste başlıkları
        tk.Label(self.left_frame, text="Passenger Queue").pack(pady=5)
        tk.Label(self.middle_frame, text="Baggage Stack").pack(pady=5)
        tk.Label(self.right_frame, text="Blacklist").pack(pady=5)
        
        # Listboxlar
        self.setup_listboxes()
        
        # Log alanı
        tk.Label(self.bottom_frame, text="Log").pack(pady=5)
        self.log_text = tk.Text(self.bottom_frame, height=5, width=70)
        self.log_text.pack(pady=5)
        
        # Butonlar
        self.setup_buttons()
        
    def create_frames(self):
        # Üst frame'ler
        self.top_frame = tk.Frame(self)
        self.top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Sol, orta ve sağ frame'ler
        self.left_frame = tk.Frame(self.top_frame)
        self.left_frame.pack(side=tk.LEFT, padx=5, expand=True)
        
        self.middle_frame = tk.Frame(self.top_frame)
        self.middle_frame.pack(side=tk.LEFT, padx=5, expand=True)
        
        self.right_frame = tk.Frame(self.top_frame)
        self.right_frame.pack(side=tk.LEFT, padx=5, expand=True)
        
        # Alt frame
        self.bottom_frame = tk.Frame(self)
        self.bottom_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Buton frame'i
        self.button_frame = tk.Frame(self)
        self.button_frame.pack(fill=tk.X, padx=10, pady=5)
        
    def setup_listboxes(self):
        # Yolcu kuyruğu listbox'ı
        self.queue_listbox = tk.Listbox(self.left_frame, width=20, height=8)
        self.queue_listbox.pack(pady=5)
        
        # Bagaj yığını listbox'ı
        self.stack_listbox = tk.Listbox(self.middle_frame, width=20, height=8)
        self.stack_listbox.pack(pady=5)
        
        # Kara liste listbox'ı
        self.blacklist_listbox = tk.Listbox(self.right_frame, width=20, height=8)
        self.blacklist_listbox.pack(pady=5)
        
    def setup_buttons(self):
        # Butonları oluştur
        self.new_passenger_btn = tk.Button(self.button_frame, text="Yeni Yolcu Ekle", 
                                         command=lambda: self.create_passenger(log_event=True))
        self.new_passenger_btn.pack(side=tk.LEFT, padx=5)
        
        self.load_data_btn = tk.Button(self.button_frame, text="Load Data", 
                                     command=self.load_sample_data)
        self.load_data_btn.pack(side=tk.LEFT, padx=5)
        
        self.start_btn = tk.Button(self.button_frame, text="Simülasyonu Başlat", 
                                 command=self.start_simulation)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        # Sonuçları Göster butonu
        self.results_btn = tk.Button(self.button_frame, text="Sonuçları Göster", 
                                   command=self.show_results)
        self.results_btn.pack(side=tk.LEFT, padx=5)
        
        # CSV'ye Aktar butonu (ana GUI'de)
        self.export_btn = tk.Button(self.button_frame, text="CSV'ye Aktar", command=self.export_results_to_csv)
        self.export_btn.pack(side=tk.LEFT, padx=5)
        
    def load_blacklist(self):
            # Dosya yolunu dinamik olarak oluştur
            current_dir = os.path.dirname(os.path.abspath(__file__))
            blacklist_path = os.path.join(current_dir, 'data', 'kara_liste.json')
            
            with open(blacklist_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for passenger_id in data['blacklisted_passengers']:
                    self.blacklist.add(passenger_id)
                    self.update_blacklist_display()
            self.log("Kara liste başarıyla yüklendi.")

        
    def update_queue_display(self):
        self.queue_listbox.delete(0, tk.END)
        for passenger in self.passenger_queue.queue:
            self.queue_listbox.insert(tk.END, f"Passenger #{passenger.id}")
            
    def update_stack_display(self):
        self.stack_listbox.delete(0, tk.END)
        for item in reversed(self.baggage_stack.items):
            color = "red" if item.is_dangerous else "black"
            self.stack_listbox.insert(0, item.name)
            self.stack_listbox.itemconfig(0, {'fg': color})
            
    def update_blacklist_display(self):
        self.blacklist_listbox.delete(0, tk.END)
        current = self.blacklist.head
        while current:
            self.blacklist_listbox.insert(tk.END, f"ID: {current.passenger_id}")
            current = current.next
            
    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        
    def create_passenger(self, log_event=True):
        passenger_id = random.randint(10000, 99999)
        passenger = Passenger(passenger_id, f"Passenger #{passenger_id}")
        
        # Eşya sayısı rastgele belirleniyor
        esya_sayisi = random.randint(5, 10)
        item_list = generate_passenger_items(esya_sayisi)
        luggage = Luggage()
        for item_name, is_dangerous in item_list:
            item = Item(item_name, is_dangerous)
            luggage.add_item(item)
        passenger.add_luggage(luggage)
        self.passenger_queue.enqueue(passenger)
        self.update_queue_display()
        if log_event:
            self.log(f"Yeni yolcu eklendi: Passenger #{passenger_id}")
        return passenger

    def load_sample_data(self):
        """Adım 1: Hazır veri ile başla"""
        self.test_report.start_time = time.strftime('%H:%M:%S')
        for _ in range(30):
            self.create_passenger(log_event=False)
        message = "Loaded 30 passengers."
        self.log(message)
        self.test_report.add_event(message)
        print("Test Adım 1: 30 yolcu başarıyla yüklendi.")

    def start_simulation(self):
        """Adım 3: Simülasyonu başlat"""
        if self.passenger_queue.is_empty():
            messagebox.showwarning("Uyarı", "Kuyrukta yolcu bulunmuyor!")
            return
        
        self.test_report.start_time = time.strftime('%H:%M:%S')  # Başlangıç zamanı burada da atanıyor
        print("Test Adım 3: Simülasyon başlatıldı.")
        self.start_btn.config(state=tk.DISABLED)
        self.process_next_passenger()
        
    def process_next_passenger(self):
        if not self.passenger_queue.is_empty():
            current_passenger = self.passenger_queue.dequeue()
            self.test_report.total_passengers += 1
            self.update_queue_display()
            
            print(f"\nYolcu işleniyor: Passenger #{current_passenger.id}")
            
            # Kara liste kontrolü
            if self.blacklist.search(str(current_passenger.id)):
                self.test_report.blacklist_matches += 1
                message = f"Passenger #{current_passenger.id} → Kara listede! Detaylı incelemeye alındı."
                self.log(message)
                self.test_report.add_event(message)
                print(message)
            
            # Bagaj taraması
            has_dangerous_items = self.bagaj_tarama(current_passenger)
            
            if not has_dangerous_items:
                self.test_report.clean_passes += 1
                message = f"Passenger #{current_passenger.id} → Proceeded"
                self.log(message)
                self.test_report.add_event(message)
                print(message)
            
            # Sonraki yolcuyu işle
            self.after(1000, self.process_next_passenger)
        else:
            self.start_btn.config(state=tk.NORMAL)
            self.test_report.end_time = time.strftime('%H:%M:%S')
            print("\nTest Adım 4: Tüm loglar kaydedildi.")

    def bagaj_tarama(self, passenger):
        """Stack'e bagajı gönder, eşyaları kontrol et"""
        has_dangerous_items = False
        for luggage in passenger.luggage:
            for item in luggage.items:
                self.baggage_stack.push(item)  # Tüm eşyalar ekleniyor
                self.update_stack_display()
                if self.esya_tehlikeli_mi(item):
                    has_dangerous_items = True
                    self.test_report.alarms += 1
                    self.alarm_given_passengers.add(passenger.id)  # Yolcu alarm verdi olarak işaretleniyor
                    message = f"ALARM: Passenger #{passenger.id} → Suspicious item detected: {item.name}"
                    self.log(message)
                    self.test_report.add_event(message)
                    print(message)
                else:
                    message = f"Eşya geçti: {item.name}"
                    self.log(message)
        return has_dangerous_items

    def get_avg_process_time(self):
        """Ortalama işlem süresini (saniye) hesapla."""
        try:
            if self.test_report.start_time and self.test_report.end_time and self.test_report.total_passengers > 0:
                fmt = '%H:%M:%S'
                t1 = time.strptime(self.test_report.start_time, fmt)
                t2 = time.strptime(self.test_report.end_time, fmt)
                seconds = (time.mktime(t2) - time.mktime(t1))
                if seconds < 0:
                    seconds += 24*3600  # Gece yarısı geçişi için
                return seconds / self.test_report.total_passengers
            else:
                return 0.0
        except Exception:
            return 0.0

    def show_results(self):
        # Sonuç penceresi oluştur veya güncelle
        if hasattr(self, 'results_window') and self.results_window.winfo_exists():
            self.results_window.destroy()
        self.results_window = tk.Toplevel(self)
        self.results_window.title("Simülasyon Sonuçları")
        self.results_window.geometry("400x350")
        self.results_labels = []
        self.update_results_window()

    def update_results_window(self):
        if not hasattr(self, 'results_window') or not self.results_window.winfo_exists():
            return
        for label in getattr(self, 'results_labels', []):
            label.destroy()
        self.results_labels = []
        # İstatistikleri hesapla
        alarm_verilenler = len(self.alarm_given_passengers)
        temiz_gecenler = self.test_report.total_passengers - alarm_verilenler
        stats = {
            "Toplam Yolcu": self.test_report.total_passengers,
            "Alarm Verilen Yolcu": alarm_verilenler,
            "Temiz Geçenler": temiz_gecenler,
            "Kara Liste Eşleşmeleri": self.test_report.blacklist_matches
        }
        for key, value in stats.items():
            lbl = tk.Label(self.results_window, text=f"{key}: {value}")
            lbl.pack(pady=5)
            self.results_labels.append(lbl)
        # Pencereyi periyodik güncelle
        self.results_window.after(1000, self.update_results_window)

    def export_results_to_csv(self):
        alarm_verilenler = len(self.alarm_given_passengers)
        temiz_gecenler = self.test_report.total_passengers - alarm_verilenler
        stats = {
            "Toplam Yolcu": self.test_report.total_passengers,
            "Alarm Verilen Yolcu": alarm_verilenler,
            "Temiz Geçenler": temiz_gecenler,
            "Kara Liste Eşleşmeleri": self.test_report.blacklist_matches
        }
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"sonuclar_{timestamp}.csv"
        with open(filename, "w", newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["İstatistik", "Değer"])
            for key, value in stats.items():
                writer.writerow([key, value])

    def esya_tehlikeli_mi(self, item):
        if item.is_dangerous:
            return True
        return False

    def inspect_stack(self):
        self.clean_passengers = []
        while not self.baggage_stack.is_empty():
            item = self.baggage_stack.pop()
            if item.is_dangerous:
                self.log(f"ALARM: Tehlikeli eşya tespit edildi: {item.name}")
            self.update_stack_display()

    def rapor_goster(self):
        # Konsola yazdır
        self.test_report.print_to_console()
        # Görsel rapor penceresi oluştur veya güncelle
        if hasattr(self, 'report_window') and self.report_window.winfo_exists():
            self.report_window.destroy()
        self.report_window = tk.Toplevel(self)
        self.report_window.title("Simülasyon Raporu")
        self.report_window.geometry("500x400")
        self.report_labels = []
        self.update_report_window()

    def update_report_window(self):
        if not hasattr(self, 'report_window') or not self.report_window.winfo_exists():
            return
        for label in getattr(self, 'report_labels', []):
            label.destroy()
        self.report_labels = []
        # Başlık
        lbl = tk.Label(self.report_window, text="SİMÜLASYON SONUÇ RAPORU", font=('Arial', 14, 'bold'))
        lbl.pack(pady=10)
        self.report_labels.append(lbl)
        # Zaman bilgisi
        lbl1 = tk.Label(self.report_window, text=f"Başlangıç: {self.test_report.start_time}")
        lbl2 = tk.Label(self.report_window, text=f"Bitiş: {self.test_report.end_time}")
        lbl1.pack()
        lbl2.pack()
        self.report_labels.extend([lbl1, lbl2])
        tk.Label(self.report_window, text="").pack()  # Boşluk
        # İstatistikler
        stats = {
            "Toplam Yolcu Sayısı": self.test_report.total_passengers,
            "Alarm Verilen Sayısı": self.test_report.alarms,
            "Temiz Geçiş Yapanlar": self.test_report.clean_passes,
            "Kara Liste Eşleşmeleri": self.test_report.blacklist_matches
        }
        for key, value in stats.items():
            lbl = tk.Label(self.report_window, text=f"{key}: {value}", font=('Arial', 10))
            lbl.pack(pady=5)
            self.report_labels.append(lbl)
        # Pencereyi periyodik güncelle
        self.report_window.after(1000, self.update_report_window) 