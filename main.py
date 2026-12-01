import os

def rename_files(folder_path, prefix):
    """Переименовывает все файлы в папке, добавляя префикс"""
    if not os.path.exists(folder_path):
        print("Ошибка: такой папки не существует!")
        return

    # Получаем список файлов в папке
    files = os.listdir(folder_path)
    
    count = 0
    for filename in files:
        old_path = os.path.join(folder_path, filename)
        
        # Пропускаем папки (переименовываем только файлы)
        if os.path.isdir(old_path):
            continue

        # Формируем новое имя: префикс + старое имя
        new_filename = prefix + filename
        new_path = os.path.join(folder_path, new_filename)

        # Переименовываем
        os.rename(old_path, new_path)
        print(f"Готово: {filename} -> {new_filename}")
        count += 1

    print(f"\nВсего переименовано файлов: {count}")

def rename_files(folder_path, prefix):
    """Переименовывает все файлы в папке, добавляя префикс"""
    if not os.path.exists(folder_path):
        print("Ошибка: такой папки не существует!")
        return

    files = os.listdir(folder_path)
    
    # Сначала собираем список того, что будем делать
    files_to_rename = []
    for filename in files:
        old_path = os.path.join(folder_path, filename)
        if os.path.isdir(old_path):
            continue  # Пропускаем папки
        new_filename = prefix + filename
        files_to_rename.append((filename, new_filename, old_path, os.path.join(folder_path, new_filename)))

    if not files_to_rename:
        print("В папке нет файлов для переименования.")
        return

    # Показываем предпросмотр
    print("\n=== ПРЕДПРОСМОТР ===")
    for old_name, new_name, _, _ in files_to_rename:
        print(f"{old_name}  ->  {new_name}")
    
    # Спрашиваем разрешение
    confirm = input("\nПрименить изменения? (y/n): ")
    if confirm.lower() != 'y':
        print("Отменено. Файлы не изменены.")
        return

    # Применяем изменения
    count = 0
    for old_name, new_name, old_path, new_path in files_to_rename:
        os.rename(old_path, new_path)
        count += 1

    print(f"\nГотово! Успешно переименовано файлов: {count}")


if __name__ == "__main__":
    print("=== Утилита для переименования файлов ===")
    target_folder = input("Введите путь к папке (например, C:\\photos): ")
    user_prefix = input("Введите префикс (что добавить в начало имени): ")
    
    rename_files(target_folder, user_prefix)