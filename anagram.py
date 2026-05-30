word1 = input("enter the word_1")
word2 = input("enter the word_2")


list1 = list(word1)
list2 = list(word2)


letofword1 = list1.sort()
letofword2 = list2.sort()


if letofword1 == letofword2:
    print("they are anagrams")
else:
    print("they aren't anagrams")
