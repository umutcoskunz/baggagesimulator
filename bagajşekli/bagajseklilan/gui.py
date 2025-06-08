from models.yolcu import Passenger
from models.queue import Queue
from models.baggage import Baggage
from models.linkedlist import LinkedList
from models.stack import Stack
from utils.olasilik import esya_tehlikeli_mi
import random
import csv
import json
import tkinter as tk
from pathlib import Path

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Bagaj Güvenlik Simülatörü")

       
        self.passenger_queue = Queue()
        self.baggage_stack = Stack()
        self.blacklist = LinkedList()
        self.used_ids = set()
        self.clean_passengers = []
        self.total_passengers = 0
        self.alarm_count = 0
        self.blacklist_hits = 0

                # Passenger Queue
        tk.Label(root, text="Passenger Queue").grid(row=0, column=0)
        self.queue_listbox = tk.Listbox(root)
        self.queue_listbox.grid(row=1, column=0)

        # Baggage Stack
        tk.Label(root, text="Baggage Stack").grid(row=0, column=1)
        self.stack_listbox = tk.Listbox(root)
        self.stack_listbox.grid(row=1, column=1)

        # Blacklist
        tk.Label(root, text="Blacklist").grid(row=0, column=2)
        self.blacklist_listbox = tk.Listbox(root)
        self.blacklist_listbox.grid(row=1, column=2)

        # Log Panel
        tk.Label(root, text="Log Panel").grid(row=2, column=0, columnspan=3)
        self.log_box = tk.Text(root, height=10, width=60)
        self.log_box.grid(row=3, column=0, columnspan=3)

        # Buttons
        btn1 = tk.Button(root, text="Yeni Yolcu Ekle", command=self.add_passenger)
        btn1.grid(row=4, column=0)
        btn2 = tk.Button(root, text="Simülasyonu Başlat", command=self.start_simulation)
        btn2.grid(row=4, column=1)
        btn3 = tk.Button(root, text="Raporu Göster", command=self.show_report)
        btn3.grid(row=4, column=2)

        # Load data
        self.load_data()

        


    def add_passenger(self):
        for i in range(1, 51):  
            pid = f"Yolcu#{i}"
            if pid not in self.used_ids:
                p = Passenger(pid)
                self.passenger_queue.enqueue(p)
                self.used_ids.add(pid)
                self.total_passengers += 1
                self.update_queue()
                self.log(f"{pid} kuyruğa eklendi.")
                return
        self.log("50 yolcu eklendi, daha fazla eklenemez.")

    def start_simulation(self):
        if self.passenger_queue.is_empty():
            self.log("Kuyruk boş.")
            return

        passenger = self.passenger_queue.dequeue()
        self.update_queue()
        self.log(f"{passenger.id} kontrol ediliyor...")

        high_risk = self.blacklist.contains(passenger.id)

        self.baggage_stack.clear()
        self.stack_listbox.delete(0, tk.END)
        alarm_triggered = False

        for item in passenger.bag:
            is_dangerous = esya_tehlikeli_mi(item)

            self.stack_listbox.insert(tk.END, item)

            # Tehlikeliyse kırmızı göster, stack'e ekle, alarmı tetikle
            if is_dangerous:
                self.stack_listbox.itemconfig(tk.END, {'fg': 'red'})
                self.baggage_stack.push(item)
                self.log(f"ALARM: Tehlikeli eşya bulundu: {item}")
                alarm_triggered = True

       # Kara listedeki yolcu her durumda sayılmalı (başta kontrol)
        if high_risk:
            self.blacklist_hits += 1

        # SONUÇ DEĞERLENDİRMESİ
        if alarm_triggered:
            self.alarm_count += 1
            if high_risk:
                self.log(f"ALARM: {passenger.id} kara listede!")
                self.log(f"{passenger.id} için geçiş başarısız (kara liste + tehlikeli eşya).")
            else:
                self.log(f"{passenger.id} için geçiş başarısız (tehlikeli eşya).")
        else:
            self.clean_passengers.append(passenger.id)
            self.log(f"{passenger.id} için geçiş başarılı.")

        self.log("")


    def show_report(self):
        total_in_queue = len(self.passenger_queue.items)
        total_scanned = self.alarm_count + len(self.clean_passengers)

        self.log("                     --- Rapor ---")
        self.log(f"Toplam Eklenen Yolcu Sayısı: {len(self.used_ids)}")
        self.log(f"Tarama Yapılan Yolcu Sayısı: {total_scanned}")
        self.log(f"Kuyrukta Bekleyen Yolcu Sayısı: {total_in_queue}")
        self.log(f"Alarm Sayısı (tehlikeli eşya): {self.alarm_count}")
        self.log(f"Kara Listede olan yolcu sayısı: {self.blacklist_hits}")
        self.log(f"Sorunsuz Geçiş Sayısı: {len(self.clean_passengers)}")

        # CSV dışa aktar
        with open("rapor.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Toplam Eklenen", "Tarama Yapılan", "Kuyrukta Bekleyen",
                "Alarm Sayısı", "Kara Liste", "Temiz"
            ])
            writer.writerow([
                len(self.used_ids),
                total_scanned,
                total_in_queue,
                self.alarm_count,
                self.blacklist_hits,
                len(self.clean_passengers)
            ])
        self.log("Rapor kaydedildi.")

    def load_blacklist(self):
        base_dir = Path(__file__).resolve().parent
        path = base_dir / "data" / "blacklist.json"
        if path.exists():
            with open(path, "r") as f:
                ids = json.load(f)
                ids.sort(key=lambda pid: int(pid.split("#")[1]))
                for pid in ids:
                    self.blacklist.add(pid)  # Sadece kara listeye al
            self.update_blacklist()
            self.log("Kara liste :")
            for pid in self.blacklist.list_all():
                self.log(f"  - {pid}")


    
    def update_queue(self):
        self.queue_listbox.delete(0, tk.END)
        for pid in self.passenger_queue.list_ids():
            self.queue_listbox.insert(tk.END, pid)

    def update_stack(self):
        self.stack_listbox.delete(0, tk.END)
        for item in self.baggage_stack.peek_all():
            self.stack_listbox.insert(tk.END, item)

    def update_blacklist(self):
        self.blacklist_listbox.delete(0, tk.END)
        for pid in self.blacklist.list_all():
            self.blacklist_listbox.insert(tk.END, pid)

    def load_data(self):
        for i in range(1, 31):
            pid = f"Yolcu#{i}"
            if pid not in self.used_ids:
                p = Passenger(pid)
                self.passenger_queue.enqueue(p)
                self.used_ids.add(pid)
                self.total_passengers += 1
        self.update_queue()
        self.log("                 ---BİLMEMİZ GEREKENLER---")
        self.log("--->30 hazır yolcu başarıyla yüklendi.")
        self.load_blacklist()

    def log(self, msg):
        self.log_box.insert(tk.END, msg + "\n")
        self.log_box.see(tk.END)

   

            



