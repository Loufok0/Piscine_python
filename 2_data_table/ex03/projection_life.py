import sys

import matplotlib
import pandas as pd

matplotlib.use('Agg')
import matplotlib.pyplot as pt  # noqa: E402
import matplotlib.ticker as tc  # noqa: E402

sys.path.append('../ex00/')
from load_csv import load  # noqa: E402        -> to avoid duplicates


def filt(value: str):

    if value.endswith("M"):
        return float(value[:-1]) * 1_000_000
    elif value.endswith("B"):
        return float(value[:-1]) * 1_000_000_000
    elif value.endswith("k"):
        return float(value[:-1]) * 1_000
    else:
        return float(value)


def main():
    life = load('./life_expectancy_years.csv')
    income = load(
            './income_per_person_gdppercapita_ppp_inflation_adjusted.csv')

    life = life["1900"]
    income = income["1900"]

    print(life)
    print(income)

    S = pd.concat([income, life], axis=1)
    S.columns = ["Income", "Life expectancy"]

    S = S.plot(style='.', xlim=(0, 10_000), ylim=(20, 55),
               x="Income", y="Life expectancy")

    pt.title("1900")
    pt.xlabel("Gross Domestic product")
    pt.ylabel("Life Expectancy")
    pt.savefig("fig.png")
    pt.show()
    return 42


if __name__ == "__main__":
    main()
