import sys

from eset import EsetCfg
from gui import FilesSelectDialogWindow
from storages import StoragesList


def create_config(input_storages_list_file_name: str, input_cfg_file_name: str, output_cfg_file_name: str) -> None:
    storages_list = StoragesList()
    storages_list.load_storages_list(input_storages_list_file_name)

    eset_cfg = EsetCfg()
    eset_cfg.load_cfg(input_cfg_file_name)
    eset_cfg.get_storages_cfg()
    eset_cfg.clear_storages()
    eset_cfg.add_storages(storages_list)

    eset_cfg.save_cfg(output_cfg_file_name)
    print("Конфігурація успішно збережено.")

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    try:
        arg_input_storages_list_file_name = sys.argv[1]
    except:
        arg_input_storages_list_file_name = ""

    try:
        arg_input_cfg_file_name = sys.argv[2]
    except:
        arg_input_cfg_file_name = ""
    try:
        arg_output_cfg_file_name = sys.argv[3]
    except:
        arg_output_cfg_file_name = ""

    if len(sys.argv) < 4:
        files_select_dialog = FilesSelectDialogWindow()
        files_select_dialog.set_value(arg_input_storages_list_file_name,arg_input_cfg_file_name,arg_output_cfg_file_name)
        files_select_dialog.mainloop()

        if not files_select_dialog.status:
            sys.exit(0)

        input_storages_list_file_name = files_select_dialog.input_storages_list_file_name
        input_cfg_file_name = files_select_dialog.input_cfg_file_name
        output_cfg_file_name = files_select_dialog.output_cfg_file_name
    else:
        input_storages_list_file_name = arg_input_storages_list_file_name
        input_cfg_file_name = arg_input_cfg_file_name
        output_cfg_file_name = arg_output_cfg_file_name

    create_config(input_storages_list_file_name,input_cfg_file_name,output_cfg_file_name)
