import json

data = ""
with open("Users/keshav/cardekho_poc/table_columns.json","r") as file:
    data = json.load(file)

def camel_to_snake(s):
    import re
    s = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', s)
    s = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s).lower()
    return s

final_data  = {}

for i in data:
    cols = []
    for col_names in data[i]:
        snake_case_string = camel_to_snake(col_names)
        cols.append(snake_case_string)
    
    final_data[i] = cols

print(final_data)
with open("table_columns_2.json","w") as file:
    json.dump(final_data,file,indent=4)