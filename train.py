import pandas as pd
import matplotlib.pyplot as plt
from predict import main as predict


def main():
    θ0 = 0
    θ1 = 0
    def estimatePrice(mileage):
        res = θ0 + (θ1 * mileage)
        return res
    df = pd.read_csv('data.csv')
    x = df['km']
    y = df['price']

#Calculating m
    # mean_x = sum(x) / len(x)
    # mean_y = sum(y) / len(y)
    # l1 = [i - mean_x for i in x]
    # l2 = [i - mean_y for i in y]
    # l12 = [i * j for i, j in zip(l1, l2)]
    # up = sum(l12)
    # l3 = [(i - mean_x) * (i - mean_x) for i in x]
    # down = sum(l3)
    # m = up / down

#Calculating θ0 and θ1
    ep = [estimatePrice(x[i]) - y[i] for i in range(len(x) - 1)]
    epm = [estimatePrice(x[i] - y[i]) * x[i] for i in range(len(x) - 1)]
    tmpθ0 = 0.1 * 1/len(x) * sum(ep)
    tmpθ1 = 0.1 * 1/len(x) * sum(epm)
    θ0 = θ0 - tmpθ0
    θ1 = θ1 - tmpθ1
    predict(θ0, θ1)



if __name__ == '__main__':
    main()
