from pyamf import sol
#import json

data = sol.load("saves/original/Feudalism_Save_1.sol")

#default
for key, value in data.items():
    print(f"{key:20} {type(value).__name__:8} {value!r}")

#json viewing
# default=str converts non-JSON types (like dates or custom AMF objects) into readable strings
#formatted_output = json.dumps(data, indent=4, default=str, sort_keys=True)
#print(formatted_output)




