import matplotlib.pyplot as plt

def plot_bar_chart(df, x_col, y_col):
    fig, ax = plt.subplots()
    ax.bar(df[x_col], df[y_col])
    ax.set_title("Bar Chart")
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    return fig