# Belajar Fast API 

### Set up awal 

1. **Buat virtual envirotmen(lingkungan khusus)** 
    ```bash 
        python -m venv venv
    ```
2. **Aktivkan envirotmen** 
    ```bash 
        windows 
        venv\Scripts\activate

        Mac/Linuc
        source venv/bin/activate
    ```
3. **Install Fast API dan Uvicorn**
    ```bash 
    pip isntall fastapi
    pip isntall uvicorn 
    ```
4. **Structure Folder**
    ```bash 
        my_fastapi_app/
        ├── app/
        │   ├── main.py         # pintu utama masuk ke warung
        │   ├── routes/         # daftar menu, orang pesan lewat sini
        │   ├── models/         # aturan bentuk pesanan & hasil
        │   ├── services/       # dapur, tempat bikin jus
        └── requirements.txt    # daftar belanja bahan
    ```
5. **Jalankan project**
    ```bash 
        uvicorn main:app --reload
    ```
