from AVLTree import AVLTree
import time
import random


with open('numbers.txt', 'r') as f:
    data_from_file = [int(line.strip()) for line in f]

data = data_from_file 

insert_times, insert_ops = [], []
search_times, search_ops = [], []
delete_times, delete_ops = [], []

tree = AVLTree()

for val in data:
    start = time.perf_counter()
    ops = tree.insert(val)
    end = time.perf_counter()
    insert_times.append(end - start)
    insert_ops.append(ops)

search_sample = random.sample(data, 100)

for val in search_sample:
    start = time.perf_counter()
    _, ops = tree.search(val)
    end = time.perf_counter()
    search_times.append(end - start)
    search_ops.append(ops)

delete_sample = random.sample(data, 1000)

for val in delete_sample:
    start = time.perf_counter()
    ops = tree.delete(val)
    end = time.perf_counter()
    delete_times.append(end - start)
    delete_ops.append(ops) 

avg_insert_time = sum(insert_times) / len(insert_times)
avg_insert_ops  = sum(insert_ops) / len(insert_ops)
avg_search_time = sum(search_times) / len(search_times)
avg_search_ops  = sum(search_ops) / len(search_ops)
avg_delete_time = sum(delete_times) / len(delete_times)
avg_delete_ops  = sum(delete_ops) / len(delete_ops)

print("СРЕДНИЕ ЗНАЧЕНИЯ")
print(f"Вставка: время = {avg_insert_time:.6f} с, "
      f"операции = {avg_insert_ops:.1f}")
print(f"Поиск:   время = {avg_search_time:.6f} с, "
      f"операции = {avg_search_ops:.1f}")
print(f"Удаление: время = {avg_delete_time:.6f} с, "
      f"операции = {avg_delete_ops:.1f}")


total_insert_time = sum(insert_times)
total_search_time = sum(search_times)
total_delete_time = sum(delete_times)

total_insert_ops = sum(insert_ops)
total_search_ops = sum(search_ops)
total_delete_ops = sum(delete_ops)

print("ОБЩИЕ ЗНАЧЕНИЯ")
print(f"Вставка: общее время = {total_insert_time:.6f} с, "
      f"всего операций = {total_insert_ops}")
print(f"Поиск:   общее время = {total_search_time:.6f} с, "
      f"всего операций = {total_search_ops}")
print(f"Удаление: общее время = {total_delete_time:.6f} с, "
      f"всего операций = {total_delete_ops}")

total_time = total_insert_time + total_search_time + total_delete_time
total_ops = total_insert_ops + total_search_ops + total_delete_ops
print(f"\nИТОГО: время = {total_time:.6f} с, операций = {total_ops}")
