"""Simple expense tracker with JSON storage."""
import json
from pathlib import Path

FILE = Path("expenses.json")

def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []

def save(items):
    FILE.write_text(json.dumps(items, indent=2))

def add_expense(name, amount):
    items = load()
    items.append({"name": name, "amount": float(amount)})
    save(items)
    return items

if __name__ == "__main__":
    while True:
        print("\n1. Add expense  2. View expenses  3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense(input("Name: "), input("Amount: "))
            print("Saved!")
        elif choice == "2":
            items = load()
            for item in items:
                print(f"- {item['name']}: {item['amount']:.2f}")
            print("Total:", sum(i["amount"] for i in items))
        elif choice == "3":
            break
