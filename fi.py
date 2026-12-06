my_list = [1, 2, 2, 3, 3, 3, 4, 4]
my_tuple = {}
for i in my_list :
    if i in my_tuple :
        my_tuple[i] += 1
    else : 
        my_tuple[i] = 1
        
        
print(my_tuple)


from collections import Counter
my_list = [1, 2, 3, 3, 6, 7, 5, 7, 4, 3, 2, 5, 6]
my_tuple2 = Counter(my_list)
print(my_tuple2)