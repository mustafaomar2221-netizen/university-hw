filename = input("Enter the filename: ").strip()

try:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

except FileNotFoundError:
    print(f"File not found: {filename}")
except PermissionError:
    print(f"You do not have permission to read: {filename}")
except UnicodeDecodeError:
    print("This file could not be read as UTF-8 text.")
except OSError as error:
    print(f"Could not read the file: {error}")
else:
    print("File content:")
    print(content)