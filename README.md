# 🛄 Baggage Screening Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)
![Data Structures](https://img.shields.io/badge/Focus-Data%20Structures-orange)

**[English](#english) · [Türkçe](#türkçe)**

---

## English

A desktop simulation of an airport security checkpoint. Passengers wait in a queue, their luggage is scanned item by item, suspicious items raise an alarm, and passenger IDs are checked against a blacklist. The project was built to practise core data structures (queue, stack, linked list) in a realistic scenario.

### Features

- **Passenger queue (FIFO)**: passengers are processed in arrival order, one per second.
- **Baggage scanning with a stack**: every item is pushed onto a scanning stack and inspected.
- **Probabilistic item generation**: each generated item has a 10% chance of being prohibited (e.g. lighter, pocketknife).
- **Blacklist check with a linked list**: IDs loaded from `data/kara_liste.json` are searched for every passenger.
- **Live log and alarms** in the GUI, plus a results window with totals, alarms, clean passes and blacklist matches.
- **CSV export** of the simulation statistics.

### Data Structures

| Structure | Class | Used for |
|-----------|-------|----------|
| Queue | `PassengerQueue` (`models/queue.py`) | Passengers waiting at the checkpoint |
| Stack | `BaggageStack` (`models/stack.py`) | Items going through the scanner |
| Singly linked list | `BlackList` (`models/linkedlist.py`) | Blacklisted passenger IDs |

### Getting Started

Only the Python standard library is needed (Tkinter is included with most Python installations).

```bash
cd baggage_simulator
python main.py
```

Then use **Load Data** (30 random passengers) or **Yeni Yolcu Ekle** (add passenger) to fill the queue and press **Simülasyonu Başlat** (start simulation).

### Project Structure

```
baggage_simulator/
├── main.py              # Entry point
├── gui.py               # Tkinter interface and simulation flow
├── models/              # Passenger, Luggage/Item, Queue, Stack, LinkedList
├── utils/olasilik.py    # Random item generation (10% prohibited)
└── data/kara_liste.json # Blacklisted passenger IDs
```

---

## Türkçe

Bir havalimanı güvenlik noktasının masaüstü simülasyonu. Yolcular kuyrukta bekler, bagajları eşya eşya taranır, şüpheli eşyalar alarm verir ve yolcu kimlikleri kara listede aranır. Proje, temel veri yapılarını (kuyruk, yığın, bağlı liste) gerçekçi bir senaryoda uygulamak için geliştirildi.

### Özellikler

- **Yolcu kuyruğu (FIFO)**: Yolcular geliş sırasına göre, saniyede bir işlenir.
- **Yığın ile bagaj taraması**: Her eşya tarama yığınına eklenir ve kontrol edilir.
- **Olasılığa dayalı eşya üretimi**: Üretilen her eşyanın yasaklı olma (ör. çakmak, çakı) olasılığı %10'dur.
- **Bağlı liste ile kara liste kontrolü**: `data/kara_liste.json` dosyasındaki kimlikler her yolcu için aranır.
- **Canlı log ve alarmlar**: Arayüzde anlık kayıtlar; toplam yolcu, alarm, temiz geçiş ve kara liste eşleşmelerini gösteren sonuç penceresi.
- **CSV dışa aktarma**: Simülasyon istatistikleri CSV dosyasına kaydedilir.

### Veri Yapıları

| Yapı | Sınıf | Kullanım |
|------|-------|----------|
| Kuyruk | `PassengerQueue` (`models/queue.py`) | Güvenlik noktasında bekleyen yolcular |
| Yığın | `BaggageStack` (`models/stack.py`) | Tarayıcıdan geçen eşyalar |
| Tek yönlü bağlı liste | `BlackList` (`models/linkedlist.py`) | Kara listedeki yolcu kimlikleri |

### Kurulum ve Çalıştırma

Yalnızca Python standart kütüphanesi gerekir (Tkinter çoğu Python kurulumunda hazır gelir).

```bash
cd baggage_simulator
python main.py
```

Ardından kuyruğu doldurmak için **Load Data** (30 rastgele yolcu) veya **Yeni Yolcu Ekle** butonunu kullan ve **Simülasyonu Başlat**'a bas.

### Proje Yapısı

```
baggage_simulator/
├── main.py              # Giriş noktası
├── gui.py               # Tkinter arayüzü ve simülasyon akışı
├── models/              # Yolcu, Bagaj/Eşya, Kuyruk, Yığın, Bağlı Liste
├── utils/olasilik.py    # Rastgele eşya üretimi (%10 yasaklı)
└── data/kara_liste.json # Kara listedeki yolcu kimlikleri
```
