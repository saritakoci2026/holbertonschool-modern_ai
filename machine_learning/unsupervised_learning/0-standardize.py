#!/usr/bin/env python3
"""Module for feature standardization."""

from sklearn import preprocessing


def Standardize(X):
    """Standardize a dataset using Scikit-learn."""
    scaler = preprocessing.StandardScaler()
    return scaler.fit_transform(X)
