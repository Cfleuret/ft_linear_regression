def main(θ0 : int, θ1 : int):
    print("From which mileage do you want an estimated price ?")
    mileage = input()
    print(θ0  + (θ1  * int(mileage)))


if __name__ == '__main__':
    main()