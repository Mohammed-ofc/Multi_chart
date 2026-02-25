import matplotlib.pyplot as plt

def plot_histogram(df, column):
    fig, ax = plt.subplots()
    ax.hist(df[column], bins=20)
    ax.set_title("Histogram")
    return fig