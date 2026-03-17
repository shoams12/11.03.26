# If a key appears in only one dictionary, add it normally
# If the same key appears in both dictionaries, choose the value with the longer string
# If both strings have the same length, keep the value from the first dictionary

def merge_two_dictionaries(dict1: dict, dict2: dict) -> dict:
    dict3 = {}
    for key in dict1.keys():
        if key in dict2.keys():
            if len(dict1[key]) >= len(dict2[key]):
                dict3[key] = dict1[key]
            else:
                dict3[key] = dict2[key]
        else:
            dict3[key] = dict1[key]

    for key in dict2.keys():
        if key not in dict3.keys():
            dict3[key] = dict2[key]
    return dict3


dict1 = {
    "name": "Dan",
    "city": "Tel Aviv",
    "job": "Dev"
}

dict2 = {
    "name": "Daniel",
    "city": "TA",
    "country": "Israel"
}
print(merge_two_dictionaries(dict1, dict2))
