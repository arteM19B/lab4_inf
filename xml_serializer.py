def serialize_to_xml_manual(data):
    """
    Сериализует словарь Python в XML-строку вручную, без библиотек.
    """
    # Вспомогательная функция для "очистки" строк для тегов
    def escape_xml(text):
        # Базовое экранирование спецсимволов
        text = text.replace('&', '&amp;')
        text = text.replace('<', '&lt;')
        text = text.replace('>', '&gt;')
        text = text.replace('"', '&quot;')
        text = text.replace("'", '&apos;')
        return text

    def clean_tag(tag_name):
        # XML-теги не могут содержать пробелы или двоеточия
        return tag_name.replace(' ', '_').replace(':', '').lower()

    xml_output = []
    xml_output.append('<?xml version="1.0" encoding="UTF-8"?>')
    xml_output.append('<schedule>')

    for day, classes in data.items():
        # Используем атрибут для хранения "чистого" имени дня
        xml_output.append(f'  <day name="{escape_xml(day)}">')
        
        for time, details in classes.items():
            # Используем атрибут для времени
            xml_output.append(f'    <class time="{escape_xml(time)}">')
            
            for key, value in details.items():
                tag_name = clean_tag(key)
                xml_output.append(f'      <{tag_name}>{escape_xml(value)}</{tag_name}>')
                
            xml_output.append('    </class>')
        xml_output.append('  </day>')
        
    xml_output.append('</schedule>')
    
    return "\n".join(xml_output)

if __name__ == "__main__":
    # --- Снова используем ручной парсер для получения данных ---
    def parse_ini_manual(file_path):
        schedule_data = {}
        current_day = None
        current_time = None
        try:
            with open(file_path, 'r', encoding='utf-8') as f: lines = f.read().splitlines()
        except FileNotFoundError: return None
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
    # --- Конец парсера ---

    print("--- Запуск ручного XML сериализатора (Пункт 10) ---")
    data_to_serialize = parse_ini_manual('schedule.ini')
    
    if data_to_serialize:
        xml_string = serialize_to_xml_manual(data_to_serialize)
        print("XML-сериализация прошла успешно. Результат:")
        print(xml_string)
        
        # Сохраняем в файл для проверки
        with open('schedule_output.xml', 'w', encoding='utf-8') as f:
            f.write(xml_string)
        print("\nРезультат сохранен в 'schedule_output.xml'")