# -*- coding: utf-8 -*-
from sklearn.base import BaseEstimator, TransformerMixin
import numpy as np

#Definimos los índices de las columnas para trabajar directamente con arrays de NumPy.
#Es importante notar que Scikit-Learn suele convertir DataFrames a matrices, 
#por lo que perdemos los nombres de las columnas y debemos usar sus posiciones.

#variable_indice, son la "posicion" de la col. (desde 0).

#TotalCharges
TotalCharges_ix = 19

class StringNumericExtractor(BaseEstimator, TransformerMixin):
    """Extrae números de strings (TotalCharges)"""
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):
        '''
        #Agrego estas líneas porque estoy haciendo la transformación al principio (antes de que el df
        se transforme a matriz)
        '''
        #Convierto X a Array de Numpy si es un data frame
        X_array = X.values if hasattr(X, "values") else X
        X_copy = X_array.copy()
        
        col = X_copy[:, TotalCharges_ix].astype(str)
        col = np.array([float(val) if val.strip() != "" else 0.0 for val in col])
        X_copy[:, TotalCharges_ix] = col
        return X_copy

#Servicios con internet
InternetService_ix = 8
OnlineSecurity_ix = 9
OnlineBackup_ix = 10
DeviceProtection_ix = 11 
TechSupport_ix = 12
StreamingTV_ix = 13
StreamingMovies_ix = 14

class CombinedAttributesAdder(BaseEstimator, TransformerMixin):
    """
    Transformador personalizado para agregar atributos combinados al dataset.
    Hereda de BaseEstimator y TransformerMixin para obtener métodos como fit_transform()
    y permitir su uso automático en una Pipeline de Scikit-Learn.
    """
    
    def fit(self, X, y=None):
        return self
    
    def transform(self, X, y=None):
        #Convierto X a Array de Numpy si es un data frame
        X_array = X.values if hasattr(X, "values") else X
        
        #Índices de servicios adicionales (excluyendo InternetService per se)
        cols_servicios = [OnlineSecurity_ix, OnlineBackup_ix, DeviceProtection_ix,
                         TechSupport_ix, StreamingTV_ix, StreamingMovies_ix]
        
        #.any(axis=1) devuelve True si hay al menos un True en la fila
        tiene_servicios_extra = np.any(X_array[:, cols_servicios] == "Yes", axis=1)
        
        #Convierto de Booleano (True/False) a string para que el Encoder la trate como categórica
        tiene_servicios_extra = tiene_servicios_extra.astype(str)
        
        #Lo agrego como una nueva columna al final de la matriz
        return np.c_[X_array, tiene_servicios_extra]

SeniorCitizen_ix = 2
class numeroAString(BaseEstimator, TransformerMixin):
    """Paso de número a String (SeniorCitizen)"""
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):    
        #Convierto X a Array de Numpy si es un data frame
        X_array = X.values if hasattr(X, "values") else X
        X_copy = X_array.copy()
        
        #Convierto la columna SeniorCitizen a string para que el Encoder la trate como categórica
        X_copy[:, SeniorCitizen_ix] = X_copy[:, SeniorCitizen_ix].astype(str)
        
        return X_copy