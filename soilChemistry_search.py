import os

def find_soil_chem_file(folder):
    soil_files = []
    for root, folders, files in os.walk(folder):
        for file_name in files:
            if "soilChemistry" in file_name:
                full_path = os.path.join(root, file_name)
                soil_files.append(full_path)
    return soil_files

if __name__ == "__main__":
    folder_path = '/Users/kr.is_qian/Desktop/UC Davis/Neon Project'  # main folder path
    result = find_soil_chem_file(folder_path)

    for file_path in result:
        print(file_path)
    print(f'Number of files: {len(result)}')
