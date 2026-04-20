def my_dict(dc):
    items = list(dc.items())
    items.sort(key=lambda x: x[1])
    neww_dict = {}
    for key, value in items:
        neww_dict[key] = value
        
    return neww_dict

dc = {"a": 6, "b": 5, "c": 12}
print(my_dict(dc))
