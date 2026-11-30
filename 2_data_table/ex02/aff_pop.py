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
    data = load('./population_total.csv')
    print(data)
    for col in data.columns[1:]:
        data[col] = data[col].apply(filt)

    S = data[data["country"] == "Switzerland"]
    F = data[data["country"] == "France"]

    S = pd.concat([S, F])
    S = S.drop(columns=[col for col in S.columns[1:] if int(col) > 2050])

    S = S.set_index("country")
    S = S.T.plot()
    S.yaxis.set_major_formatter(tc.FuncFormatter(
        lambda x, pos: f'{x / 1_000_000:.0f}M'))

    pt.title("Population Projection")
    pt.legend(["Switzerland", "France"])
    pt.xlabel("Year")
    pt.ylabel("Population")
    pt.savefig("fig.png")
    pt.show()
    return 42


if __name__ == "__main__":
    main()
