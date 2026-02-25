import matplotlib.pyplot as plt

def plot_scatter_plot(df, x_col, y_col):
    fig, ax = plt.subplots()
    ax.scatter(df[x_col], df[y_col])
    ax.set_title("Scatter Plot")
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    return fig