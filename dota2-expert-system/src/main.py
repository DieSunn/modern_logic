# Запуск GUI по умолчанию; оставлен CLI-резерв
import sys

def run_cli():
    # fallback: импорт старого CLI из engine если нужно — упрощённо показываем подсказку
    print("Запуск в режиме CLI не реализован в этой сборке. Запустите GUI (по умолчанию).")

if __name__ == "__main__":
    # Попытаться запустить GUI
    try:
        from gui import start_gui
        start_gui()
    except Exception as e:
        print(f"Не удалось запустить GUI: {e}", file=sys.stderr)
        run_cli()