# This is a price tracker project that keeps the price of items saved in a file 

print(' Welcome Seller !, Add the products name and prices to Save them!')

def add_prod_name():
    while True:
        try:
            name = input('Enter the product name to be added: ').strip()
            if not name or name.isdigit():
                raise ValueError
            return name
        except ValueError:
            print('Invalid food name entered! Please enter a valid text name.')

def add_prod_price():
    while True:
        try:
            prod_price = float(input('Enter the product price to be saved: '))
            if prod_price < 0:
                raise ValueError
            return prod_price
        except ValueError:
            print('Invalid food price entered! Please enter a valid positive number.')

with open('price_listing_file.txt','a') as file:

        prodname=add_prod_name()
        name_added=file.write(prodname+'\n')
        prodprice=add_prod_price()
        price_added=file.write(str(prodprice)+'\n')
        print('Product added successfully!')
        

with open('price_listing_file.txt','r') as file:
    contents=file.read()
    print(contents)