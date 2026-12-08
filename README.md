# Ekstraksi Pesanan UMKM – Sprint 1

Proyek ini mengekstraksi informasi pesanan pelanggan dari pesan chat menjadi
JSON terstruktur, menggunakan API Mercury dari Inception Labs. Informasi yang
diekstraksi meliputi **nama produk**, **jumlah**, **alamat pengiriman**, dan
**catatan pesanan**.

## Prasyarat

- **Git** — untuk meng-clone repositori
- **Python 3.9+** — untuk menjalankan skrip
- **Kunci API Mercury** (`MERCURY_API_KEY`) — diperoleh dari Inception Labs

## Panduan Instalasi

### 1. Clone repositori

```bash
git clone <URL_REPOSITORI>
cd ekstraksi-pesanan-umkm-sprint1
```

Ganti `<URL_REPOSITORI>` dengan alamat repositori yang sesuai (misalnya
`https://github.com/username/ekstraksi-pesanan-umkm-sprint1.git`).

### 2. Buat dan aktifkan virtual environment (venv)

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

> Jika muncul error kebijakan eksekusi PowerShell, jalankan dulu:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**Windows (Command Prompt / cmd):**

```cmd
py -m venv .venv
.venv\Scripts\Activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Setelah aktivasi, akan muncul tanda `(.venv)` di awal prompt terminal.

### 3. Instal dependensi

```bash
pip install -r requirements.txt
```

### 4. Siapkan file `.env`

Salin file `.env.example` menjadi `.env`:

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux atau Windows (cmd):**

```bash
cp .env.example .env
```

Kemudian buka file `.env` dan isi nilai `MERCURY_API_KEY` dengan kunci API
kamu sendiri. **Jangan pernah** meng-commit, membagikan, atau mempublikasikan
file `.env` karena berisi kunci rahasia — file ini sudah otomatis
dikecualikan oleh `.gitignore`.

### 5. Jalankan program

```bash
python core.py
```

Setelah dijalankan, program akan meminta kamu memasukkan pesan chat pesanan.
Contoh:

```
Masukkan pesan chat pesanan: Saya mau pesan 2 pcs teh kotak, kirim ke Jl. Merdeka No. 10, tolong jangan diberi es batu.
```

Program kemudian mencetak hasil ekstraksi dalam format JSON.

## Struktur File

```
.
├── .env.example        # Contoh konfigurasi lingkungan (tanpa kunci asli)
├── .gitignore          # Daftar file yang dikecualikan dari git
├── core.py             # Skrip utama ekstraksi pesanan
├── requirements.txt    # Daftar dependensi Python
└── README.md           # Dokumentasi proyek ini
```

## Catatan

- Program membutuhkan koneksi internet untuk memanggil API Mercury.
- Pastikan `MERCURY_API_KEY` sudah terisi di `.env` sebelum menjalankan
  `core.py`; jika tidak, program akan memunculkan pesan error.
- Dependensi yang dibutuhkan: `requests` dan `python-dotenv` (tercantum di
  `requirements.txt`).