import pandas as pd


def load(path: str) -> pd.DataFrame:
    try:

        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Any other error: {e}")
    except KeyboardInterrupt as e:
        print(f"What did you expect ? x)\nHere is your Key Interr error: {e}")
    return None


# print(load('./life_expectancy_years.csv'))
