import pickle
import bz2

print("Loading original similarity matrix...")
similarity = pickle.load(open('similarity.pkl', 'rb'))

print("Compressing... (this might take a minute or two)")
# This creates a new, compressed file called similarity.pbz2
pickle.dump(similarity, bz2.BZ2File('similarity.pbz2', 'w'))

print("Compression complete!")