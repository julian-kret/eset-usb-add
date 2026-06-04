import os
import tkinter as tk
from tkinter import filedialog as fd, messagebox


class FilesSelectDialogWindow(tk.Tk):
    def __init__(self):
        self.status = False
        self.input_storages_list_file_name = ""
        self.input_cfg_file_name = ""
        self.output_cfg_file_name = ""

        super().__init__()
        self.title("Додавання сховищ до ESET Smart Security")

        frame_csv = tk.Frame(self,borderwidth=1,relief="flat",padx=10,pady=10)
        label_csv = tk.Label(frame_csv,text="Список сховищ (csv):")
        label_csv.pack()
        self.enter_csv = tk.Entry(frame_csv)
        self.enter_csv.pack(side='left')
        button_csv = tk.Button(frame_csv,text="Вибрати",command=lambda: self.enter_csv.insert(0,fd.askopenfilename(title="Select CSV file",filetypes=(("CSV files","*.csv"),))) )
        button_csv.pack(side='left')
        frame_csv.pack()

        frame_input_xml = tk.Frame(self,borderwidth=1,relief="flat",padx=10,pady=10)
        label_input_xml = tk.Label(frame_input_xml,text="Початкова конфігурація ESET (xml):")
        label_input_xml.pack()
        self.enter_input_xml = tk.Entry(frame_input_xml)
        self.enter_input_xml.pack(side='left')
        button_input_xml = tk.Button(frame_input_xml,text="Вибрати",command=lambda: self.enter_input_xml.insert(0,fd.askopenfilename(title="Select input",filetypes=(("XML files","*.xml"),))) )
        button_input_xml.pack(side='left')
        frame_input_xml.pack()

        frame_output_xml = tk.Frame(self,borderwidth=1,relief="flat",padx=10,pady=10)
        label_output_xml = tk.Label(frame_output_xml,text="Вихідна конфігурація ESET (xml):")
        label_output_xml.pack()
        self.enter_output_xml = tk.Entry(frame_output_xml)
        self.enter_output_xml.pack(side='left')
        button_output_xml = tk.Button(frame_output_xml,text="Вибрати",command=lambda: self.enter_output_xml.insert(0,fd.asksaveasfilename(title="Select input",filetypes=(("XML files","*.xml"),))) )
        button_output_xml.pack(side='left')
        frame_output_xml.pack()

        ok_cancel_frame = tk.Frame(self,borderwidth=1,relief="flat",padx=10,pady=10)
        button_ok = tk.Button(ok_cancel_frame,text="OK",command=self.action_ok)
        button_ok.pack(side='left')
        button_cancel = tk.Button(ok_cancel_frame,text="Закрити",command=self.action_cancel)
        button_cancel.pack(side='left')
        ok_cancel_frame.pack()


        self.attributes('-topmost', True)


    def set_value(self,input_storages_list_file_name,arg_input_cfg_file_name,arg_output_cfg_file_name):
        self.input_storages_list_file_name = input_storages_list_file_name
        self.input_cfg_file_name = arg_input_cfg_file_name
        self.output_cfg_file_name = arg_output_cfg_file_name

        self.enter_csv.insert(0,self.input_storages_list_file_name)
        self.enter_input_xml.insert(0, self.input_cfg_file_name)
        self.enter_output_xml.insert(0, self.output_cfg_file_name)

    def update_value(self):
        self.input_storages_list_file_name = self.enter_csv.get()
        self.input_cfg_file_name = self.enter_input_xml.get()
        self.output_cfg_file_name = self.enter_output_xml.get()

    def check_form_values(self):
        self.update_value() # Ensure internal variables are updated

        if not self.input_storages_list_file_name:
            messagebox.showerror("Помилка", "Будь ласка, оберіть CSV-файл зі списком сховищ.")
            return False
        if not self.input_cfg_file_name:
            messagebox.showerror("Помилка", "Будь ласка, оберіть вхідний XML-файл конфігурації ESET.")
            return False
        if not self.output_cfg_file_name:
            messagebox.showerror("Помилка", "Будь ласка, оберіть вихідний XML-файл для збереження нової конфігурації.")
            return False

        if not os.path.exists(self.input_storages_list_file_name):
            messagebox.showerror("Помилка", f"CSV-файл '{self.input_storages_list_file_name}' не знайдено.")
            return False
        if not os.path.exists(self.input_cfg_file_name):
            messagebox.showerror("Помилка", f"Вхідний XML-файл '{self.input_cfg_file_name}' не знайдено.")
            return False
        
        return True

    def action_ok(self):
        if self.check_form_values():
            self.destroy()
            self.status = True
        else:
            self.status = False  # Keep status False if validation fails

    def action_cancel(self):
        self.destroy()
        self.status = False

