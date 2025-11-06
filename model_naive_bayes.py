"""
Naive Bayes classifier implementation
"""

import os
import joblib
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.metrics import precision_recall_fscore_support
import config
from data_loader import load_data, prepare_data


class NaiveBayesClassifier:
    """朴素贝叶斯分类器"""
    
    def __init__(self, use_tfidf=True):
        """
        初始化
        
        Args:
            use_tfidf: 是否使用TF-IDF特征，否则使用词频特征
        """
        self.use_tfidf = use_tfidf
        
        if use_tfidf:
            self.vectorizer = TfidfVectorizer(
                max_features=5000,
                ngram_range=(1, 2),  # 使用unigram和bigram
                min_df=2,
                max_df=0.8
            )
        else:
            self.vectorizer = CountVectorizer(
                max_features=5000,
                ngram_range=(1, 2),
                min_df=2,
                max_df=0.8
            )
        
        self.classifier = MultinomialNB(alpha=config.NB_CONFIG['alpha'])
        
    def train(self, X_train, y_train):
        """
        训练模型
        
        Args:
            X_train: 训练文本列表
            y_train: 训练标签
        """
        print("\n" + "="*50)
        print("训练朴素贝叶斯分类器")
        print("="*50)
        
        # 特征提取
        print("提取文本特征...")
        X_train_features = self.vectorizer.fit_transform(X_train)
        print(f"特征维度: {X_train_features.shape}")
        
        # 训练分类器
        print("训练分类器...")
        self.classifier.fit(X_train_features, y_train)
        print("训练完成!")
        
        return self
    
    def predict(self, X_test):
        """
        预测
        
        Args:
            X_test: 测试文本列表
            
        Returns:
            预测标签
        """
        X_test_features = self.vectorizer.transform(X_test)
        return self.classifier.predict(X_test_features)
    
    def predict_proba(self, X_test):
        """
        预测概率
        
        Args:
            X_test: 测试文本列表
            
        Returns:
            预测概率
        """
        X_test_features = self.vectorizer.transform(X_test)
        return self.classifier.predict_proba(X_test_features)
    
    def evaluate(self, X_test, y_test):
        """
        评估模型
        
        Args:
            X_test: 测试文本列表
            y_test: 测试标签
            
        Returns:
            评估结果字典
        """
        print("\n" + "="*50)
        print("评估朴素贝叶斯分类器")
        print("="*50)
        
        y_pred = self.predict(X_test)
        
        # 计算各项指标
        accuracy = accuracy_score(y_test, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(
            y_test, y_pred, average='binary'
        )
        precision_macro, recall_macro, f1_macro, _ = precision_recall_fscore_support(
            y_test, y_pred, average='macro'
        )
        precision_micro, recall_micro, f1_micro, _ = precision_recall_fscore_support(
            y_test, y_pred, average='micro'
        )
        
        # 打印结果
        print(f"\n准确率 (Accuracy): {accuracy:.4f}")
        print(f"\n二分类指标:")
        print(f"  精确率 (Precision): {precision:.4f}")
        print(f"  召回率 (Recall): {recall:.4f}")
        print(f"  F1分数: {f1:.4f}")
        print(f"\nMacro平均:")
        print(f"  精确率: {precision_macro:.4f}")
        print(f"  召回率: {recall_macro:.4f}")
        print(f"  F1分数: {f1_macro:.4f}")
        print(f"\nMicro平均:")
        print(f"  精确率: {precision_micro:.4f}")
        print(f"  召回率: {recall_micro:.4f}")
        print(f"  F1分数: {f1_micro:.4f}")
        
        print("\n混淆矩阵:")
        print(confusion_matrix(y_test, y_pred))
        
        print("\n详细分类报告:")
        print(classification_report(y_test, y_pred, 
                                   target_names=['错误标题', '正确标题']))
        
        return {
            'model_name': 'Naive Bayes',
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'precision_macro': precision_macro,
            'recall_macro': recall_macro,
            'f1_macro': f1_macro,
            'precision_micro': precision_micro,
            'recall_micro': recall_micro,
            'f1_micro': f1_micro,
            'y_pred': y_pred,
            'y_test': y_test
        }
    
    def get_feature_vectors(self, X):
        """
        获取特征向量（用于可视化）
        
        Args:
            X: 文本列表
            
        Returns:
            特征向量矩阵
        """
        return self.vectorizer.transform(X).toarray()
    
    def save(self, path=None):
        """保存模型"""
        if path is None:
            path = os.path.join(config.MODEL_DIR, 'naive_bayes_model.pkl')
        joblib.dump({
            'vectorizer': self.vectorizer,
            'classifier': self.classifier,
            'use_tfidf': self.use_tfidf
        }, path)
        print(f"模型已保存到: {path}")
    
    def load(self, path=None):
        """加载模型"""
        if path is None:
            path = os.path.join(config.MODEL_DIR, 'naive_bayes_model.pkl')
        data = joblib.load(path)
        self.vectorizer = data['vectorizer']
        self.classifier = data['classifier']
        self.use_tfidf = data['use_tfidf']
        print(f"模型已从 {path} 加载")
        return self


def train_and_evaluate_nb():
    """训练和评估朴素贝叶斯模型"""
    # 加载数据
    train_df, test_df = load_data()
    X_train, y_train, X_test, y_test = prepare_data(train_df, test_df)
    
    # 创建并训练模型
    model = NaiveBayesClassifier(use_tfidf=True)
    model.train(X_train, y_train)
    
    # 评估模型
    results = model.evaluate(X_test, y_test)
    
    # 保存模型
    model.save()
    
    return model, results


if __name__ == "__main__":
    train_and_evaluate_nb()

