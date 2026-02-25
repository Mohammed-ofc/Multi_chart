import matplotlib.pyplot as plt

def plot_pie_chart(df, column):
    fig, ax = plt.subplots()
    df[column].value_counts().plot.pie(autopct="%1.1f%%", ax=ax)
    ax.set_ylabel("")
    ax.set_title("Pie Chart")
    return fig