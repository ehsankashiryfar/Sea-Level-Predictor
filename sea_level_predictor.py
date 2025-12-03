import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create figure and axes
    fig, ax = plt.subplots(figsize=(10, 6))

    # Scatter plot: Year vs CSIRO Adjusted Sea Level
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], alpha=0.7)

    # Line of best fit for all data
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = range(df["Year"].min(), 2051)
    y_all = res_all.slope * pd.Series(x_all) + res_all.intercept
    ax.plot(x_all, y_all, color="red", label="Best fit: all data")

    # Line of best fit for data from 2000 onward
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    x_recent = range(2000, 2051)
    y_recent = res_recent.slope * pd.Series(x_recent) + res_recent.intercept
    ax.plot(x_recent, y_recent, color="green", label="Best fit: 2000-2050")

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    ax.legend()

    # Save and return
    plt.savefig("sea_level_plot.png")
    return ax
