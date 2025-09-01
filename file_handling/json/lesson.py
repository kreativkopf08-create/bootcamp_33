"""JavaScript Object Notation"""
import json

# json.loads() преобразует JSON -> Python-объект (Десериализация)

# json_str = '{"name": "ALice", "age":25}'
# data = json.loads(json_str)
# print(data)
# print(type(data))
# print(type(json_str))

# json.dumps() преобразует Python-объект -> JSON (Сериализация)
# data = {"name":"Bob","is_active": True}
# json_str = json.dumps(data)
# print(json_str)
# print(type(json_str))





# homework

data = '{"name":"Sanzhar","age":17,"city":"Berlin"}'
python_dict = json.loads(data)

with open('info.json',"w", encoding='utf-8') as new_python:
    json.dump(python_dict, new_python, ensure_ascii=False, indent=4)
