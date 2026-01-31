from random import random

random_value_list = [random()for _ in range(20)]

threshold_value = random()

sorted_values_list  = sorted(random_value_list)

matching_indices = []

for index, value in enumerate(random_value_list):
    if value >= threshold_value:
        matching_indices.append(index)

print("sorted values:", sorted_values_list)
print("Threshold value (x):", threshold_value)

if matching_indices:
    print("First matching index:", matching_indices[0])
else:
    print("No values greater than or equal to x were found.")

#DECIMAL POINTS,

#formatted_values = [f"{value:.2f}" for value in sorted_values_list]
#print("sorted Values:", sorted_values_list)
#print("Threshold value (x):", threshold_value)