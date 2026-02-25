import matplotlib.pyplot as plt

def plot_line_chart(df, x_col, y_col):
    fig, ax = plt.subplots()
    ax.plot(df[x_col], df[y_col])
    ax.set_title("Line Chart")
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    return fig