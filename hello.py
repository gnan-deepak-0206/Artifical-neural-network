
def palindrome_check() :
    input1 = input('Enter the 1st string : ')

    check = input1[::-1]

    if input1.lower() == check.lower() :
        print("It is a palindrome\n")
        return 1
    else :
        print("It is not a palindrome\n")
        return 0


def check_duplicate_items_in_list() :
    The_list = [1,1,2,2,3,3,4,4,5,5,5]
    seen = set()
    The_output = []
    for i in The_list :
        if i not in seen :
            seen.add(i)
            The_output.append(i)
    print(The_output)
    return The_output


def char_frequency() :
    str = "asddfg"
    dict1 = {}
    for ch in str :
        dict1[ch] = dict1.get(ch,0) + 1
    
    print(dict1)
    return dict1


def check_anagrams(str1, str2) :
    dict1 = {}
    dict2 = {}
    for ch in str1 :
        if ch not in dict1 :
            dict1[ch] = 1
        else :
            dict1[ch] += 1
    for ch in str2 :
        if ch not in dict2 :
            dict2[ch] = 1
        else :
            dict2[ch] += 1
    if dict1 == dict2 :
        print("The strings are anagrams\n")
    else :
        print("The strings are not anagrams\n")


str1 = 'asd@123'
str2 = '123@asd'
str3 = '123@fgh'

check_duplicate_items_in_list();
char_frequency();
check_anagrams(str1,str2);
check_anagrams(str2,str3);
check_anagrams(str1,str3);
