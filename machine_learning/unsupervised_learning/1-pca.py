#!/usr/bin/env python3
"""Module for Principal Component Analysis (PCA)."""

from sklearn import decomposition


def Apply_PCA(X, n_components, random_state):
    """Apply PCA to a dataset and return transformed data and PCA model."""
    pca = decomposition.PCA(
        n_components=n_components,
        random_state=random_state
    )

    X_pca = pca.fit_transform(X)

    return X_pca, pca
