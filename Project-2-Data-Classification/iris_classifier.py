import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix, f1_score

print("=================================================================")
print("     DECODELABS DATA CLASSIFICATION MACHINE - PROJECT 2      ")
print("=================================================================")

print("[+] Step 1: Extracting Raw Materials (Iris Benchmark Dataset)...")
iris = load_iris()

X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = iris.target

total_samples = len(X)
print("    - Dataset Successfully Loaded: " + str(total_samples) + " Samples Found.")
print("    - Target Categorical Classes: " + str(list(iris.target_names)))
print("    - Dimensions Matrix Layout: " + str(list(X.columns)))
print("") 

print("[+] Step 2: Applying Gatekeeper Scaling (StandardScaler)...")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("    - Raw metrics converted dynamically to balanced distribution (Mean=0, Var=1).")
print("")

print("[+] Step 3: Enforcing Structural Integrity (Train-Test Split)...")

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.20, random_state=42, stratify=y)


train_rows = X_train.shape[0]
test_rows = X_test.shape[0]
print("    - Pattern Recognition Training Matrix Size: " + str(train_rows) + " samples.")
print("    - Independent Validation Testing Matrix Size: " + str(test_rows) + " samples.")
print("")

print("[+] Step 4: Compiling AI Engine (K-Nearest Neighbors Algorithm)...")
knn_model = KNeighborsClassifier(n_neighbors=3)
knn_model.fit(X_train, y_train) # Training happens here!
print("    - Model training optimized. Mathematical decision boundary derived.")
print("")

print("[+] Step 5: Executing Validation Over Unseen Testing Profiles...")
predictions = knn_model.predict(X_test)

print("")
print("==================================================")
print("               FINAL VALIDATION REPORT              ")
print("==================================================")

print("")
print("[A] Confusion Matrix Matrix Distribution:")
matrix_result = confusion_matrix(y_test, predictions)
print(matrix_result)

print("")
print("[B] Comprehensive Metrics Breakdown:")
report_result = classification_report(y_test, predictions, target_names=iris.target_names)
print(report_result)

macro_f1 = f1_score(y_test, predictions, average='macro')
final_score = round(macro_f1, 4)

print("--------------------------------------------------")
print("💡 FINAL OVERALL MODEL PERFORMANCE F1-SCORE: " + str(final_score))
print("==================================================")