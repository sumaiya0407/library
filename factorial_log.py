import logging

logging.basicConfig(
    filename='factorial_log.txt',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)


num = int(input("Enter a number: "))

fact = 1
for i in range(1, num + 1):
    fact = fact * i

print("Factorial =", fact)


logging.info(f"Factorial of {num} = {fact}")

print("Result saved in factorial_log.txt")
