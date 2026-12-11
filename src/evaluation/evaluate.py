from sklearn.metrics import accuracy_score,classification_report,confusion_matrix
def evaluate_model(model,X_test,y_test):
    y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    print(f"accuracy : {accuracy:.4f}")
    print("Classification Matrix")
    print(confusion_matrix(y_test,y_pred))
    print(classification_report(y_test,y_pred,target_names=["No churn","Churn"]))
    return accuracy