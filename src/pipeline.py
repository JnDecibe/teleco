# -*- coding: utf-8 -*-
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
#from sklearn.impute import SimpleImputer
#from sklearn.preprocessing import StandardScaler, OneHotEncoder No uso el scaler.
from sklearn.preprocessing import OneHotEncoder

import sys
import os

#Agregamos la carpeta raíz al path de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.transformers import StringNumericExtractor, CombinedAttributesAdder, numeroAString

def build_full_pipeline(teleco_train, num_attribs, cat_attribs):
    #Obtengo los índices numéricos basados en los nombres
    #Esto busca en qué posición (0, 1, 2...) están las variables
    lista_columnas = list(teleco_train.columns)
    num_indices = [lista_columnas.index(col) for col in num_attribs]
    cat_indices = [lista_columnas.index(col) for col in cat_attribs]
    
    #Pipeline de preparación
    prep_pipeline = Pipeline([
        ('extractor_string', StringNumericExtractor()), 
        ('num_to_str', numeroAString()),                
        ('attribs_adder', CombinedAttributesAdder()),   
    ])

    #La nueva columna de tiene_servicios_extra será la última (índice 20 si hay 20 cols)
    cat_indices_extended = cat_indices + [20] 

    full_transformer = ColumnTransformer([
        #A las columnas numéricas ya les hice lo necesario
        ("num", "passthrough", num_indices),
        
        #Aplico el encoder a las categóricas
        ("cat", OneHotEncoder(handle_unknown='ignore'), cat_indices_extended),
    ])

    return Pipeline([
        ('preparation', prep_pipeline),
        ('transformation', full_transformer),
    ])