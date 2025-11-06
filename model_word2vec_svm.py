"""
Word2Vec + SVM classifier implementation
"""

import os
import joblib
import numpy as np
from gensim.models import Word2Vec
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.metrics import precision_recall_fscore_support
import config
from data_loader import load_data, prepare_data, tokenize


class Word2VecSVMClassifier:
    """Word2Vec + SVM 分类器"""
    
    def __init__(self):
        """初始化"""
        self.word2vec_model = None
        self.svm_classifier = SVC(
            C=config.SVM_CONFIG['C'],
            kernel=config.SVM_CONFIG['kernel'],
            gamma=config.SVM_CONFIG['gamma'],
            max_iter=config.SVM_CONFIG['max_iter'],
            probability=True,  # 启用概率预测
            random_state=config.RANDOM_SEED
        )
        
    def train_word2vec(self, sentences):
        """
        训练Word2Vec模型
        
        Args:
            sentences: 分词后的句子列表
        """
        print("\n训练Word2Vec模型...")
        self.word2vec_model = Word2Vec(
            sentences=sentences,
            vector_size=config.W2V_CONFIG['vector_size'],
            window=config.W2V_CONFIG['window'],
            min_count=config.W2V_CONFIG['min_count'],
            workers=config.W2V_CONFIG['workers'],
            epochs=config.W2V_CONFIG['epochs'],
            sg=config.W2V_CONFIG['sg'],
            seed=config.RANDOM_SEED
        )
        print(f"Word2Vec训练完成! 词汇表大小: {len(self.word2vec_model.wv)}")
    
    def sentence_to_vector(self, sentence):
        """
        将句子转换为向量（取所有词向量的平均）
        
        Args:
            sentence: 分词后的句子
            
        Returns:
            句子向量
        """
        vectors = []
        for word in sentence:
            if word in self.word2vec_model.wv:
                vectors.append(self.word2vec_model.wv[word])
        
        if len(vectors) == 0:
            # 如果句子中没有词在词汇表中，返回零向量
            return np.zeros(config.W2V_CONFIG['vector_size'])
        else:
            # 返回所有词向量的平均值
            return np.mean(vectors, axis=0)
    
    def texts_to_vectors(self, texts):
        """
        将文本列表转换为向量矩阵
        
        Args:
            texts: 文本列表
            
        Returns:
            向量矩阵
        """
        sentences = [tokenize(text) for text in texts]
        vectors = np.array([self.sentence_to_vector(sent) for sent in sentences])
        return vectors
    
    def train(self, X_train, y_train):
        """
        训练模型
        
        Args:
            X_train: 训练文本列表
            y_train: 训练标签
        """
        print("\n" + "="*50)
        print("训练 Word2Vec + SVM 分类器")
        print("="*50)
        
        # 分词
        print("文本分词...")
        train_sentences = [tokenize(text) for text in X_train]
        
        # 训练Word2Vec
        self.train_word2vec(train_sentences)
        
        # 将文本转换为向量
        print("将文本转换为向量...")
        X_train_vectors = self.texts_to_vectors(X_train)
        print(f"向量维度: {X_train_vectors.shape}")
        
        # 训练SVM分类器
        print("训练SVM分类器...")
        self.svm_classifier.fit(X_train_vectors, y_train)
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
        X_test_vectors = self.texts_to_vectors(X_test)
        return self.svm_classifier.predict(X_test_vectors)
    
    def predict_proba(self, X_test):
        """
        预测概率
        
        Args:
            X_test: 测试文本列表
            
        Returns:
            预测概率
        """
        X_test_vectors = self.texts_to_vectors(X_test)
        return self.svm_classifier.predict_proba(X_test_vectors)
    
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
        print("评估 Word2Vec + SVM 分类器")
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
            'model_name': 'Word2Vec + SVM',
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
        return self.texts_to_vectors(X)
    
    def save(self, path=None):
        """保存模型"""
        if path is None:
            w2v_path = os.path.join(config.MODEL_DIR, 'word2vec_model.bin')
            svm_path = os.path.join(config.MODEL_DIR, 'svm_model.pkl')
        else:
            w2v_path = path + '_w2v.bin'
            svm_path = path + '_svm.pkl'
        
        self.word2vec_model.save(w2v_path)
        joblib.dump(self.svm_classifier, svm_path)
        print(f"模型已保存到: {w2v_path} 和 {svm_path}")
    
    def load(self, path=None):
        """加载模型"""
        if path is None:
            w2v_path = os.path.join(config.MODEL_DIR, 'word2vec_model.bin')
            svm_path = os.path.join(config.MODEL_DIR, 'svm_model.pkl')
        else:
            w2v_path = path + '_w2v.bin'
            svm_path = path + '_svm.pkl'
        
        self.word2vec_model = Word2Vec.load(w2v_path)
        self.svm_classifier = joblib.load(svm_path)
        print(f"模型已从 {w2v_path} 和 {svm_path} 加载")
        return self


def train_and_evaluate_w2v_svm():
    """训练和评估Word2Vec + SVM模型"""
    # 加载数据
    train_df, test_df = load_data()
    X_train, y_train, X_test, y_test = prepare_data(train_df, test_df)
    
    # 创建并训练模型
    model = Word2VecSVMClassifier()
    model.train(X_train, y_train)
    
    # 评估模型
    results = model.evaluate(X_test, y_test)
    
    # 保存模型
    model.save()
    
    return model, results


if __name__ == "__main__":
    train_and_evaluate_w2v_svm()

