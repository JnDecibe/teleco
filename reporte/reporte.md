# Teleco customer churn
El objetivo de este proyecto es predecir si un cliente dejará la empresa. Es decir, quiero predecir el valor de la variable booleana "Churn".

# Columnas:
 0   customerID        7043 non-null   object 
 1   gender            7043 non-null   object 
 2   SeniorCitizen     7043 non-null   int64  
 3   Partner           7043 non-null   object 
 4   Dependents        7043 non-null   object 
 5   tenure            7043 non-null   int64  
 6   PhoneService      7043 non-null   object 
 7   MultipleLines     7043 non-null   object 
 8   InternetService   7043 non-null   object 
 9   OnlineSecurity    7043 non-null   object 
 10  OnlineBackup      7043 non-null   object 
 11  DeviceProtection  7043 non-null   object 
 12  TechSupport       7043 non-null   object 
 13  StreamingTV       7043 non-null   object 
 14  StreamingMovies   7043 non-null   object 
 15  Contract          7043 non-null   object 
 16  PaperlessBilling  7043 non-null   object 
 17  PaymentMethod     7043 non-null   object 
 18  MonthlyCharges    7043 non-null   float64
 19  TotalCharges      7043 non-null   object 
 20  Churn             7043 non-null   object 

Se observa que no hay datos faltantes.

# Correlaciones:
Veo la correlacion entre las variables tanto numéricas como categoricas a través del método associations de la librería dython, obteniendo: 

![correlaciones](img/correlaciones.jpg)

Se ven correlaciones muy fuertes entre variables (~80). Voy a enumerarlas:

1. TotalCharges, MonthlyCharges y tenure.
Elimino TotalCharges y me quedo con las otras dos.

2. streamingTV, TechSupport, DeviceProtection, OnlineBackup, OnlineSecurity, InternetService, MonthlyCharges.
Me quedo con MonthlyCharges y creo una variable "Cantidad de servicios contratados" para las otras.

3. MultipleLines, PhoneService.
Me quedo solo con MultipleLines, donde "No phone service" es una de las categorías.

4. Tenure, Contract, TotalCharges.
TotalCharges será eliminada y en principio mantengo Tenure y Contract (hay correlación pero no parece haber redundancia de datos (r ~ 0.68)).

5. SeniorCitizen, TotalCharges.
Elimino TotalCharges.

# Muestreo estratificado
De lo anterior se concluye que ninguna variable tiene una correlación alta (r~0.6) con la variable a predecir "Churn" entonces la variable que voy a usar para estratificar es esta misma (caso contrario podría considerar estratificar con alguna de estas variables con alta correlación).

# Transformaciones
Se realizan las siguientes transformaciones antes de entrenar los modelos de ML:

1. Se crea una variable que indique la cantidad de servicios contratados.
2. Se eliminan "streamingTV", "TechSupport", "DeviceProtection", "OnlineBackup", "OnlineSecurity" "InternetService".
3. Se elimina la variable "TotalCharges".
4. Se elimina la variable "PhoneService".
5. Se aplica OHE sobre las variables categóricas

# Modelo
Se considera el modelo Random forest con los siguientes parametros:
    'n_estimators': [100, 200]          
    'max_depth': [5, 10, None]          
    'min_samples_leaf': [2, 5]          
    'class_weight': ['balanced', None]   

Luego de aplicar Grid Search sobre estos parmámetros se concluye que el mejor modelo de Random Forest es el que tiene:
{'class_weight': 'balanced', 'max_depth': 10, 'min_samples_leaf': 5, 'n_estimators': 100}

# Conclusiones
Luego de aplicar el modelo entrenado sobre los datos de testeo se obtiene:

Reporte de Clasificación en Test
              precision    recall  f1-score   support

           0       0.89      0.75      0.81      1035
           1       0.52      0.75      0.62       374

    accuracy                           0.75      1409
   macro avg       0.71      0.75      0.72      1409
weighted avg       0.79      0.75      0.76      1409

## Matriz de confusión
Para una explicación más tangible de los resultados anteriores se recurre a la matriz de confusión.

![Matriz de confusión](img/matriz_de_confusion.jpg)

# Conclusiones
El modelo es confiable (Precisión 0.89) para identificar clientes que permanecerán en la compañía. En cuanto a la detección de fugas (Churn), el modelo prioriza el Recall (0.75) sobre la Precisión (0.52). Esto significa que, aunque el modelo genera muchas "falsas alarmas", es efectivo para no dejar escapar a los clientes en riesgo, logrando capturar a 3 de cada 4 bajas reales.