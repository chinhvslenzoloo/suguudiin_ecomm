import json, os

FILE = "store.json"

# === 1. Өгөгдөл унших функц ===
def load_data():
    if not os.path.exists(FILE):
        return {"categories": [], "products": [], "cart": []}
    with open(FILE, "r", encoding="utf-8") as f:
        # 🧩 Энд кодоо нөхөж бич — JSON файл уншина
        pass

# === 2. Өгөгдөл хадгалах функц ===
def save_data(data):
    # 🧩 Энд кодоо нөхөж бич — JSON файлд бичнэ
    pass


# === 3. Ангиллууд харуулах функц ===
def show_categories(data):
    print("\n📂 Ангиллууд:")
    # 🧩 Энд давталт ашиглан бүх category-г хэвлэ
    pass


# === 4. Бараанууд харуулах функц ===
def show_products(data):
    print("\n🛍️ Бараанууд:")
    # 🧩 Бүх product-ийг id, нэр, үнэ, category-гаар харуул
    pass


# === 5. Сагсанд бараа нэмэх функц ===
def add_to_cart(data):
    show_products(data)
    pid = int(input("\nХудалдаж авах барааны ID: "))
    # 🧩 Сонгосон id-тэй барааг хай
    # product = next((p for p in data["products"] if ...), None)
    # Хэрвээ олдвол cart-д нэмээд хадгал
    pass


# === 6. Сагс харах функц ===
def view_cart(data):
    print("\n🛒 Таны сагс:")
    total = 0
    # 🧩 Давталт ашиглан сагсны бараануудыг харуул
    # Нийт үнийг тооцоол
    pass


# === 7. Худалдан авах функц ===
def checkout(data):
    if not data["cart"]:
        print("Сагс хоосон байна!")
        return
    view_cart(data)
    confirm = input("Худалдан авах уу? (y/n): ")
    if confirm.lower() == "y":
        # 🧩 Сагсыг хоослоод хадгал
        pass
    else:
        print("Цуцлагдлаа ❌")


# --------------------------
# 🏪 Үндсэн цэс
# --------------------------
data = load_data()

while True:
    print("\n=== MINI ECOMMERCE ===")
    print("1. Ангиллууд харах")
    print("2. Бараанууд харах")
    print("3. Сагсанд нэмэх")
    print("4. Сагс харах")
    print("5. Худалдан авах")
    print("6. Гарах")

    choice = input("→ ")

    if choice == "1":
        show_categories(data)
    elif choice == "2":
        show_products(data)
    elif choice == "3":
        add_to_cart(data)
    elif choice == "4":
        view_cart(data)
    elif choice == "5":
        checkout(data)
    elif choice == "6":
        break
    else:
        print("Буруу сонголт!")
