import json
## Python 字典
python_dict = {
"Student A": {
"Student_id": 126,
"Name": "Jack",
"Score": 99,
"Friends": ["Tim", "Jen", "Cindy"]
},
"Student B":{
"Student_id": 128,
"Name": "Ken",
"Score": 98,
"Friends": ["Jack", "Jessy", "Cathy"]
}
}
print("Python Dict: ", python_dict)
print("Type: ", type(python_dict))
print("From Python Dict Transform To JSON Format")
print("JSON Format: ", json.dumps(python_dict))
print("Type: ", type(json.dumps(python_dict)))
## 存成JSON File
with open('BigData/test.json', 'w') as f:
    f.write(json.dumps(python_dict, indent=4)) #dict 轉成 str indent 參數是縮排