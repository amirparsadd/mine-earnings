import os

products: dict[str, list[int]] = {

}

COMMANDS_TEXT = """COMMANDS
add <name> <price> - Add a new product
rem <name> - Remove a product
cpr <name> <price> - Change the price of a product
inc <name> [count] - Increment the number of purchased products
dec <name> [count] - Decremenet the number of purchased products
cls - Clear the console
hlp - Display this
lst - List all products
ext - Get the fuck outta here
"""

def cls():
  os.system('cls' if os.name=='nt' else 'clear')

def main():
  cls()
  print(COMMANDS_TEXT)
  while True:
    inp_splitted = input("> ").lower().strip().split(" ")
    cmd = inp_splitted[0]
    args = inp_splitted[1:]

    match cmd:
      case "add":
        if len(args) != 2:
          print("Invalid args")
        else:
          if args[0] in products:
            print("Product already created")
          else:
            products[args[0]] = [int(args[1]), 0]
      case "rem":
        if len(args) != 1:
          print("Invalid args")
        else:
          if args[0] not in products:
            print("Product not there")
          else:
            del products[args[0]]
      case "cpr":
        if len(args) != 2:
          print("Invalid args")
        else:
          if args[0] not in products:
            print("Product not there")
          else:
            products[args[0]][0] = int(args[1])
      case "inc":
        if len(args) not in [1, 2]:
          print("Invalid args")
        else:
          if args[0] not in products:
            print("Product not there")
          else:
            if len(args) == 2:
              products[args[0]][1] += int(args[1])
            else:
              products[args[0]][1] += 1
      case "dec":
        if len(args) not in [1, 2]:
          print("Invalid args")
        else:
          if args[0] not in products:
            print("Product not there")
          else:
            if len(args) == 2:
              products[args[0]][1] -= int(args[1])
            else:
              products[args[0]][1] -= 1
            
            if products[args[0]][1] < 0:
              products[args[0]][1] = 0
      case "lst":
        total = 0
        for product in products:
          print(f"{product}: {products[product][0]} x {products[product][1]} = {products[product][0] * products[product][1]}")
          total += products[product][0] * products[product][1]
        print(f"Total: {total}")
      case "cls":
        cls()
      case "ext":
        exit(0)
      case "hlp":
        print(COMMANDS_TEXT)
      case _:
        print("Invalid command! Type hlp for more info.")


while __name__ == "__main__":
  main()