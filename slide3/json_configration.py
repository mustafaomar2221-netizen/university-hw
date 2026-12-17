import json


def load_config():
    try:
        with open("config.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("config.json was not found. Using default settings.")
        return {
            "application_name": "Student Manager",
            "version": "1.0",
            "settings": {
                "display": {
                    "theme": "light",
                    "font_size": 14,
                },
                "language": "en",
                "notifications": True,
            },
        }


def save_config(config):
    with open("config.json", "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4, ensure_ascii=False)
        file.write("\n")


config = load_config()

print("Application:", config["application_name"])
print("Version:", config["version"])
print("Current theme:", config["settings"]["display"]["theme"])
print("Font size:", config["settings"]["display"]["font_size"])

config["settings"]["display"]["theme"] = "dark"

save_config(config)
print("Saved theme:", config["settings"]["display"]["theme"])