from pywinauto.application import Application
import threading
import time

# Полный путь к exe
APP_PATH = r"ColorSorter.exe"
INSTANCES = 10  # Количество запуско
DELAY_BETWEEN_STARTS = 1  # Задержка задержка между запусками в сек

def launch_and_sort(instance_id):
    try:
        app = Application(backend="win32").start(APP_PATH)
        dlg = app.window(title_re="Сортировка цветов.*")
        dlg.wait('visible', timeout=5)

        print(f"[{instance_id}] Окно найдено")

        # Поиск поля ввода (первое поле Edit)
        input_box = dlg.child_window(class_name="Edit", found_index=0)
        input_box.set_edit_text("С К З")

        # ПОиск нопки кнопку "Сортировать"
        sort_button = dlg.child_window(title="Сортировать")
        time.sleep(0.2)
        sort_button.click_input()

        print(f"[{instance_id}] Сортировка выполнена")

        # Можно закрыть
        time.sleep(1)
        dlg.close()
    except Exception as e:
        print(f"[{instance_id}] Ошибка: {e}")

# Основной запуск
if __name__ == "__main__":
    print(f" Запускаем {INSTANCES} копий приложения...")
    threads = []

    for i in range(INSTANCES):
        t = threading.Thread(target=launch_and_sort, args=(i,))
        t.start()
        threads.append(t)
        time.sleep(DELAY_BETWEEN_STARTS)

