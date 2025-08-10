import sys
import json
import os
import shutil

from solidity_parser import parser


def parse_solidity_contract(sol_path):
    with open(sol_path, "r") as f:
        source = f.read()
    
    try:
        ast = parser.parse(source)
        return ast
    except Exception as error:
        print('=======================================================')
        print('Error parsing file : ' + sol_path)
        print(error)
        print('=======================================================')
        return None



def list_all_files(folder_path):
    all_files = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            all_files.append(os.path.join(root, file))
    return all_files

def create_file_with_dirs(file_path):
    folder = os.path.dirname(file_path)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)

def delete_folder_if_exists(folder_path):
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        shutil.rmtree(folder_path)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 src/main.py <path to contracts root folder> ")
        sys.exit(1)
    sol_path = sys.argv[1]
    contracts_root_name=sys.argv[2]

    delete_folder_if_exists('output/')

    all_files = list_all_files(sol_path)
    processed_files = []

    for onefile in all_files:
        parsed = parse_solidity_contract(onefile)
        if parsed != None:
            file_without_ext = os.path.splitext(onefile)[0]
            trex_index = file_without_ext.find(contracts_root_name)
            if trex_index != -1:
                file_without_ext = file_without_ext[trex_index + 1:]  # remove leading slash
            
            path_to_output_json = 'output/' + file_without_ext + ".json"
            create_file_with_dirs(path_to_output_json)
            with open(path_to_output_json, "w") as f:
                json.dump(parsed, f, indent=2)
                processed_files.append(path_to_output_json)
        else:
            print("Ignored " + onefile)
    
    print('Done ' + str(len(processed_files)))
