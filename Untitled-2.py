import sys
import time
import math

print("Mathulator V1.0 Alpha")

# Loading animation
duration = 5
end_time = time.time() + duration

while time.time() < end_time:
    for dots in range(4):  # 0 to 3 dots
        sys.stdout.write("\rLoading" + "." * dots + " " * (3 - dots))
        sys.stdout.flush()
        time.sleep(0.5)

print("\nSystem loaded")
time.sleep(3)  # Wait 3 seconds before continuing

def operations(last_result=None):
    print("\n==============================")
    print("        Mathulator Menu")
    print("==============================")
    print(" Addition")
    print(" Subtraction")
    print(" Multiplication")
    print(" Division")
    print(" Square Root")
    print(" Power")
    print(" Logarithm")
    print(" Sine")
    print(" Cosine")
    print(" Tangent")
    print(" Exit")
    print("==============================")

    choice = input("Enter choice: ").strip().lower()

    try:
        if choice in ['addition', 'subtraction', 'multiplication', 'division']:
            if last_result is not None:
                use_last = input(f"Use last result ({last_result}) as first number? (yes/no): ").strip().lower()
                if use_last == "yes":
                    num1 = last_result
                else:
                    num1 = float(input("Enter first number: "))
            else:
                num1 = float(input("Enter first number: "))

            num2 = float(input("Enter second number: "))

            if choice == 'addition':
                result = num1 + num2
            elif choice == 'subtraction':
                result = num1 - num2
            elif choice == 'multiplication':
                result = num1 * num2
            elif choice == 'division':
                if num2 == 0:
                    print("Err: divide by zero")
                    return last_result
                result = num1 / num2

        elif choice == 'square root':
            num = last_result if last_result is not None else float(input("Enter number: "))
            if num < 0:
                print("Err: invalid")
                return last_result
            result = math.sqrt(num)

        elif choice == 'power':
            base = last_result if last_result is not None else float(input("Enter base: "))
            exponent = float(input("Enter exponent: "))
            result = math.pow(base, exponent)

        elif choice == 'logarithm':
            num = last_result if last_result is not None else float(input("Enter number: "))
            if num <= 0:
                print("Err: invalid")
                return last_result
            result = math.log(num)

        elif choice == 'sine':
            angle = last_result if last_result is not None else float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(angle))

        elif choice == 'cosine':
            angle = last_result if last_result is not None else float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(angle))

        elif choice == 'tangent':
            angle = last_result if last_result is not None else float(input("Enter angle in degrees: "))
            result = math.tan(math.radians(angle))

        elif choice == 'exit':
            print("Goodbye from Mathulator!")
            sys.exit()

        else:
            print("Err: invalid")
            return last_result

        # Overflow check
        if math.isinf(result) or abs(result) > 1e308:
            print("Err: overflow")
            return last_result
        else:
            print("\n------------------------------")
            print("   Result =", result)
            print("------------------------------\n")
            return result

    except Exception as e:
        print("Err:", str(e))
        return last_result

# Main loop with result chaining
last_result = None
while True:
    last_result = operations(last_result)
