import matplotlib.pyplot as plt
import seaborn as sns

def plot_heatmap(df):
    fig, ax = plt.subplots()
    sns.heatmap(df.corr(), annot=True, ax=ax)
    ax.set_title("Heatmap")
    return fig