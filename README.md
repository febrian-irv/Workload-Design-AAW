Nama: Febrian Irvansyah  
NPM: 2206083584

# Event-Driven dengan RabbitMQ

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run consumer (terminal 1)

```bash
python consumer.py
```

### 3. Run producer (terminal 2)

```bash
python producer.py
```

## Docs

### Endpoints

#### 1. POST /order — Asynchronous (Event-Driven)

Merupakan endpoint untuk pembuatan order secara asinkronus sehingga order akan langsung publish langsung ke RabbitMQ queue dan tidak menunggu proses lainnya seperti contohnya pengiriman email.

contoh command curl:

```bash
curl -X POST http://localhost:3000/order \
  -H "Content-Type: application/json" \
  -d '{"email": "febrian@email.com", "item": "Laptop", "quantity": 1, "price": 15000000}'
```

#### 2. Login (synchronous - request/response)

Merupakan endpoint untuk melakukan login dimana user harus menunggu validasi dan mendapat response.

contoh command curl:

```bash
curl -X POST http://localhost:3000/login \
  -H "Content-Type: application/json" \
  -d '{"email": "febrian@email.com", "password": "1234"}'
```

## Demonstrasi

### 1. Pengiriman event

![](images/1.png)

### 2. Penyimpanan Queue

![](images/2.png)
![](images/3.png)

### 3. Menerima Event secara Realtime

![](images/4.png)

## Jelaskan bagaimana mekanisme komunikasi asynchronous tersebut bekerja serta apa perbedaannya dengan komunikasi request–response biasa

Komunikasi asinkronus dilakukan dengan melakukan publish terhadap payload sudah diterima lalu response langsung direturn pada pengguna dengan masih terdapat proses dibelakang. Hal ini biasanya dilakukan untuk kasus seperti order karena user tidak perlu menunggu semua proses dibelakang order selesai untuk dapat lanjut. Berbeda dengan sinkronus seperti request-response biasa, proses ini biasa dilakukan dengan alasan adanya keperluan bagi user untuk mendapat hasil secara langsung setelah proses selesai, sehingga user perlu menunggu contohnya seperti kasus login.

Dari situ dapat disimpulkan perbedaannya:

1. Sinkronus itu tight coupling dimana user harus menunggu sedangkan asinkronus itu loose coupling.
2. Jika ditengah proses consumer down, sinkronus akan menggagalkan dan tidak menyimpan state sedangkan asinkronus event driven seperti rabbitMQ menyimpan statenya pada queue.

## AI Disclosure

AI (Claude Code) digunakan pada pembuatan tugas ini sebagai salah satu sumber informasi teknis, membantu merapikan, dan memberikan saran. Penentu implementasi akhir tetap dikerjakan oleh penulis sendiri.
