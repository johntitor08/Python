import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(BASE_DIR, "..", "data", "train.csv")
INDEX_FILE = os.path.join(BASE_DIR, "..", "index", "embeddings.tar.gz")
