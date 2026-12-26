# Bagaj Güvenlik Simülatörü

**Kuyruk (queue), yığın (stack) ve bağlı liste (linked list)** veri yapılarının ne işe yaradığını, bir havalimanı güvenlik kontrolü üzerinden gösteren masaüstü uygulaması. Python ve Tkinter ile yazıldı. Üç veri yapısı da ayrı sınıflar olarak projede tanımlı.

## Veri yapıları nerede kullanılıyor?

| Veri yapısı | Simülasyondaki karşılığı | Neden uygun? |
|---|---|---|
| **Queue** | Kontrol sırası bekleyen yolcular | İlk gelen ilk çıkar (FIFO). Sıraya önce giren yolcu önce kontrol edilir. |
| **Stack** | Bagajda bulunan tehlikeli eşyalar | Son giren ilk çıkar (LIFO). Son bulunan eşya en üstte durur. |
| **Linked List** | Kara listedeki yolcular | Düğümler birbirine bağlıdır. Yeni kayıt başa eklenir, arama düğümler gezilerek yapılır. |

Kodları: [`queue.py`](bagajşekli/bagajseklilan/models/queue.py) · [`stack.py`](bagajşekli/bagajseklilan/models/stack.py) · [`linkedlist.py`](bagajşekli/bagajseklilan/models/linkedlist.py)

## Nasıl işliyor?

1. Uygulama 30 yolcuyla açılır, elle eklenerek 50'ye kadar çıkılabilir.
2. Her yolcunun bagajına rastgele 6 eşya konur. Bir eşyanın tehlikeli olma ihtimali %10'dur.
3. Sıradaki yolcu kuyruktan çıkarılır ve kara listede aranır.
4. Bagajdaki tehlikeli eşyalar yığına eklenir ve alarm verilir.
5. Rapor ekranda gösterilir ve `rapor.csv` dosyasına kaydedilir.

## Çalıştırma

Python 3 yeterli, ek paket gerekmez.

```bash
cd bagajşekli/bagajseklilan
python main.py
```
