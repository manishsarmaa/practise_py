# from loguru import logger

file_path = "data.txt"
unique_name = set()
try:
    with open(file_path, 'r') as file:
        file_contents = file.read().strip()
        if not file_contents:
            raise ValueError("File is empty it doesn't contain any data")  
        else:
            for line in file_contents.splitlines():
                if line.startswith("id,name,age,gender"):
                    continue
                parts = line.split(',')
                name = parts[1].strip('"')
                unique_name.add(name)
    print(f"Unique names in the file: {unique_name}")
except Exception as e:
    print(e)