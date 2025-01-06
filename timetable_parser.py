import json
from bs4 import BeautifulSoup

def extract_class_schedule(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            html_content = file.read()
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return []
    except Exception as e:
        print(f"Error reading the file: {e}")
        return []

    soup = BeautifulSoup(html_content, 'html.parser')
    courses = []
    
    course_containers = soup.find_all('div', id=lambda x: x and x.startswith('win0divDERIVED_REGFRM1_DESCR20'))

    for container in course_containers:
        course_info = {}
        
        title_div = container.find('td', class_='PAGROUPDIVIDER')
        if title_div:
            full_title = title_div.text.strip()
            if '-' in full_title:
                code, name = map(str.strip, full_title.split('-', 1))
                course_info['code'] = code
                course_info['name'] = name
            else:
                course_info['code'] = None
                course_info['name'] = full_title
                     
        details_tables = container.find_all('table', class_='PSLEVEL3GRID')
        components = {}
        
        for table in details_tables:
            headers = table.find_all('th')
            column_map = {header.get_text(strip=True): idx for idx, header in enumerate(headers)}
            
            if 'Component' not in column_map or 'Section' not in column_map:
                continue
            
            rows = table.find_all('tr')[1:]  
            for row in rows:
                cols = row.find_all('td')
                if len(cols) <= max(column_map.values()):
                    continue    
                component = cols[column_map['Component']].get_text(strip=True)
                section = cols[column_map['Section']].get_text(strip=True)      
                if component and section:
                    if component not in components:
                        components[component] = section

        course_info['components'] = components
        courses.append(course_info)
    return courses

def save_to_json(data, output_file):
    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4)
        print(f"Data successfully saved to {output_file}")
    except Exception as e:
        print(f"Error saving to JSON: {e}")

if __name__ == "__main__":
    input_file_path = "schedule.html"
    output_file_path = "schedule.json"
    
    class_schedule = extract_class_schedule(input_file_path)
    if class_schedule:
        save_to_json(class_schedule, output_file_path)
