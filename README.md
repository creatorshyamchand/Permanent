# NumFindr V1

High-speed local search setup using **FastAPI**, **DuckDB**, and **Gradio** on Google Colab

## Files Included

1. **`Download File.py`** — Downloads `users_data.parquet` from the `Bruhletme/Lxfarari` dataset into `/content/data_store/users_data.parquet` using `huggingface_hub` + `hf_transfer`, and checks disk space.
2. **`Backend.py`** — Starts a thread-safe FastAPI + DuckDB server on `http://127.0.0.1:8000` with an `8GB` memory limit and a local Parquet view (`users_view`) for fast mobile number lookups.
3. **`NumFindr V1.py`** — Launches a mobile-friendly Gradio web UI (`share=True`) connected to `http://127.0.0.1:8000`, complete with input validation, `Search`, and `Clear` controls.




## How to Run (Step-by-Step in Google Colab)

Run the files strictly in order from **1 to 3**:

1. **Run `Download File.py`**
   - Run Download File.py wait till the file downloads, file size is 93GB

2. **Run `Backend.py`**
   - Copy and paste the Backend.py code
   - Starts the API server at `http://127.0.0.1:8000` (`/` and `/search/{mobile}` / `/search?mobile=...`).

3. **Run `NumFindr V1.py`**
   - Open the generated public `https://....gradio.live` link on mobile or desktop browser, enter a valid number (up to 10 digits, no spaces), and hit **Search**.

## Important Notes

- Keep the Colab runtime active while using the Gradio public link.
- Ensure enough free storage space is available in `/content` for the large Parquet dataset.
- Pass only valid numeric mobile inputs without extra spaces.
