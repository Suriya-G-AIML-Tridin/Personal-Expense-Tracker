import os

DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")


def get_file_path(filename):
    os.makedirs(DATA_FOLDER, exist_ok=True)
    return os.path.join(DATA_FOLDER, filename)


def read_file(filename):
    records = []
    path = get_file_path(filename)

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    records.append(line.split("|"))
    except FileNotFoundError:
        pass

    return records


def save_file(filename, record):
    path = get_file_path(filename)
    clean_record = [str(value).replace("|", "/").replace("\n", " ") for value in record]

    with open(path, "a", encoding="utf-8") as file:
        file.write("|".join(clean_record) + "\n")


def update_file(filename, records):
    path = get_file_path(filename)

    with open(path, "w", encoding="utf-8") as file:
        for record in records:
            clean_record = [str(value).replace("|", "/").replace("\n", " ") for value in record]
            file.write("|".join(clean_record) + "\n")
