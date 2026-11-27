!pip install -q huggingface_hub hf_transfer

import os
from huggingface_hub import hf_hub_download

os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"

REPO_ID = "Bruhletme/Lxfarari"
FILENAME = "users_data.parquet"
SAVE_DIR = "/content/data_store"

os.makedirs(SAVE_DIR, exist_ok=True)

file_path = hf_hub_download(
    repo_id=REPO_ID,
    filename=FILENAME,
    repo_type="dataset",
    local_dir=SAVE_DIR,
)

print("Downloaded at:", file_path)
!ls -lh "{file_path}"
!df -h /content