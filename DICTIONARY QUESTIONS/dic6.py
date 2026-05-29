dict_list = [{'Math': 90, 'Science': 92}, {'Math': 89, 'Science': 94}, {'Math': 92, 'Science': 88}]
science_values = [d['Science'] for d in dict_list]
math_values = [d['Math'] for d in dict_list]
print("Science values:", science_values)
print("Math values:", math_values)