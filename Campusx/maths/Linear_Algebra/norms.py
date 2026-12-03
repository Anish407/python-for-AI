import math
import numpy as np


def l1_norm_without_numpy(vector):
    vector = [-3, 4, -12]

    # L1 norm
    l1 = sum(abs(x) for x in vector)

    # L2 norm
    l2 = math.sqrt(sum(x ** 2 for x in vector))

    # L-infinity norm
    linf = max(abs(x) for x in vector)

    print(l1)
    print(l2)
    print(linf)

def l1_norm_with_numpy(vector):
    vector = np.array([-3, 4, -12])

    # L1 norm
    l1 = np.linalg.norm(vector, ord=1)

    # L2 norm
    l2 = np.linalg.norm(vector, ord=2)

    # L-infinity norm
    linf = np.linalg.norm(vector, ord=np.inf)

    print(l1)
    print(l2)
    print(linf)

def distance_between_vectors():
    a = np.array([2, 3])
    b = np.array([5, 7])

    euclidean_distance = np.linalg.norm(a - b, ord=2) # shortest stra
    manhattan_distance = np.linalg.norm(a - b, ord=1)

    print(euclidean_distance)  # 5.0
    print(manhattan_distance)  # 7.0 

def cosine_similarity():
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])

    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    cosine_sim = dot_product / (norm_a * norm_b)

    print(cosine_sim)  # 0.9746318461970762

def distance_from_query_to_documents():
    query = np.array([0.8, 0.6])

    documents = {
        "AWS ECS": np.array([0.9, 0.5]),
        "Docker": np.array([0.7, 0.7]),
        "PostgreSQL": np.array([0.1, 0.9])
    }

    for name, embedding in documents.items():
        distance = np.linalg.norm(query - embedding)
        print(name, round(distance, 4))