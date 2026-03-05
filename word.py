def match(words):
    c=0
    lst=[]

    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            c += 1
            lst.append(word)
        print("list of words with First and Last character same\n",lst)
        return c
    
count=match(['level', 'rty', 'madam', 'sus', 'math'])
print("Number of words : ",count)