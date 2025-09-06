import mysql.connector as msql
import csv
import sys
import os
db=msql.connect(host="localhost",user="root",password="",database="yuvraj")

while True:

    def add_customer():
        try:
            cur=db.cursor()
            name = input("Enter your name: ")
            email = input("Enter your email: ")
            mobile = int(input("Enter your mobile: "))
            address = input("Enter your address: ")

            sql = f"INSERT INTO customer(name, email, mobile, address) VALUES('{name}', '{email}', '{mobile}', '{address}')"
            cur.execute(sql)
            db.commit()
            print("Record added successfully")
        except Exception as e:
            print(f"Error: {e}")
            db.rollback()
        finally:
            cur.close()

    def view_customers():
        try:
            cur=db.cursor()
            sql = "SELECT * FROM customer"
            cur.execute(sql)
            data = cur.fetchall()
            for row in data:
                print(row)
            fo = open('customers.csv', 'w', newline='\n')
            myFile = csv.writer(fo)
            myFile.writerow([i[0] for i in cur.description])  # Write column headers
            myFile.writerows(data)  # Write data rows
        except Exception as e:
            print(f"Error: {e}")
        finally:
            cur.close()

    def delete_customer():
        try:
            cur=db.cursor()
            customer_id = int(input("Enter customer ID to delete: "))
            sql = f"DELETE FROM customer WHERE id={customer_id}"
            cur.execute(sql)
            db.commit()
            print("Record deleted successfully")
        except Exception as e:
            print(f"Error: {e}")
            db.rollback()
        finally:
            cur.close()

    def update_customer():
        try:
            cur=db.cursor()
            customer_id = int(input("Enter customer ID to update: "))
            name = input("Enter new name: ")
            email = input("Enter new email: ")
            mobile = int(input("Enter new mobile: "))
            address = input("Enter new address: ")

            sql = f"UPDATE customer SET name='{name}', email='{email}', mobile={mobile}, address='{address}' WHERE id={customer_id}"
            cur.execute(sql)
            db.commit()
            print("Record updated successfully")
        except Exception as e:
            print(f"Error: {e}")
            db.rollback()
        finally:
            cur.close()

    print(1 , "Add Customer")
    print(2 , "View Customers")
    print(3 , "Delete Customer")
    print(4 , "Update Customer")
    print(5 , "Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_customer()
    
    elif choice == 2:
        view_customers()

    elif choice == 3:
        delete_customer()

    elif choice == 4:
        update_customer()

    elif choice == 5:
        print("Exiting...")
        exit()
    else:
        print("Invalid choice, please try again.")
    
    input("press any key to continue...")
    os.system('cls')