BOOK_FILE = "books_data.txt"
ISSUE_FILE = "issued_books.txt"


def load_data(file_path):
    data = {}

    try:
        file = open(file_path, "r")
        lines = file.readlines()
        file.close()

        for line in lines:
            key, value = line.strip().split(":")
            data[key] = int(value)

    except:
        pass

    return data


def save_data(file_path, data):
    file = open(file_path, "w")

    for key, value in data.items():
        file.write(f"{key}:{value}\n")

    file.close()