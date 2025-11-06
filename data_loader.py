"""
Data loading and preprocessing
"""

import os
import re
import pandas as pd
import numpy as np
from typing import Tuple, List
from sklearn.model_selection import train_test_split
import config


def load_data() -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    加载训练集和测试集数据
    
    Returns:
        train_df: 训练集 DataFrame (columns: text, label)
        test_df: 测试集 DataFrame (columns: text, label)
    """
    print("正在加载数据...")
    
    # 读取正样本
    if os.path.exists(config.POSITIVE_TRAIN_FILE):
        with open(config.POSITIVE_TRAIN_FILE, 'r', encoding='utf-8') as f:
            positive_samples = f.readlines()
        positive_samples = [line.strip() for line in positive_samples if line.strip()]
        print(f"加载正样本数量: {len(positive_samples)}")
    else:
        print(f"警告: 未找到正样本文件 {config.POSITIVE_TRAIN_FILE}")
        positive_samples = []
    
    # 读取负样本
    if os.path.exists(config.NEGATIVE_TRAIN_FILE):
        with open(config.NEGATIVE_TRAIN_FILE, 'r', encoding='utf-8') as f:
            negative_samples = f.readlines()
        negative_samples = [line.strip() for line in negative_samples if line.strip()]
        print(f"加载负样本数量: {len(negative_samples)}")
    else:
        print(f"警告: 未找到负样本文件 {config.NEGATIVE_TRAIN_FILE}")
        negative_samples = []
    
    # 构建训练集 DataFrame
    train_data = []
    for text in positive_samples:
        train_data.append({'text': text, 'label': 1})  # 1 = 正确标题
    for text in negative_samples:
        train_data.append({'text': text, 'label': 0})  # 0 = 错误标题
    
    train_df = pd.DataFrame(train_data)
    
    # 读取测试集
    if os.path.exists(config.TEST_FILE):
        test_data = []
        with open(config.TEST_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                # 假设测试集格式为: label\ttext 或 text\tlabel
                parts = line.split('\t')
                if len(parts) == 2:
                    # 尝试判断哪个是标签
                    if parts[0] in ['0', '1']:
                        label, text = int(parts[0]), parts[1]
                    elif parts[1] in ['0', '1']:
                        text, label = parts[0], int(parts[1])
                    else:
                        # 默认第一个是文本，第二个是标签
                        text, label = parts[0], int(parts[1])
                    test_data.append({'text': text, 'label': label})
                else:
                    # 如果没有标签，默认为0
                    test_data.append({'text': line, 'label': 0})
        
        test_df = pd.DataFrame(test_data)
        print(f"加载测试集数量: {len(test_df)}")
    else:
        print(f"警告: 未找到测试文件 {config.TEST_FILE}")
        # 如果没有测试集，从训练集中划分
        if len(train_df) > 0:
            train_df, test_df = train_test_split(
                train_df, 
                test_size=config.TEST_SIZE, 
                random_state=config.RANDOM_SEED,
                stratify=train_df['label']
            )
            print(f"从训练集划分出测试集，数量: {len(test_df)}")
        else:
            test_df = pd.DataFrame(columns=['text', 'label'])
    
    # 打乱训练集
    train_df = train_df.sample(frac=1, random_state=config.RANDOM_SEED).reset_index(drop=True)
    
    print(f"\n训练集总数: {len(train_df)}")
    print(f"  - 正样本: {sum(train_df['label'] == 1)}")
    print(f"  - 负样本: {sum(train_df['label'] == 0)}")
    print(f"测试集总数: {len(test_df)}")
    print(f"  - 正样本: {sum(test_df['label'] == 1)}")
    print(f"  - 负样本: {sum(test_df['label'] == 0)}")
    
    return train_df, test_df


def preprocess_text(text: str) -> str:
    """
    文本预处理
    
    Args:
        text: 原始文本
        
    Returns:
        处理后的文本
    """
    # 转小写
    text = text.lower()
    
    # 移除特殊字符，只保留字母、数字和空格
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    
    # 移除多余空格
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


def tokenize(text: str) -> List[str]:
    """
    简单分词（按空格分割）
    
    Args:
        text: 预处理后的文本
        
    Returns:
        词列表
    """
    return text.split()


def prepare_data(train_df: pd.DataFrame, test_df: pd.DataFrame) -> Tuple:
    """
    准备数据用于模型训练
    
    Args:
        train_df: 训练集
        test_df: 测试集
        
    Returns:
        X_train, y_train, X_test, y_test
    """
    # 预处理文本
    train_df['processed_text'] = train_df['text'].apply(preprocess_text)
    test_df['processed_text'] = test_df['text'].apply(preprocess_text)
    
    X_train = train_df['processed_text'].values
    y_train = train_df['label'].values
    X_test = test_df['processed_text'].values
    y_test = test_df['label'].values
    
    return X_train, y_train, X_test, y_test


if __name__ == "__main__":
    # 测试数据加载
    train_df, test_df = load_data()
    X_train, y_train, X_test, y_test = prepare_data(train_df, test_df)
    print("\n数据样本:")
    print(train_df.head())

