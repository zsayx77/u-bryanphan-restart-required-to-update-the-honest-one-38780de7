import os

LINE = "Restart Required to Install Updates: in 60 seconds we'll delete your 40 unsaved tabs and the 2:47 AM presentation due at 9. We waited until now to ask. You're welcome."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
