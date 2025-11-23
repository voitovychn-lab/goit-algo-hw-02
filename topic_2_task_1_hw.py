from queue import Queue

queue = Queue()
counter = 1

def generate_request(counter, queue):
    request = f"Request #{counter}"
    queue.put(request)
    counter += 1
    return counter

def process_request(queue):
    if not queue.empty():
        request = queue.get()
        print(f"Обробляю {request}")
    else:
        print("Черга пуста")

while True:
    counter = generate_request(counter, queue)
    process_request(queue)

    action = input("Натисніть Enter для продовження або 'q' щоб вийти: ")
    if action == "q":
        print("Програма завершена.")
        break
