Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import logging
... 
... # Configure log file
... logging.basicConfig(
...     filename='factorial_log.txt',
...     level=logging.INFO,
...     format='%(asctime)s - %(message)s'
... )
... 
... # Input number
... num = int(input("Enter a number: "))
... 
... # Factorial calculation
... fact = 1
... for i in range(1, num + 1):
...     fact = fact * i
... 
... # Print result
... print("Factorial =", fact)
... 
... # Save result in log file
... logging.info(f"Factorial of {num} = {fact}")
... 
