from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from src.features.feature_selection import get_feature_selector
def train_model(X_train,y_train,preprocessor):
    pipeline=Pipeline([
        ("preprocessor",preprocessor),
        ("selector",get_feature_selector(k=20)),
        ("model",RandomForestClassifier(n_estimators=100,random_state=3,class_weight="balanced"))
    ])
    pipeline.fit(X_train,y_train)
    return pipeline