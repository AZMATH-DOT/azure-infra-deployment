import joblib
from sklearn.linear_model import LogisticRegression
import numpy as np
import os

# Create a simple model
X = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
y = np.array([0, 0, 1, 1])
model = LogisticRegression()
model.fit(X, y)

# Save to src directory
output_path = os.path.join('ai-infrastructure', 'src', 'model.pkl')
os.makedirs(os.path.dirname(output_path), exist_ok=True)
joblib.dump(model, output_path)
print(f"Dummy model saved to {output_path}")
