def is_anagram(str1:str,str2:str)->bool:

    if len(str1) != len(str2):
        return False

    char_count={}

    for char in str1:
        if char in char_count:
            char_count[char] += 1

        else:
            char_count[char] = 1

    for char in str2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False

    return True

if __name__ == '__main__':
    print(is_anagram("listen","boss"))

