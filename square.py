def get_integer(p):

        while True:
             try:
                return int(input(p))
             except ValueError:
                print("Invalid Input. plese put another number")
        
def square_and_seprate(start,end):
        "Genarate number add the and seprate them int odd/even lists :"
        numbers = list(range(start , end + 1))
        squred_numbers = [n**2 for n in numbers]
        even_lists=[n for n in squred_numbers if n % 2 == 0]
        odd_lists=[n for n in squred_numbers if n % 2 != 0]

        return numbers, squred_numbers, even_lists, odd_lists
if __name__ == "__main__":
        start_num = get_integer("Enter a starting number :")
        end_num = get_integer("Enter a ending number :")
        if start_num > end_num:
                start_num, end_num = end_num, start_num
        originals, squred, even, odds=square_and_seprate(start_num, end_num)
        print(f"\nDirignal numbers:{originals}")
        print(f"Squred numbers:{squred}")
        print(f"Even squred numbers:{even}")
        print(f"Odd  squred numbers:{odds}")