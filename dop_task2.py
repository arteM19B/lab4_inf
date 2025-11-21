import configparser
import json

config = configparser.ConfigParser()

config.optionxform = str

config.read('schedule.ini', encoding='utf-8')

schedule_data = {}

for section in config.sections():
    parts = section.split(' - ', 1)
    
    if len(parts) > 1:
        day = parts[0].strip()
        time_info = parts[1].strip()
        
        if day not in schedule_data:
            schedule_data[day] = {}
            
        schedule_data[day][time_info] = dict(config[section])

print(schedule_data)

with open('schedule_lib.json', 'w', encoding='utf-8') as f:
    json_output = json.dumps(schedule_data, indent=4, ensure_ascii=False)
    print(json_output)
    f.write(json_output)