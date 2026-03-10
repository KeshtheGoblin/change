i = 5

while i != 0:

    print('Enter Amount for Optimized Change: ', end="")
    # User input total change
    amount = float(input()) * 100
    input_check = amount

    # Coin Values
    coins = [
        ("One Hundred Dollar Bill", "One Hundred Dollar Bills", 10000),
        ("Fifty Dollar Bill", "Fifty Dollar Bills", 5000),
        ("Twenty Dollar Bill", "Twenty Dollar Bills", 2000),
        ("Ten Dollar Bill", "Ten Dollar Bills", 1000),
        ("Five Dollar Bill", "Five Dollar Bills", 500),
        ("Dollar Bill", "Dollar Bills", 100),
        ("Quarter", "Quarters", 25),
        ("Dime", "Dimes", 10),
        ("Nickel", "Nickels", 5),
        ("Penny", "Pennies", 1)
    ]

    for singular, plural, value in coins:
        count = amount // value
    
        
        if input_check < 0:
            print('Invalid Amount')
            break

        elif input_check == 0:
            print('No change')
            break

        elif count > 0:
            # choose singular / plural
            name = singular if count == 1 else plural
            print(int(count), name)
            # modulo remaining value
            amount %= value
            
    i = i - 1
    
    if i == 0:
        con = input('Continue? Y/N ')

        if con == 'N':
            print('Shutting Down')
            import time
            time.sleep(3)
            continue

        elif con != 'Y':
            con = input('I didn\'t understand that. You aren\'t being rude are you? Y/N ')
            if con == 'Y':
                print('Rude! Shutting Down!')
                import time
                time.sleep(3)
                continue
            else:
                print('Whatever... Shutting Down.\n')
        else:
            con == 'Y'
            i = 5
            print('Continuing \n')


 
        
