from sklearn.cluster import KMeans
from sklearn.cluster import AgglomerativeClustering
from sklearn.cluster import DBSCAN


def kmeans_clustering(X, k=3):

    model = KMeans(n_clusters=k, random_state=42)

    labels = model.fit_predict(X)

    return labels


def hierarchical_clustering(X, k=3):

    model = AgglomerativeClustering(n_clusters=k)

    labels = model.fit_predict(X)

    return labels


def dbscan_clustering(X):

    model = DBSCAN(eps=0.5, min_samples=5)

    labels = model.fit_predict(X)

    return labels