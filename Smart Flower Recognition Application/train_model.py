# train_model.py
import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Veri seti
iris = load_iris()
X, y = iris.data, iris.target

# Eğitim - test ayırma
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model oluştur ve eğit
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Modeli kaydet
joblib.dump(model, "iris_model.pkl")
print("✅ Model kaydedildi: iris_model.pkl")
