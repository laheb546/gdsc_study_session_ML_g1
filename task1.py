import numpy as np

numbers_list = [5, 9, 13, 20, 22]
numbers_array = np.array(numbers_list)
mean_value = np.mean(numbers_array)
max_value = np.max(numbers_array)
sum_value = np.sum(numbers_array)

print("Original List:", numbers_list)
print("Numpy Array:", numbers_array)
print(f"Mean: {mean_value}")
print(f"Maximum Value: {max_value}")
print(f"Sum: {sum_value}")
