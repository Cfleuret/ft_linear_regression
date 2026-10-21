def main(θ0: int, θ1: int):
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


if __name__ == '__main__':
    main()
