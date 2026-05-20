from queue import Queue
import time
import random
# Створити чергу заявок
queue = Queue()
# Лічильник для унікальних номерів заявок
request_id = 1
def generate_request():
    global request_id
    # Створюємо заявку з унікальним ідентифікатором
    request = f"Request-{request_id}"
    queue.put(request)
    print(f"Створена нова заявка: {request}")
    request_id += 1
def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Обробка заявки: {request}")
    else:
        print("Черга порожня, заявок для обробки немає.")
def main():
    print("Запуск системи обробки заявок. Натисніть Ctrl+C для виходу.")
    try:
        while True:
            # Імітуємо надходження випадкової кількості заявок (0-3)
            for _ in range(random.randint(0, 3)):
                generate_request()
                time.sleep(0.1)
            # Обробляємо одну заявку
            process_request()
            
            # Невелика пауза між ітераціями
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nПрограма завершена користувачем.")
if __name__ == "__main__":
    main()