from utils import clean_list
import random


def read_data(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = f.readlines()

    cleaned_data = clean_list(data)
    return random.choice(cleaned_data)
