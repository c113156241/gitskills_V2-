import json
## 讀取JSON檔
'''
with open('BigData/ccc.json', 'r') as file:
## 轉成Python Dict
    data = json.load(file)    
    print("data type is " + str(type(data)))
    print(data)
    print("\n")
    info = data["widget"]["debug"]
    print(info)
'''
with open('BigData/2025-9-16/ccc.json', 'r') as jsonFile:
    file =  jsonFile.read() 
    print(type(file))      #讀取的file是字串
    result = json.loads(file)      #loads() 讀取字串file
    print(type(result))    #轉成Python Dict字典
    for line in result:
        print(line, result[line])
