schedule_data = {}
current_day = None
current_time = None

f = open("schedule.ini", 'r', encoding='utf-8')
lines = f.read().splitlines()

for line in lines:
    line = line.strip()

    # 1. Игнорируем пустые строки или комментарии (хотя их нет в примере)
    if not line or line.startswith('#') or line.startswith(';'):
        continue

    # 2. Проверяем, является ли строка заголовком секции
    if line.startswith('[') and line.endswith(']'):
        header = line[1:-1]
        
        # Ищем разделитель " - " вручную
        separator = ' - '
        sep_index = -1
        for i in range(len(header) - len(separator) + 1):
            if header[i:i+len(separator)] == separator:
                sep_index = i
                break
        
        if sep_index != -1:
            current_day = header[:sep_index].strip()
            current_time = header[sep_index + len(separator):].strip()
            
            # Создаем вложенные словари, если их еще нет
            if current_day not in schedule_data:
                schedule_data[current_day] = {}
            if current_time not in schedule_data[current_day]:
                schedule_data[current_day][current_time] = {}
        else:
            # Секция не в том формате, сбрасываем состояние
            current_day = None
            current_time = None
    
    # 3. Проверяем, является ли строка парой ключ-значение
    elif current_day and current_time:
        # Ищем разделитель "=" вручную
        eq_index = -1
        for i in range(len(line)):
            if line[i] == '=':
                eq_index = i
                break
        
        if eq_index != -1:
            key = line[:eq_index].strip()
            value = line[eq_index + 1:].strip()
            schedule_data[current_day][current_time][key] = value

parsed_data = schedule_data
print(parsed_data)
import json
print(json.dumps(parsed_data, indent=2, ensure_ascii=False))