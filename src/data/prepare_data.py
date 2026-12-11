from sklearn.model_selection import train_test_split


def prepare_data(df):
    X = df.drop(columns=["Churn"])
    y = df["Churn"].map({"No": 0,"Yes": 1})
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=3,stratify=y)

    return X_train, X_test, y_train, y_test