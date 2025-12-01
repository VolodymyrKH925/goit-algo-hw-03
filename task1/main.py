import sys
from pathlib import Path
import shutil

def copy_files_recursively(src_dir: Path, dest_dir: Path):
    try:
        for item in src_dir.iterdir():
            if item.is_dir():
                copy_files_recursively(item, dest_dir)
            else:
                # Отримати розширення файлу (без крапки)
                ext = item.suffix.lower().lstrip('.')
                if ext == '':
                    ext = 'no_ext'   # Щоб файли без розширення не губилися

                ext_folder = dest_dir / ext
                ext_folder.mkdir(parents=True, exist_ok=True)

                shutil.copy2(item, ext_folder / item.name)

    except Exception as e:
        print(f"[ERROR] Не вдалося обробити {src_dir}: {e}")


def main():
    if len(sys.argv) < 2:
        print("Вкажіть шлях до вихідної директорії.")
        print("Приклад: python3 main.py /path/to/src /path/to/dist")
        sys.exit(1)

    src_path = Path(sys.argv[1])
    dest_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")

    if not src_path.exists() or not src_path.is_dir():
        print("Помилка: вихідна директорія не існує або не є директорією.")
        sys.exit(1)
    
    dest_path.mkdir(parents=True, exist_ok=True)

    copy_files_recursively(src_path, dest_path)

    print(f"Готово! Файли скопійовано в: {dest_path.resolve()}")


if __name__ == "__main__":
    main()
