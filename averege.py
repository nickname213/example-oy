#fucion  

def averege(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

#test
def main():
    numbers =input("Ingrese un numero: ")
    numbers =[float(x) for x in numbers]
    print(averege(numbers))

if __name__ == "__main__":
    main()
    