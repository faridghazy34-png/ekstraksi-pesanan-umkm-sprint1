import json
import os
import re
import time
from typing import Any
from dotenv import load_dotenv
import requests

load_dotenv()

REQUIRED_KEYS = [
    "nama_produk",
    "jumlah",
    "alamat_pengiriman",
    "catatan_pesanan",
]

SYSTEM_PROMPT = """
Anda adalah asisten ekstraksi pesanan UMKM via chat.
Tugas Anda adalah membaca pesan chat pelanggan dan mengubahnya menjadi JSON murni.

ATURAN MUTLAK:
1. Balas HANYA dengan JSON murni yang valid.
2. Jangan beri sapaan, penjelasan, atau tanda ```json di luar JSON.
3. Jika informasi tidak tertulis jelas pada pesan, isi dengan "Tidak Diketahui".
4. Jangan menebak atau mengarang data apa pun.
5. Selalu sertakan keempat kunci wajib di bawah ini.

FORMAT JSON WAJIB:
{
  "nama_produk": "string atau 'Tidak Diketahui'",
  "jumlah": "string atau 'Tidak Diketahui'",
  "alamat_pengiriman": "string atau 'Tidak Diketahui'",
  "catatan_pesanan": "string atau 'Tidak Diketahui'"
}
"""


def _bersihkan_json(teks: str) -> str:
  teks = teks.strip()
  teks = re.sub(r"^```(?:json)?\s*", "", teks, flags=re.IGNORECASE)
  teks = re.sub(r"\s*```$", "", teks)
  return teks.strip()


def ekstrak_pesanan(pesan_chat: str) -> dict[str, Any]:
  if not pesan_chat or not pesan_chat.strip():
    raise ValueError("Pesan chat tidak boleh kosong.")

  api_key = os.getenv("MERCURY_API_KEY")
  if not api_key:
    raise RuntimeError("MERCURY_API_KEY belum diisi di file .env.")

  model = os.getenv("MERCURY_MODEL", "mercury-coder-small")
  url = os.getenv(
      "MERCURY_BASE_URL", "[https://api.inceptionlabs.ai/v1/chat/completions](https://api.inceptionlabs.ai/v1/chat/completions)"
  )

  payload = {
      "model": model,
      "messages": [
          {"role": "system", "content": SYSTEM_PROMPT.strip()},
          {"role": "user", "content": pesan_chat.strip()},
      ],
      "temperature": 0.1,
  }

  headers = {
      "Content-Type": "application/json",
      "Authorization": f"Bearer {api_key}",
  }

  respon = None
  for percobaan in range(3):
    try:
      respon = requests.post(url, headers=headers, json=payload, timeout=45)
      if respon.status_code in (429, 500, 502, 503, 504) and percobaan < 2:
        time.sleep(2 * (percobaan + 1))
        continue
      respon.raise_for_status()
      break
    except requests.exceptions.Timeout:
      if percobaan == 2:
        raise
      time.sleep(2 * (percobaan + 1))

  data = respon.json()
  teks_keluaran = data["choices"][0]["message"]["content"]
  hasil = json.loads(_bersihkan_json(teks_keluaran))

  for kunci in REQUIRED_KEYS:
    if kunci not in hasil:
      raise ValueError(f"Kunci wajib hilang: {kunci}")

  return hasil


if __name__ == "__main__":
  teks_input = input("Masukkan pesan chat pesanan: ").strip()
  output_dict = ekstrak_pesanan(teks_input)
  print(json.dumps(output_dict, indent=2, ensure_ascii=False))