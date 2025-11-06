"""
Generate sample data for testing
"""

import os

# 创建data目录
os.makedirs('data', exist_ok=True)

# 正样本示例（正确的论文标题）
positive_samples = [
    "Deep Learning for Computer Vision Applications",
    "Neural Networks and Machine Learning Fundamentals",
    "Natural Language Processing with Transformers",
    "Reinforcement Learning in Robotics",
    "Convolutional Neural Networks for Image Classification",
    "Attention Mechanisms in Sequence-to-Sequence Models",
    "Transfer Learning for Medical Image Analysis",
    "Graph Neural Networks for Social Network Analysis",
    "Generative Adversarial Networks and Their Applications",
    "Recurrent Neural Networks for Time Series Prediction",
    "Bayesian Methods for Machine Learning",
    "Support Vector Machines for Pattern Recognition",
    "Random Forests and Ensemble Methods",
    "Dimensionality Reduction Techniques",
    "Clustering Algorithms and Applications",
    "Semi-Supervised Learning Methods",
    "Active Learning Strategies",
    "Meta-Learning and Few-Shot Learning",
    "Explainable AI and Model Interpretability",
    "Adversarial Examples and Robustness",
    "AutoML and Neural Architecture Search",
    "Federated Learning for Privacy-Preserving ML",
    "Edge Computing and On-Device Machine Learning",
    "Quantum Machine Learning Algorithms",
    "Causal Inference in Machine Learning",
    "Multi-Task Learning Frameworks",
    "Self-Supervised Learning Approaches",
    "Continual Learning and Lifelong Learning",
    "Domain Adaptation Techniques",
    "Zero-Shot and Few-Shot Learning",
]

# 负样本示例（错误提取的标题）
negative_samples = [
    "Call for Papers IEEE Conference 2023",
    "Proceedings of the International Conference",
    "Table of Contents Chapter 1 Introduction",
    "Acknowledgements and References Section",
    "Copyright Notice All Rights Reserved",
    "Figure 1 Illustration of the Proposed Method",
    "Abstract Keywords Machine Learning Deep Learning",
    "Author Information Contact Details Email",
    "Page 1 of 15 Manuscript Draft",
    "References Bibliography Citations",
    "Appendix A Supplementary Materials",
    "Reviewer Comments Response Letter",
    "Submission Guidelines Author Instructions",
    "Editorial Board Members List",
    "Advertisement Special Issue Announcement",
    "Index Terms Subject Categories",
    "Conference Program Schedule Day 1",
    "Poster Session Presentation Slides",
    "Workshop Tutorial Registration",
    "Funding Acknowledgment Grant Number",
    "Ethics Statement Conflict of Interest",
    "Data Availability Statement Supplementary",
    "Received Revised Accepted Published",
    "Volume Issue Number Pages",
    "DOI Digital Object Identifier",
    "ISSN Journal Information",
    "Publisher Location Address",
    "Corresponding Author Footnote",
    "License Creative Commons Attribution",
    "Archive Preprint Version arXiv",
]

# 扩展样本数量
positive_samples_extended = positive_samples * 10
negative_samples_extended = negative_samples * 10

# 保存正样本
with open('data/positive_train.txt', 'w', encoding='utf-8') as f:
    for sample in positive_samples_extended:
        f.write(sample + '\n')

# 保存负样本
with open('data/negative_train.txt', 'w', encoding='utf-8') as f:
    for sample in negative_samples_extended:
        f.write(sample + '\n')

# 创建测试集（混合正负样本）
test_samples = []
for i, sample in enumerate(positive_samples[:15]):
    test_samples.append(f"1\t{sample}")  # 正样本标签为1
for i, sample in enumerate(negative_samples[:15]):
    test_samples.append(f"0\t{sample}")  # 负样本标签为0

# 打乱测试集
import random
random.seed(42)
random.shuffle(test_samples)

# 保存测试集
with open('data/test.txt', 'w', encoding='utf-8') as f:
    for sample in test_samples:
        f.write(sample + '\n')

print("示例数据已创建!")
print(f"正样本训练集: {len(positive_samples_extended)} 条")
print(f"负样本训练集: {len(negative_samples_extended)} 条")
print(f"测试集: {len(test_samples)} 条")
print("\n数据文件已保存到 data/ 目录:")
print("  - data/positive_train.txt")
print("  - data/negative_train.txt")
print("  - data/test.txt")
print("\n您可以用自己的真实数据替换这些文件。")

