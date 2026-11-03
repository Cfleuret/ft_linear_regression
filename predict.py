def main(θ0: int, θ1: int):
    """
    predict.py
    Program that prints the prediction of a mileage
    based on a calculated theta0 and theta1.
    """
    try:
        print("From which mileage do you want an estimated price ?")
        mileage = input()
        print(θ0 + (θ1 * int(mileage)))
    except ArithmeticError as e:
        print(e)
    except NameError as e:
        print(e)
    except KeyboardInterrupt as e:
        print(e)
    except ValueError as e:
        print(e)


if __name__ == '__main__':
    main(0, 0)
