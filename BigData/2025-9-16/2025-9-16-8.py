import json
import pickle
data2 = {"menu": {
"header": "SVG Viewer",
"items": [
{"id": "Open"},
{"id": "OpenNew", "label": "Open New"},
None,
{"id": "ZoomIn", "label": "Zoom In"},
{"id": "ZoomOut", "label": "Zoom Out"},
{"id": "OriginalView", "label": "Original View"},
None,
{"id": "Quality"},
{"id": "Pause"},
{"id": "Mute"},
None,
{"id": "Find", "label": "Find..."},
{"id": "FindAgain", "label": "Find Again"},
{"id": "Copy"},
{"id": "CopyAgain", "label": "Copy Again"},
{"id": "CopySVG", "label": "Copy SVG"},
{"id": "ViewSVG", "label": "View SVG"},
{"id": "ViewSource", "label": "View Source"},
{"id": "SaveAs", "label": "Save As"},
None,
{"id": "Help"},
{"id": "About", "label": "About Adobe CVG Viewer..."}
]
}}
'''
with open('BigData/data1.json', 'r') as f:
    data = json.load(f)
    print(type(data))  # dict
    print(data)
with open('BigData/data1.json', 'r') as f:
    data = f.read()
    print(type(data))  # str
    data1 = json.loads(data)
    print(type(data1))  # dict
    print(data1)
'''


with open('BigData/data2.pkl', 'wb') as f:
    pickle.dump(data2, f)
'''
with open('BigData/data2.pkl', 'rb') as f:
    data3 = pickle.load(f) #包辦讀取和反序列化
    print(type(data3))  # dict
    print(data3)
'''
with open('BigData/data2.pkl', 'rb') as f:
    data = f.read()
    print(type(data))  # bytes
    data4 = pickle.loads(data) #反序列化 
    print(type(data4))  # dict
    print(data4)
