def none_repeat(string):
    set1 = set(string)
    text = ''
    for i in set1:
        text += i
    return text
print(none_repeat("maaaaaama"))