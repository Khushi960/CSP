from itertools import permutations

def solve_send_more_money():
    letters = ('S','E','N','D','M','O','R','Y')
    digits = range(10)

    for perm in permutations(digits, len(letters)):
        assign = dict(zip(letters, perm))

       
        if assign['S'] == 0 or assign['M'] == 0:
            continue

       
        SEND = (assign['S']*1000 + assign['E']*100 +
                assign['N']*10 + assign['D'])

        MORE = (assign['M']*1000 + assign['O']*100 +
                assign['R']*10 + assign['E'])

        MONEY = (assign['M']*10000 + assign['O']*1000 +
                 assign['N']*100 + assign['E']*10 + assign['Y'])

       
        if SEND + MORE == MONEY:
            print("Solution Found:")
            print("SEND =", SEND)
            print("MORE =", MORE)
            print("MONEY =", MONEY)
            print("Mapping:", assign)
            return

    print("No solution found")


if __name__ == "__main__":
    solve_send_more_money()