import json
from utils import build_banner, load_presets, save_presets


def menu():
    print("\n=== NeonForge CLI ===")
    print("1. Render neon banner")
    print("2. Save preset")
    print("3. List presets")
    print("4. Exit")


def main():
    presets = load_presets()

    while True:
        menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            text = input("Enter text: ").strip()
            print("\n" + build_banner(text))
        elif choice == "2":
            name = input("Preset name: ").strip()
            value = input("Preset text: ").strip()
            presets[name] = value
            save_presets(presets)
            print("Preset saved.")
        elif choice == "3":
            if not presets:
                print("No presets found.")
            else:
                for key, value in presets.items():
                    print(f"- {key}: {value}")
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
