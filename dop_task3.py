def serialize_to_xml_manual(data):
    def escape_xml(text):
        text = text.replace('&', '&amp;')
        text = text.replace('<', '&lt;')
        text = text.replace('>', '&gt;')
        text = text.replace('"', '&quot;')
        text = text.replace("'", '&apos;')
        return text

    def clean_tag(tag_name):
        return tag_name.replace(' ', '_').replace(':', '').lower()

    xml_output = []
    xml_output.append('<?xml version="1.0" encoding="UTF-8"?>')
    xml_output.append('<schedule>')

    for day, classes in data.items():
        xml_output.append(f'  <day name="{escape_xml(day)}">')
        
        for time, details in classes.items():
            xml_output.append(f'    <class time="{escape_xml(time)}">')
            
            for key, value in details.items():
                tag_name = clean_tag(key)
                xml_output.append(f'      <{tag_name}>{escape_xml(value)}</{tag_name}>')
                
            xml_output.append('    </class>')
        xml_output.append('  </day>')
        
    xml_output.append('</schedule>')
    
    return "\n".join(xml_output)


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

print(serialize_to_xml_manual(data))