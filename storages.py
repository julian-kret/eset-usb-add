import csv
import sys
from eset import EsetCfg

class StoragesList:
    class Storage:
        def __init__(self, storage_name, storage_serial_id):
            self.storage_name: str = storage_name
            self.storage_serial_id: str = storage_serial_id

    def __init__(self):
        self.storages:list[StoragesList.Storage]=[]

    def load_storages_list(self, input_storages_list_file_name):
        try:
            with open(input_storages_list_file_name, mode='r', encoding='utf-8') as f:
                reader = csv.reader(f, delimiter=';')
                for row in reader:
                    if len(row) >= 2:
                        self.storages.append(self.Storage(row[0], row[1]))
        except FileNotFoundError:
            print(f"Помилка: CSV-файл '{input_storages_list_file_name}' не знайдено.")
            sys.exit(1)
        except Exception as e:
            print(f"Помилка при читанні CSV-файлу: {e}")
            sys.exit(1)

