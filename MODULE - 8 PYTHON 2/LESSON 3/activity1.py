pasta = ("Pasta Arrabiata" , "Italian" , 20 , "Medium")
burrito = ("Veg Burrito" , "Mexican" , 45 , "Hard")
all_recipes = (pasta,burrito)
print("Recipe 1 :" , pasta)

print("Name : " , pasta[0] , "| Level : pasta[-1]")
print("Burrito time : " ,all_recipes[1][2])
print("Cuisine and minutes : ", pasta[1:3])

print("Pasta card : ")
for detail in pasta:
    print("-" , detail)

pasta_list = ["tomato","garlic","olive oil","chilli","garlic" ,"pasta"]
burrito_list =["rice","oregano","tomato","onion","species","garlic"]

pasta_item = set(pasta_list)
print("Pasta items : ",len(pasta_item),sorted(pasta_item))
burrito_item = set(burrito_list)
print("Burrito items : ",len(burrito_item),sorted(burrito_item))

extra = input ("Add one ingredient to the pasta:")
pasta_item.add(extra)
pasta_item.discard("chilli")
pasta_item.discard("basil")
print("Updated pasta items : ",sorted(pasta_item))

every_item = pasta_item.union(burrito_item)
shared = pasta_item.intersection(burrito_item)
only_pasta = pasta_item.difference(burrito_item)
not_shared = pasta_item.symmetric_difference(burrito_item)
print("Every item :",sorted(every_item))
print("Shared :" ,sorted(shared))
print("Only Pasta :" ,sorted(only_pasta))
print("Not Shared :" ,sorted(not_shared))

print("Is garlic in pasta?" , "garlic" in pasta_item)
print("Empty braces make a: ",type({}).__name__  ," | set() make a:",type(set()).__name__)
print("Shared with an empty set: ",pasta_item.intersection(set()))