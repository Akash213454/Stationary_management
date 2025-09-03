import items

print("Welcome in my Stationary. \n I know this is new stationary but all the things are available in this stationary. \n Like Books , Pencil , Rubber , Pen , Copy , Register , Scale ,Geometry and so on ")

totalAmt = []

Books = items.allBooks
Pencils = items.allPencil
Rubber = items.allRubber
Sharpner = items.allSharpner
Pens = items.allPen

className = [6,7,8,9,10,11,12]
price = {
    6:350,7:400,8:450,9:450,10:500,11:550,12:600
}

def Total():
    sum = 0
    for i in range(1 ,len(totalAmt)):
        sum += totalAmt[i]
    print(sum)


buyer = input("What do you want : ")


def another():
    nd_Choice = input("You want anything else : ")
    if nd_Choice == "Yes" or "YES" or "yes":
        buyer2 = input("What do you Want : ")
        if buyer2 =="Books" or "books" or "BOOKS" or "Book" or "book" or "BOOK":
            buyingBooks()
        elif buyer2 == "Pencil" or "pencil" or "PENCIL" or "PENCILS" or "pencils" or "Pencils":
            buyingPencils()
        elif buyer2 == "Rubber":
            buyingRubbers()
        elif buyer2 == "Sharpner":
            pass
        elif buyer2 == "Pen":
            pass
        elif buyer2 == "Colors":
            pass
        elif buyer2 == "Copy":
            pass
        elif buyer2 == "Geometry":
            pass
        elif buyer2 == "Stepler":
            pass
    elif nd_Choice == "No" or "no" or "NO":
        print(f"Ok final Price is {Total()}")
    else:
        print("Ok Thanks")

def buyingBooks():
    print("Ok You want to buy Books")
    print("Ok , these are the books Which book do you want :- ")
    print(str(Books))
    book_Choice = input("tell me : ")
    if book_Choice in Books:
        print("Ok , you aur lucky this book are available")
        standard = int(input("Ok , Now tell me the class in numbers from 6 to 12:"))
        if(standard in className):
            print(f"Ok , This {book_Choice} of class {standard} is available")
            print(f"OK ,  Price of this {book_Choice} is {price[standard]}")
            quant1 = int(input(f"ok final question How much {book_Choice} books did you want : "))
            finalP = price[standard] * quant1
            if quant1 == 1:
                print(f"Ok Thanks , The final Price of the book is Rs.{finalP}")
                totalAmt.append(finalP)
                another()
            elif quant1 <= 0:
                print(f"Ok then you go")
            else:
                print(f"\nOk Thanks , The final Price of the Books are Rs.{finalP}")
                totalAmt.append(finalP)
                another()
        else:
            print(f"Sorry For {standard} class this is not available ")
    else:
        print(f"Sorry , If this is a book , So this book named {book_Choice} is not avaialable at that time")

def buyingPencils():
    print("Ok you want Pencil")
    print("At that time  these are available")
    print(Pencils)

    pencil_choice = input("Which Pencil do you want : ")    

    if pencil_choice in Pencils:
            pencil_quant = int(input("Ok , 1 Pencil : Rs.5 \n So how much Pencil do you want to buy : "))
            if pencil_quant>1:
                print(f"Ok , you bought {pencil_quant} {pencil_choice} pencils at Rs.{pencil_quant*5}")
                another()
            elif pencil_quant==1:
                print(f"Ok , you bought {pencil_quant} {pencil_choice} pencil at Rs.{pencil_quant*5}")  
                another()
            else:
                print(f"Sorry only for you i have dont any enough pencils")  
    else:
        print("Sorry i dont have this")


def buyingRubbers():
    print("Ok you want Rubber")
    print("At that time  these are available")
    print(Rubber)


    rubber_choice = input("Which rubber do you want : ")    

    if rubber_choice in Rubber:
            rubber_quant = int(input("Ok , 1 Rubber : Rs.5 \n So how much Rubber do you want to buy : "))
            if rubber_quant>1:
                print(f"Ok , you bought {rubber_quant} {rubber_choice} rubbers at Rs.{rubber_quant*5}")
                another()

            elif rubber_quant==1:
                print(f"Ok , you bought {rubber_quant} {rubber_choice} rubber at Rs.{rubber_quant*5}") 
                another() 
            else:
                print(f"Sorry only for you i have dont any enough rubbers")  
    else:
        print("Sorry i dont have this")


if buyer == "Books" or buyer == "books" or buyer == "BOOKS" or buyer == "Book" or buyer == "book" or buyer == "BOOK":
    buyingBooks()
if buyer == "Pencils" or buyer == "pencils" or buyer == "PENCILS" or buyer == "Pencil" or buyer == "pencil" or buyer == "PENCIL":
    buyingPencils()
if buyer == "Rubbers" or buyer == "rubbers" or buyer == "RUBBERS" or buyer == "Rubber" or buyer == "rubber" or buyer == "RUBBER":
    buyingRubbers()



