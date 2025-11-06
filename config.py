"""
Configuration file
"""

import os

# Data paths
DATA_DIR = "data"
POSITIVE_TRAIN_FILE = os.path.join(DATA_DIR, "positive_train.txt")  # 正样本训练集
NEGATIVE_TRAIN_FILE = os.path.join(DATA_DIR, "negative_train.txt")  # 负样本训练集
TEST_FILE = os.path.join(DATA_DIR, "test.txt")  # 测试集

# Output directories
MODEL_DIR = "models"
os.makedirs(MODEL_DIR, exist_ok=True)

RESULT_DIR = "results"
os.makedirs(RESULT_DIR, exist_ok=True)

PLOT_DIR = "plots"
os.makedirs(PLOT_DIR, exist_ok=True)

# Model parameters
# Naive Bayes
NB_CONFIG = {
    'alpha': 1.0,  # 拉普拉斯平滑参数
}

# Word2Vec
W2V_CONFIG = {
    'vector_size': 100,
    'window': 5,
    'min_count': 2,
    'workers': 4,
    'epochs': 10,
    'sg': 0,  # 0=CBOW, 1=Skip-gram
}

# SVM
SVM_CONFIG = {
    'C': 1.0,
    'kernel': 'rbf',
    'gamma': 'scale',
    'max_iter': 1000,
}

# BERT
BERT_CONFIG = {
    'model_name': 'bert-base-uncased',
    'max_length': 128,
    'batch_size': 16,
    'learning_rate': 2e-5,
    'epochs': 3,
    'warmup_steps': 500,
}

# t-SNE
TSNE_CONFIG = {
    'n_components': 2,
    'perplexity': 30,
    'random_state': 42,
    'n_iter': 1000,
}

# General
RANDOM_SEED = 42
TEST_SIZE = 0.2

