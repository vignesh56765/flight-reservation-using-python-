import mysql.connector
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Enter your passward",   
        database="Enter your database name"
    )
    
class passenger:
    a = 100
    pwd = None
    p, q = 0, 0
    j = 0
    status = "no booking"

    def sign_up(self):
        n = input("Enter your name:")
        age = int(input("Enter your age:"))
        pwd = int(input("Create your password from 1--9:"))
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute(
                "INSERT INTO signup (name, age, password) VALUES (%s, %s, %s)",
                (n, age, pwd)
            )
            con.commit()
            con.close()
            passenger.pwd = pwd
            print("--signed up SUCCESFULLY--")
        except mysql.connector.Error as e:
            print("--Database error:", e, "--")

    def sign_in(self):
        n = input("Enter your name:")
        x = int(input("Enter your password:"))
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute(
                "SELECT id FROM signup WHERE name=%s AND password=%s",
                (n, x)
            )
            row = cur.fetchone()
            con.close()
            if row:
                passenger.pwd = x
                print("--Signed in SUCCESFULLY--")
            else:
                print("--Wrong name or password--")
        except mysql.connector.Error as e:
            print("--Database error:", e, "--")

    def availability(self):
        b = passenger.a - passenger.p
        q = b + passenger.j
        if passenger.a == 100 and b == passenger.a:
            print("The number of tickets available:", passenger.a)
        elif b < 100:
            if passenger.p != 0 and passenger.j == 0:
                print("The number of tickets available after booking:", b)
            elif passenger.j > 0:
                print("The number of tickets available after cancelling:", q)

    def booking(self):
        if passenger.pwd is None:
            print("--please sign up first--")
            return 0
        else:
            p = int(input("How many tickets need to book:"))
            b = passenger.a - passenger.p + passenger.j
            if p > b or p <= 0:
                print("--Not enough Tickets--")
            else:
                passenger.p += p
                passenger.status = "Pending"
                print("--BOOKED SUCCESFULLY--")

    def cancel(self):
        if passenger.p == passenger.j:
            print("--please book your tickets--")
            return 0
        j = int(input("how many tickets needs to cancel:"))
        if j <= 0:
            print("--Enter valid tickets--")
        elif j > passenger.p - passenger.j:
            print("--CANNOT CANCEL YOUR TICKETS--")
        else:
            passenger.j += j
            print("--CANCEL SUCCESSFULLY--")

    def status_checking(self):
        print("Tickets Booked:", passenger.p)
        print("Status:", passenger.status)

class cashier(passenger):
    def notapprove(self):
        if passenger.pwd is None:
            print("--please sign up first--")
            return 0
        else:
            passenger.status = "NOT Approved"
            print(passenger.status)

    def approve(self):
        if passenger.pwd is None:
            print("--please sign up first--")
            return 0
        else:
            conpwd = int(input("Enter your password:"))
            if conpwd == passenger.pwd:
                passenger.status = "Approved"
                print(passenger.status)
            else:
                self.notapprove()

l = passenger()
k = cashier()

while True:
    print("MENU")
    print("1-passenger")
    print("2-cashier")
    print("3-Exit")
    print("Enter your choice:")
    z = int(input())
    match z:
        case 1:
            print("1-signup")
            print("2-signin")
            print("3-checkavailability")
            print("4-Book ticket")
            print("5-cancel ticket")
            print("6-status checking")
            print("7-Exit")
            print("Enter your choice:")
            o = int(input())
            match o:
                case 1: l.sign_up()
                case 2: l.sign_in()
                case 3: l.availability()
                case 4: l.booking()
                case 5: l.cancel()
                case 6: l.status_checking()
                case 7: break
        case 2:
            print("1-approve Tickets")
            print("2-cancel Tickets")
            print("3-Exit")
            print("Enter your choice:")
            y = int(input())
            match y:
                case 1: k.approve()
                case 2: k.notapprove()
        case 3: break