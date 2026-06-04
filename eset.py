import sys
import xml.etree.ElementTree as ElementTree

class EsetCfg:
    class Numbers:
        def __init__(self):
            self.number = 0

        def __iter__(self):
            self.number = 0
            return self

        def __next__(self):
            self.number += 1
            return self.number

    def __init__(self):
        self.cfg = None
        self.storages_cfg = None

    def clear_storages(self):
        if self.storages_cfg is not None:
            for child in list(self.storages_cfg):
                self.storages_cfg.remove(child)

    def load_cfg(self, input_cfg_file_name):
        try:
            self.cfg = ElementTree.parse(input_cfg_file_name)
        except FileNotFoundError:
            print(f"Помилка: XML-файл '{input_cfg_file_name}' не знайдено.")
            sys.exit(1)
        except ElementTree.ParseError:
            print(f"Помилка: Не вдалося прочитати XML '{input_cfg_file_name}'. Можливо, файл пошкоджений.")
            sys.exit(1)
        except Exception as e:
            print(f"Непередбачена помилка при завантаженні XML: {e}")
            sys.exit(1)

    def save_cfg(self, output_cfg_file_name):
        if self.cfg is not None:
            try:
                # indent is available in Python 3.9+
                if sys.version_info >= (3, 9):
                    ElementTree.indent(self.cfg, space=" ", level=0)
                self.cfg.write(output_cfg_file_name, encoding='utf-8', xml_declaration=True)
            except Exception as e:
                print(f"Помилка при збереженні файлу '{output_cfg_file_name}': {e}")
                sys.exit(1)

    def get_storages_cfg(self):
        if self.cfg is not None:
            root = self.cfg.getroot()
            self.storages_cfg = root.find("./PRODUCT[@NAME='endpoint']/ITEM[@NAME='plugins']/ITEM[@NAME='01000e00']/ITEM[@NAME='settings']/ITEM[@NAME='rules']")
            if self.storages_cfg is None:
                print("Помилка: Не вдалося знайти потрібну гілку конфігурації в XML.")
                sys.exit(1)

    @staticmethod
    def create_storage_node(number:int, name:str, serial_id:str, event:str= '0', action="0"):
        item = ElementTree.Element("ITEM", {"NAME": str(number)})
        ElementTree.SubElement(item, "NODE", {"NAME": "name", "TYPE": "string", "VALUE": name})
        ElementTree.SubElement(item, "NODE", {"NAME": "enabled", "TYPE": "number", "VALUE": "1"})
        ElementTree.SubElement(item, "NODE", {"NAME": "event", "TYPE": "number", "VALUE": event})
        ElementTree.SubElement(item, "NODE", {"NAME": "action", "TYPE": "number", "VALUE": action})
        ElementTree.SubElement(item, "NODE", {"NAME": "severity", "TYPE": "number", "VALUE": "0"})
        ElementTree.SubElement(item, "NODE", {"NAME": "criteria", "TYPE": "number", "VALUE": "1"})
        ElementTree.SubElement(item, "ITEM", {"NAME": "userIDList", "DELETE": "1"})
        ElementTree.SubElement(item, "ITEM", {"NAME": "ProcessList", "DELETE": "1"})
        ElementTree.SubElement(item, "NODE", {"NAME": "vendor", "TYPE": "string", "VALUE": ""})
        ElementTree.SubElement(item, "NODE", {"NAME": "model", "TYPE": "string", "VALUE": ""})
        ElementTree.SubElement(item, "NODE", {"NAME": "serial", "TYPE": "string", "VALUE": serial_id})
        ElementTree.SubElement(item, "NODE", {"NAME": "groupGuid", "TYPE": "string", "VALUE": ""})
        ElementTree.SubElement(item, "NODE", {"NAME": "timeslotId", "TYPE": "string", "VALUE": ""})
        ElementTree.SubElement(item, "NODE", {"NAME": "notifyUser", "TYPE": "number", "VALUE": "1"})
        return item

    def add_storage_node(self,storage_node):
        if self.storages_cfg is not None:
            self.storages_cfg.append(storage_node)

    def add_storage(self,number:int,name:str,serial_id:str,event:str='0',action="0"):
        self.add_storage_node(self.create_storage_node(number,name,serial_id,event,action))

    def add_storages(self,storages_list):
        storages_list.storages.sort(key=lambda x: x.storage_name)

        number = iter(self.Numbers())
        for storage in storages_list.storages:
            self.add_storage(next(number), storage.storage_name, storage.storage_serial_id)

        self.add_storage(next(number), 'Scanners', '','6',"0")
        self.add_storage(next(number), 'Printers', '','2',"0")
        self.add_storage(next(number), 'Deny All', '','C8',"1")
