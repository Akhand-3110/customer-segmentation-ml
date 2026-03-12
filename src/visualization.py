import matplotlib.pyplot as plt
import seaborn as sns


def plot_clusters(df):

    sns.scatterplot(
        x="MonthlyCharges",
        y="tenure",
        hue="Cluster",
        data=df
    )

    plt.title("Customer Segmentation")

    plt.show()