def serialize_to_json_manual(data, indent_level=0):
    
    def escape_string(s):
        result = s.replace('\\', '\\\\').replace('"', '\\"')
        result = result.replace('\n', '\\n').replace('\t', '\\t')
        return f'"{result}"'

    indent_space = "    " * indent_level
    next_indent_space = "    " * (indent_level + 1)
    
    if isinstance(data, dict):
        items = []
        for key, value in data.items():
            json_key = escape_string(key)
            json_value = serialize_to_json_manual(value, indent_level + 1)
            
            items.append(f'{next_indent_space}{json_key}: {json_value}')
            
        content = ",\n".join(items)
        return f'{{\n{content}\n{indent_space}}}'
    
    elif isinstance(data, str):
        return escape_string(data)
        
    elif isinstance(data, (int, float)):
        return str(data)
    elif data is None:
        return "null"
    
    else:
        return f'"{str(data)}"'

schedule_data = {}
current_day = None
current_time = None

f = open("schedule.ini", 'r', encoding='utf-8')
lines = f.read().splitlines()

for line in lines:
    line = line.strip()

    if not line or line.startswith('#') or line.startswith(';'):
        continue

    if line.startswith('[') and line.endswith(']'):
        header = line[1:-1]
        
        separator = ' - '
        sep_index = -1
        for i in range(len(header) - len(separator) + 1):
            if header[i:i+len(separator)] == separator:
                sep_index = i
                break
        
        if sep_index != -1:
            current_day = header[:sep_index].strip()
            current_time = header[sep_index + len(separator):].strip()
            
            if current_day not in schedule_data:
                schedule_data[current_day] = {}
            if current_time not in schedule_data[current_day]:
                schedule_data[current_day][current_time] = {}
        else:
            current_day = None
            current_time = None
    
    elif current_day and current_time:
        eq_index = -1
        for i in range(len(line)):
            if line[i] == '=':
                eq_index = i
                break
        
        if eq_index != -1:
            key = line[:eq_index].strip()
            value = line[eq_index + 1:].strip()
            schedule_data[current_day][current_time][key] = value

data = schedule_data

print(serialize_to_json_manual(data, 0))

