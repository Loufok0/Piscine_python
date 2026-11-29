ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}


#list
ft_list.append("World!")

#ft_tuple                       immutable collection
ft_tmp = list(ft_tuple)
ft_tmp[1] = "Switzerland!"
ft_tuple = tuple(ft_tmp)

#ft_set                         no duplicated values
ft_set.pop()
ft_set.add("Renens!")

#ft_dict
ft_dict.update({"Hello": "42Lausanne!"})



print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
