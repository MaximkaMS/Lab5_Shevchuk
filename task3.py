import json

filename = "group_list.json"

try:
    with open(filename, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
    
    print("Зчитані дані з файлу:")
    print("-" * 40)
    
    for surname, info in loaded_data.items():
        # info[0] - ім'я, info[1] - по батькові, info[2] - рік
        print(f"Студент: {surname} {info[0]} {info[1]}, {info[2]} р.н.")
        
except FileNotFoundError:
    print(f"Файл {filename} не знайдено. Спочатку запустіть task2.py")