# -*- coding: utf-8 -*-
from sklearn.base import BaseEstimator, TransformerMixin

class CrearColumnas(BaseEstimator, TransformerMixin):
    def __init__(self, columnas_servicios=None, nueva_col_nombre='TotalExtraServices', eliminar_originales=True):
        self.columnas_servicios = columnas_servicios
        self.nueva_col_nombre = nueva_col_nombre
        self.eliminar_originales = eliminar_originales
    
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):
        #X es un dataframe.
        X_copy = X.copy()
        if self.columnas_servicios:
            #Lógica: Contar cuántos "Yes" hay en las columnas especificadas
            X_copy[self.nueva_col_nombre] = (X_copy[self.columnas_servicios] == 'Yes').sum(axis=1)
            
            if self.eliminar_originales:
                X_copy = X_copy.drop(columns=self.columnas_servicios)
        
        return X_copy

class NumeroAString(BaseEstimator, TransformerMixin):
    """Convierte columnas numéricas a string para forzar tratamiento categórico."""
    
    def __init__(self, columnas=["SeniorCitizen"]):
        #Uso una lista por defecto para mayor flexibilidad
        self.columnas = columnas if isinstance(columnas, list) else [columnas]
        
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):
        X_copy = X.copy()
        for col in self.columnas:
            if col in X_copy.columns:
                X_copy[col] = X_copy[col].astype(str)
        return X_copy