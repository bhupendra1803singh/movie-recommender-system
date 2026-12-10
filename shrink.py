import pickle
import numpy as np

similarity = pickle.load(open('similarity.pkl', 'rb'))
print("Original dtype:", np.asarray(similarity).dtype)

small = np.asarray(similarity, dtype=np.float16)
pickle.dump(small, open('similarity_small.pkl', 'wb'))
print("Done")