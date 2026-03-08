import time
time.sleep(0.1)

print("**************** LIBRARY-MANAGEMENT-SYSTEM***************".center(50))
time.sleep(1)
print("YOUR LIBRARY MANAGEMENT SYSTEM IS LOADING............")
time.sleep(2)
print("LIBRARY MANAGEMENT SYSTEM IS GENERATED..............")
time.sleep(3)
name = input("Enter you name or id card no. for processing: ")
print(name)


class Library:
    def __init__(self):
        self.no_books = 0
        self._books = []
    def add_books(self,book):
        self._books.append(book)
        self.no_books = len(self._books)
        
    def show_books(self):
        if len(self._books) == 0:
            print("stocks is not available.....")
        else:
            for i, book in enumerate(self._books):
                print(i+1,".", book)

        print(f"Total no. of books are .. {self.no_books}")

library = Library()  

while True:
    time.sleep(0.5)
    print("\n1. Add books")
    print("2. Show books")
    print("3. Exit")     
    
    choice = input("Enter your choice: ")

    if choice == "1":
        time.sleep(1)
        book = input("Enter the book name to add: ")
        library.add_books(book)

    elif choice == "2":
        time.sleep(1)
        library.show_books()

    elif choice == "3":
        time.sleep(1)
        print("Exiting Library System...")
        break

    else:
        time.sleep(1)
        print("Invalid choice")
time.sleep(3)       
print("*************it is a demo version of this project  Updates will be added in future versions**************")
time.sleep(2)
print("********* CODE IS WRITTEN BY SARVESH KHUPAT**********")
time.sleep(2)
print("////////// I HOPE YOU ENJOY THIS PROGRAM/////////")
time.sleep(1)


print("**************TO BE CONTINUED.........**************")

     
    