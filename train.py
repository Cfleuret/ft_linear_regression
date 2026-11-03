import pandas as pd
import matplotlib.pyplot as plt
from predict import main as predict


def estimatePrice(θ0, θ1, mileage):
    """
    estimatePrice(float, float, int)
    Return the estimated price based on theta0, theta1
    and a given mileage
    """
    return θ0 + (θ1 * mileage)


def main():
    """
    Train.py
    Program that trains a machine on a price from a mileage
    and asks for a mileage to predict the price.
    """
    try:
        tmpθ0 = 0
        tmpθ1 = 0
        df = pd.read_csv('data.csv')
        km = df['km']
        y = df['price']

        km_min, km_max = min(km), max(km)
        km_range = km_max - km_min
        x = [(k - km_min) / km_range for k in km]

        for j in range(1000):
            ep = [estimatePrice(tmpθ0, tmpθ1,
                                x[i]) - y[i] for i in range(len(x))]
            epm = [(estimatePrice(
                tmpθ0, tmpθ1, x[i]) - y[i]) * x[i] for i in range(len(x))]
            learn_rate = 0.1
            tmpθ0 -= learn_rate * sum(ep) / len(x)
            tmpθ1 -= learn_rate * sum(epm) / len(x)

        θ1 = tmpθ1 / km_range
        θ0 = tmpθ0 - θ1 * km_min
        predict(θ0, θ1)
        line = [estimatePrice(θ0, θ1, i) for i in km]
        plt.plot(km, line)
        plt.scatter(km, y)
        plt.xlabel("Kilometers")
        plt.ylabel("Prices")
        plt.show()

        pred = [(y[i] - estimatePrice(θ0, θ1, km[i])) ** 2
                for i in range(len(km))]
        pred = sum(pred)
        actual = [(i - sum(y) / len(y)) ** 2 for i in y]
        actual = sum(actual)
        print("R squared value :", 1 - pred/actual)
    except KeyboardInterrupt as e:
        print(e)
    except ArithmeticError as e:
        print(e)
    except FloatingPointError as e:
        print(e)
    except AttributeError as e:
        print(e)
    except IndexError as e:
        print(e)
    except NameError as e:
        print(e)
    except ImportError as e:
        print(e)
    except ValueError as e:
        print(e)
    except Exception as e:
        print("Error with the program :", e)


if __name__ == '__main__':
    main()
