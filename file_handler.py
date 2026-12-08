import os
import csv

DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")


def get_file_path(filename):
    os.makedirs(DATA_FOLDER, exist_ok=True)
    return os.path.join(DATA_FOLDER, filename)


def read_file(filename):
    records = []
    path = get_file_path(filename)

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            records = [record for record in reader if record]

    except FileNotFoundError:
        pass

    return records


def save_file(filename, record):
    path = get_file_path(filename)


    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(record)


def update_file(filename, records):
    path = get_file_path(filename)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(records)