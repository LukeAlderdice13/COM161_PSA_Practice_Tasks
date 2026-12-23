import pickle

accountsFileName = "bank_accounts.txt"
bankFileName = "bank.dat"

def readFileToList(filename):
    with open(filename, 'r') as accountFile:
        arr = []
        for i in accountFile:
            line = i.split(',')
            accountNo = line[0].strip()
            if not accountNo.isdigit():
                continue
            try:
                balance = float(line[1])
            except ValueError:
                continue
            arr.append([accountNo, balance])
    return arr

def findAccount(arr, accountNo):
    value = next((r[1] for r in arr if r[0] == accountNo), None)

    return value

def writeToBinary(filename, arr):
    with open(filename, 'wb') as file:
        pickle.dump(arr, file)

def readFromBinary(filename):
    with open(filename, 'rb') as file:
        loaded = pickle.load(file)
    return loaded

def compareValues(original, restored):
    if original == restored:
        return 'Pass'
    else:
        return 'Fail'

def main():
    account_arr = readFileToList(accountsFileName)

    writeToBinary(bankFileName, account_arr)
    restored_account_arr = readFromBinary(bankFileName)

    print(compareValues(account_arr, restored_account_arr))

    while True:
        accountNo = input("Enter an account number: ").strip()
        if (balance := findAccount(account_arr, accountNo)) is not None:
            print(f'Account {accountNo} found.')
            print(f'Balance: £{balance:.2f}')
            break
        print(f"Account {accountNo} not found.")
        retry = input("Would you like another attempt? (y/n): ").lower().strip()
        if retry != 'y':
            break

main() 