import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as pt  # noqa: E402

sys.path.append('../ex00/')
from load_csv import load  # noqa: E402        -> to avoid duplicates


def main():
    data = load('./life_expectancy_years.csv')
    print(data)
    S = data[data["country"] == "Switzerland"]
    S = S.drop(columns=["country"])
    S.T.plot()

    pt.title("Switzerland Life expectancy Projections")
    pt.xlabel("Year")
    pt.ylabel("Life expectancy")
    pt.savefig("fig.png")
    pt.show()
    return 42


if __name__ == "__main__":
    main()
