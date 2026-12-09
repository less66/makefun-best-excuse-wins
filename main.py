import os

LINE = 'My laptop spent four hours stuck at 99% updating, then restarted just to show me a screen that read "told you so."'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
