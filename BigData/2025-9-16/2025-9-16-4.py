import json
data = { 
"name": "Alice", "age": 25, 
"is_student": False, 
"subjects": ["Math", "Science"] }
json_str = json.dumps(data) # dict 轉成 str
print(json_str)
print(type(json_str))