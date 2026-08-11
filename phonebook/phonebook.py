contact = {}

def add_contact():
    name = input("نام: ")
    phone = input("شماره تلفن: ")

    contact[name] = phone
    print("عملیات با موفقیت اضافه شد.")

def show_contacts():
    if not contact :
        print("دفترچه نلفن خالی است. ")
        return

    print("/n--- مخاطبین ---")
    for name, phone in contact.items():
     print(f"نام: {name} شماره: {phone}")

    def search_contact():
        name = input("نام مخاطب را وارد کنید")

        if name in contact :
            del contact[name]
            print("مخاطب خذف شد")
        else:
            print("مخاطب پیدا نشد")

while True:
    print("/n===== دفترچه تلفن =====")
    print("1. افزودن مخاطب")
    print("2. نمایش مخاطبین")
    print("3. جستجوی مخاطب")
    print("4. حذف مخاطب")
    print("5. خروج")

    choice = input("انتخاب شما: ")
    if choice == "1":
        add_contact()
    elif choice =="2":
     show_contacts()

    elif choice =="3":
     search_contacts()

    elif choice =="4":
     delete_contacts()

    elif choice == "5":
     print("برنامه بسته شد.")
    break 

else:
 print("گزینه نا معتبر است.")
    
