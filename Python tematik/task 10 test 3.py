def sorted_dict(dictionary):
    new_dict = {}
    values = list(dictionary.values())
    values.sort()
    
    for i in values:
        for key, value in dictionary.items():
            if value ==i and key not in new_dict:
                new_dict[key] = value
                break
    return new_dict

print(sorted_dict({"apple": 12, "garun":56, "a": 1}))