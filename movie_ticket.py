shows =  {
    "Movie A":["10:00 AM",150],
    "Movie B":["2:30 PM",180],
    "Movie C":["6:00 PM",200]
}


booking= {}


def list_shows():
    for movie in shows:
        print("Movie:", movie)
        print("Timing:", shows[movie][0])
        print("Price:", shows[movie][1])
        print()


def book_tickets(show_name, number_of_tickets, *seat_numbers):
    print(show_name)
    print(number_of_tickets)
    print(seat_numbers)

    if len(seat_numbers) == number_of_tickets:
        price=shows[show_name][1]
        discount = loyalty_discount(number_of_tickets)

        payment=input("enter payment method(GPay/Credit Card/Cash):")

        if payment == "GPay":
            total=calculate_total(price,number_of_tickets,discount)+30

        elif payment == "Credit Card":
            total=calculate_total(price,number_of_tickets,discount)
            total=total - (total*30/100)

        elif payment == "Cash":
            total=calculate_total(price,number_of_tickets,discount)  

        else:
            print("invallid payment method")
            return
        
        print("Total:",total)


        booking["show"] = show_name
        booking["tickets"] = number_of_tickets
        booking["seats"] = seat_numbers
        booking["total"] = total

    else:
        print("number of seats and  tickets are not matching")


def calculate_total(price,quantity,discount=0):
    total=price*quantity-discount
    return total

def loyalty_discount(quantity):
    if quantity < 2:
        return 0
    else:
        return 20 + loyalty_discount(quantity - 2)


def cancel_booking():
    if booking:
        price=shows[booking["show"]][1]
        quantity=booking["tickets"]
        discount=loyalty_discount(quantity)

        refund=calculate_total(price,quantity,discount)

        print("booking cancelled")
        print("show:",booking["show"])
        print("seats:",booking["seats"])
        print("refund:",refund)

        booking.clear()
    else:
        print("no booking found")


while True:
    print("1.view shows")
    print("2.book tickets")
    print("3.cancel booking")
    print("4.exit")

    choice = input("enter your choice:")

    if choice == "1":
        list_shows()
    
    elif choice == "2":
        show_name=input("enter your movie name:")

        if show_name in shows:
            number_of_tickets= int(input("enter no of tickets:"))

            seat_numbers=[]

            for i in range(number_of_tickets):
                seat = input("enter seat number:")
                seat_numbers.append(seat)

            book_tickets(show_name,number_of_tickets,*seat_numbers)

        else:
            print("movie not found")        

    elif choice == "3":
            cancel_booking()

    elif choice == "4":
        print("thank you!")
        break


    else:
        print("invalid choice")
    