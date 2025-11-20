import json
data = {
"name": "Joe Chen", 
"grade": 95, 
"tel": "0933123456" }
jsonfile = "Student.json"
with open("BigData/jsonfile.json", 'w') as fp:
    json.dump(data, fp, ensure_ascii=False, indent=4)