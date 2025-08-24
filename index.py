class Library:
    def _init__(self, list_of_books, name):
  
     self.booksList = list_of_books
     self.name = name
     self.lendDict = {}
    def displayBooks (self):
     print (f"We have the following books in our library: {self.name}")
     for book in self.booksList:
      print(book)
    def lendBook(self, user, book):
     if book not in self.booksList:
        print("Sorry, we do not have that book.")
     elif book in self.lendDict:
        print(f"The book is already being used by {self.lendDict [book]}")
     else:
       self.lendDict [book] = user
       print("Lender-Book database has been updated.You can take the book now")
    def addBook(self, book):
      if book in self.lendDict[book]:
       del self.lendDict[book]
       print("That book wasnt borrowed from us")

if __name__ == '__main__':
  books = Library([
    'Pyhton','Rich Dad Poor Dad','Captain Underpants','C++ Bascics','Algorithms by CLRS'
  ],"Let's Upskill")
  user_name =input("Welcome to our library! Please enter your name:")

  while True:
    print(f"\nHello {user_name},welcome to the {books.name} library.Please choose an option")
    print("1.Display Books\n2. Lend a Book\3.Add a Book\n4.Return a Book\n5.Quit")
    user_choice=input("Enter your choice to continue: ")
    if user_choice not in ['1', '2', '3', '4', '5']:
     print("Please enter a valid option.")
     continue#takes the program control to the besginning of the loop
    if user_choice =='1':
    elif user_choice =='2':
      book =input("Enter the name of the book you want to lend:")