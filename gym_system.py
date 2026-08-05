import os
import time

# انشاء فانكشن مسح الشاشة
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# انشاء class ل اعضاء الجيم
class Member:
    def __init__(self, first_name, last_name, member_id, status):
        self.first_name = first_name
        self.last_name = last_name
        self.member_id = member_id
        self.status = status
    def display(self):
        print(f'First name: {self.first_name}')
        print(f'Last name: {self.last_name}')
        print(f'Membership ID: {self.member_id}')
        print(f'Status: {self.status}')

# انشاء فانكشن لاضافة object
def add_member(member_id):
    first_name = input('Enter your first name: ')
    last_name = input('Enter your last name: ')
    status = input('Enter your status (active/inactive) ,or click enter: ')
    status = "inactive" if not status else status
    return Member(first_name, last_name, member_id, status)

members = []

while True:
    print('\nWelcome to gym membership management....\n ')
    time.sleep(0.5)
    print('''1-add membership
    2-show all members
    3-search for members
    4-remove member
    5-Exit''')
    choice = input(' enter an action: ')
    
    if choice == '1':
        clear()
        # التاكد من عدم تكرار العضو
        loop_id = input("Enter member id to revision it before adding member: ")
        found = False
        for member in members:
            if member.member_id == loop_id:
                print(" Sorry this member already exists")
                found = True
                time.sleep(1.5)
                break
        
        # التعديل: الإضافة تتم فقط إذا لم يكن العضو موجوداً مسبقاً
        if not found:
            clear()
            members.append(add_member(loop_id))
            print("\n member added successfully\n")
            time.sleep(1)

    # عرض كل الاعضاء
    elif choice == '2':
        clear()
        if not members:
            print('No members found')
            time.sleep(1)
            continue

        for member in members:
            member.display()
            print('_'*20)
        input("\nPress Enter to return to menu...")

    # البحث عن عضو
    elif choice == '3':
        clear()
        if not members:
            print('System is empty ')
            time.sleep(1)
            continue
            
        # اختيار طريقة للبحث
        print('''Search By:
        1-Membership ID
        2-First Name
        3-status (active/inactive)''')
        choice_search = input(' enter an action: ')
        if choice_search == '1':
            search_query = input("Enter membership id: ")
        elif choice_search == '2':
            clear()
            search_query = input(' Enter member first name: ')
        elif choice_search == '3':
            clear()
            search_query = input(' Enter member status: ')
        else:
            print('Invalid Choice , please try again')
            time.sleep(0.5)
            continue

        search_found = False # التعديل: متغير علم لمراقبة نتيجة البحث
        for member in members:
           if ((choice_search == '1' and search_query == member.member_id) or
               (choice_search == '2' and search_query == member.first_name) or
               (choice_search == '3' and search_query == member.status)):
                member.display()
                print('_'*20)
                search_found = True
        
        # التعديل: الفحص يتم بناءً على الـ Flag بعد انتهاء الـ Loop بالكامل
        if not search_found:
            print(' Member Not Found')
        input("\nPress Enter to return to menu...")

    # حذف عضو من اعضاء الحيم
    elif choice == '4':
        clear()
        if not members:
            print('System is empty ')
            time.sleep(1)
            continue
            
        # اختيار طريقة الحذف
        print('''Remove By :
        1-member id
        2-member first name
        3-status (inactive/active)''')
        choice_remove = input(' enter an action: ')
        if choice_remove == '1':
            clear()
            remove_query = input("Enter member id: ")
        elif choice_remove == '2':
            clear()
            remove_query = input("Enter member first name: ")
        elif choice_remove == '3':
            clear()
            remove_query = input("Enter member status: ")
        else:
            print('Invalid Choice , please try again')
            time.sleep(1)
            continue

        remove_found = False # التعديل: متغير علم لمراقبة نتيجة الحذف
        for member in members:
            if ((choice_remove == '1' and remove_query == member.member_id) or
                (choice_remove == '2' and member.first_name == remove_query) or
                (choice_remove == '3' and member.status == remove_query)):
                members.remove(member)
                print(' Member Removed Successfully')
                remove_found = True
                break # نخرج لأننا حذفنا العضو المطلوب (بناءً على الـ ID الفريد)
        
        if not remove_found:
            print(' Member Not Found already...')
        time.sleep(1.5)

    elif choice == '5':
        clear()
        print(" Exiting the program ......")
        time.sleep(1)
        break
    else:
        print('Invalid Choice , please try again')
        time.sleep(1)
