def super_function(name , *args , last_name = "Tripathi" , **kwargs):
    total = 0
    for items in kwargs.values():
        total += items
    return sum(args , total)

print(super_function(1,2,3,4,5,6,first = 10, second = 20,basket = 30))