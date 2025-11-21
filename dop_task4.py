import timeit
import configparser

def parse_ini_manual(file_path):
    schedule_data = {}
    current_day = None
    current_time = None

    with open(file_path, 'r', encoding='utf-8') as f: 
        lines = f.read().splitlines()
        
    for line in lines:
        line = line.strip()
        if not line: continue
        if line.startswith('[') and line.endswith(']'):
            header = line[1:-1]
            separator = ' - '
            sep_index = header.find(separator)
            if sep_index != -1:
                current_day = header[:sep_index].strip()
                current_time = header[sep_index + len(separator):].strip()
                if current_day not in schedule_data: schedule_data[current_day] = {}
                if current_time not in schedule_data[current_day]: schedule_data[current_day][current_time] = {}
            else: current_day, current_time = None, None
        elif current_day and current_time:
            eq_index = line.find('=')
            if eq_index != -1:
                key = line[:eq_index].strip()
                value = line[eq_index + 1:].strip()
                schedule_data[current_day][current_time][key] = value
    return schedule_data

def parse_with_library(file_path):
    parser = configparser.ConfigParser()
    parser.read(file_path, encoding='utf-8')
    
    schedule_data = {}
    for section in parser.sections():
        day, time = section.split(' - ', 1)
        if day not in schedule_data:
            schedule_data[day] = {}
        schedule_data[day][time] = dict(parser[section])
    return schedule_data

file = 'schedule.ini'
iterations = 100

def run_manual():
    parse_ini_manual(file)

def run_library():
    parse_with_library(file)

time_manual = timeit.timeit(run_manual, number=iterations)
time_library = timeit.timeit(run_library, number=iterations)

print(f"Ручной парсер:   {time_manual:.6f} секунд")
print(f"Библиотечный парсер: {time_library:.6f} секунд")

if time_library < time_manual:
    print(f"Библиотечный парсер быстрее в {time_manual / time_library:.2f} раз")
else:
    print(f"Ручной парсер быстрее в {time_library / time_manual:.2f} раз")