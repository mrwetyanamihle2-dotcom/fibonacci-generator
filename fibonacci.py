# Fibonacci Generator by Emihle
# Shows: lists, loops, functions, append, data types

def generate_fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    
    for i in range(n - 2):
        next_number = fib[-1] + fib[-2]
        fib.append(next_number)
    
    return fib

def main():
    print("=== Fibonacci Generator ===")
    print("Hi! Let's build a Fibonacci sequence.")
    
    try:
        n = int(input("How many numbers do you want? "))
        
        if n <= 0:
            print("Please type a number bigger than 0!")
        else:
            result = generate_fibonacci(n)
            print(f"\nYour Fibonacci sequence is: {result}")
            print(f"First number: {result[0]}")
            print(f"Last number: {result[-1]}")
            print(f"Total numbers: {len(result)}")
    
    except ValueError:
        print("Oops! Please type a number, not text.")

if __name__ == "__main__":
    main()
