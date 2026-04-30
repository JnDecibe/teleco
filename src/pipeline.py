from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder

#Agrego la carpeta raíz del proyecto al sistema de búsqueda de Python
import sys
import os

root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if root_path not in sys.path:
    sys.path.append(root_path)

from src.transformers import CrearColumnas, NumeroAString

def build_full_pipeline(num_cols, cat_cols, servicios_cols):
    #Pipeline de preparación.
    #Acá paso las columnas que definí en el notebook.
    prep_pipeline = Pipeline([
        ('crear_col', CrearColumnas(columnas_servicios=servicios_cols, nueva_col_nombre='cantidad_servicios')), 
        ('num_to_str', NumeroAString(columnas=["SeniorCitizen"])),                
    ])

    #Transformador Final (Encoding)
    full_transformer = ColumnTransformer([
        #Escalado:
        ("num", StandardScaler(), num_cols),
        #OHE:
        ("cat", OneHotEncoder(handle_unknown='ignore'), cat_cols),
        #Agrego la nueva columna que creó el paso anterior
        ("new_cat", OneHotEncoder(handle_unknown='ignore'), ['cantidad_servicios']),
    ])

    return Pipeline([
        ('preparation', prep_pipeline),
        ('transformation', full_transformer),
    ])