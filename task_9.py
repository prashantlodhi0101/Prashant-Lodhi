'''Q9. Perform the following Set and Tuple operations: (2 Marks)
• Create a set of 5 programming languages (include 2 duplicates) — print to show uniqueness
• Create another set of 3 languages and perform: union, intersection, difference
• Create a tuple of 5 city names
• Count occurrences of a city, find its index, and check if a city exists in the tuple
• Try to modify the tuple and handle the error with a proper message'''

lan = {"python","java","c","c++","php","java","c"}
print(lan)
language = {"Hindi","English","Urdu"}
language.union()
print(language)
language.intersection()
print(language)
language.difference()
print(language)

#TUPLE

city = ("Bhopal","Indore","Pune","Goa","Mumbai")
print(city)
print(len(city))
print(city.index())