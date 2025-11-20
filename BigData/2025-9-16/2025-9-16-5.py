import json

jsonfile = "Student.json"
with open("BigData/jsonfile.json", 'r') as fp:
    data = json.load(fp)    
print(type(data))   #dict
json_str = json.dumps(data)  #dict 轉成 str
print(type(json_str))      #str
print(json_str) 

'''
data = {
"name": "Joe Chen", 
"grade": 95, 
"tel": "0933123456" }
print(type(data))   #dict
json_str = json.dumps(data)     #dict 轉成 str
print(type(json_str))      #str
print(json_str)
data2 = json.loads(json_str)   #把json字串轉成Python Dict
print(type(data2))   #dict
print(data2)
'''