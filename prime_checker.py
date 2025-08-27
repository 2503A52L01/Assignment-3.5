def is_prime(n):
    """
    Check if a number is prime.
    
    Args:
        n (int): The number to check
        
    Returns:
        bool: True if n is prime, False otherwise
        
    Examples:
        >>> is_prime(2)
        True
        >>> is_prime(4)
        False
        >>> is_prime(17)
        True
        >>> is_prime(1)
        False
    """
    # Numbers less than or equal to 1 are not prime
    if n <= 1:
        return False
    
    # 2 is the only even prime number
    if n == 2:
        return True
    
    # Even numbers greater than 2 are not prime
    if n % 2 == 0:
        return False
    
    # Check divisibility by odd numbers up to sqrt(n)
    # We start from 3 and increment by 2 (only odd numbers)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True


def get_user_input():
    """
    Get and validate user input for prime number checking.
    
    Returns:
        int: Validated integer input from user
    """
    while True:
        try:
            user_input = input("\nEnter a number to check if it's prime (or 'quit' to exit): ")
            
            if user_input.lower() == 'quit':
                return None
                
            number = int(user_input)
            return number
            
        except ValueError:
            print("Please enter a valid integer or 'quit' to exit.")


# Interactive user entry
if __name__ == "__main__":
    print("Prime Number Checker - Interactive Mode")
    print("=" * 40)
    print("Enter numbers to check if they're prime. Type 'quit' to exit.")
    
    while True:
        number = get_user_input()
        
        if number is None:
            print("Goodbye!")
            break
            
        result = is_prime(number)
        status = "PRIME" if result else "NOT PRIME"
        print(f"{number} is {status}")
