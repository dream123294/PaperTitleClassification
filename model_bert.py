"""
BERT classifier implementation
Supports two approaches:
1. BERT embeddings + SVM
2. BERT fine-tuning
"""

import os
import joblib
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    BertTokenizer, 
    BertModel, 
    BertForSequenceClassification,
    AdamW,
    get_linear_schedule_with_warmup
)
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.metrics import precision_recall_fscore_support
from tqdm import tqdm
import config
from data_loader import load_data, prepare_data


class TextDataset(Dataset):
    """文本数据集"""
    
    def __init__(self, texts, labels, tokenizer, max_length):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        encoding = self.tokenizer.encode_plus(
            text,
            add_special_tokens=True,
            max_length=self.max_length,
            padding='max_length',
            truncation=True,
            return_attention_mask=True,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'label': torch.tensor(label, dtype=torch.long)
        }


class BERTEmbeddingSVMClassifier:
    """BERT Embeddings + SVM 分类器"""
    
    def __init__(self):
        """初始化"""
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"使用设备: {self.device}")
        
        self.tokenizer = BertTokenizer.from_pretrained(config.BERT_CONFIG['model_name'])
        self.bert_model = BertModel.from_pretrained(config.BERT_CONFIG['model_name'])
        self.bert_model.to(self.device)
        self.bert_model.eval()
        
        self.svm_classifier = SVC(
            C=config.SVM_CONFIG['C'],
            kernel=config.SVM_CONFIG['kernel'],
            gamma=config.SVM_CONFIG['gamma'],
            max_iter=config.SVM_CONFIG['max_iter'],
            probability=True,
            random_state=config.RANDOM_SEED
        )
    
    def get_bert_embeddings(self, texts):
        """
        获取BERT embeddings
        
        Args:
            texts: 文本列表
            
        Returns:
            embeddings矩阵
        """
        embeddings = []
        
        with torch.no_grad():
            for text in tqdm(texts, desc="提取BERT embeddings"):
                encoding = self.tokenizer.encode_plus(
                    text,
                    add_special_tokens=True,
                    max_length=config.BERT_CONFIG['max_length'],
                    padding='max_length',
                    truncation=True,
                    return_attention_mask=True,
                    return_tensors='pt'
                )
                
                input_ids = encoding['input_ids'].to(self.device)
                attention_mask = encoding['attention_mask'].to(self.device)
                
                outputs = self.bert_model(input_ids=input_ids, attention_mask=attention_mask)
                # 使用 [CLS] token 的输出作为句子表示
                cls_embedding = outputs.last_hidden_state[:, 0, :].cpu().numpy()
                embeddings.append(cls_embedding[0])
        
        return np.array(embeddings)
    
    def train(self, X_train, y_train):
        """
        训练模型
        
        Args:
            X_train: 训练文本列表
            y_train: 训练标签
        """
        print("\n" + "="*50)
        print("训练 BERT + SVM 分类器")
        print("="*50)
        
        # 获取BERT embeddings
        print("提取训练集BERT embeddings...")
        X_train_embeddings = self.get_bert_embeddings(X_train)
        print(f"Embedding维度: {X_train_embeddings.shape}")
        
        # 训练SVM
        print("训练SVM分类器...")
        self.svm_classifier.fit(X_train_embeddings, y_train)
        print("训练完成!")
        
        return self
    
    def predict(self, X_test):
        """预测"""
        X_test_embeddings = self.get_bert_embeddings(X_test)
        return self.svm_classifier.predict(X_test_embeddings)
    
    def predict_proba(self, X_test):
        """预测概率"""
        X_test_embeddings = self.get_bert_embeddings(X_test)
        return self.svm_classifier.predict_proba(X_test_embeddings)
    
    def evaluate(self, X_test, y_test):
        """评估模型"""
        print("\n" + "="*50)
        print("评估 BERT + SVM 分类器")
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
            'model_name': 'BERT + SVM',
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
        """获取特征向量（用于可视化）"""
        return self.get_bert_embeddings(X)
    
    def save(self, path=None):
        """保存模型"""
        if path is None:
            svm_path = os.path.join(config.MODEL_DIR, 'bert_svm_model.pkl')
        else:
            svm_path = path + '_svm.pkl'
        
        joblib.dump(self.svm_classifier, svm_path)
        print(f"模型已保存到: {svm_path}")
    
    def load(self, path=None):
        """加载模型"""
        if path is None:
            svm_path = os.path.join(config.MODEL_DIR, 'bert_svm_model.pkl')
        else:
            svm_path = path + '_svm.pkl'
        
        self.svm_classifier = joblib.load(svm_path)
        print(f"模型已加载")
        return self


class BERTFineTuneClassifier:
    """BERT Fine-tuning 分类器"""
    
    def __init__(self):
        """初始化"""
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"使用设备: {self.device}")
        
        self.tokenizer = BertTokenizer.from_pretrained(config.BERT_CONFIG['model_name'])
        self.model = BertForSequenceClassification.from_pretrained(
            config.BERT_CONFIG['model_name'],
            num_labels=2
        )
        self.model.to(self.device)
    
    def train(self, X_train, y_train):
        """训练模型"""
        print("\n" + "="*50)
        print("Fine-tuning BERT 分类器")
        print("="*50)
        
        # 创建数据集和数据加载器
        train_dataset = TextDataset(
            X_train, y_train, 
            self.tokenizer, 
            config.BERT_CONFIG['max_length']
        )
        train_loader = DataLoader(
            train_dataset,
            batch_size=config.BERT_CONFIG['batch_size'],
            shuffle=True
        )
        
        # 优化器和学习率调度器
        optimizer = AdamW(self.model.parameters(), lr=config.BERT_CONFIG['learning_rate'])
        total_steps = len(train_loader) * config.BERT_CONFIG['epochs']
        scheduler = get_linear_schedule_with_warmup(
            optimizer,
            num_warmup_steps=config.BERT_CONFIG['warmup_steps'],
            num_training_steps=total_steps
        )
        
        # 训练循环
        self.model.train()
        for epoch in range(config.BERT_CONFIG['epochs']):
            print(f"\nEpoch {epoch + 1}/{config.BERT_CONFIG['epochs']}")
            total_loss = 0
            
            progress_bar = tqdm(train_loader, desc="Training")
            for batch in progress_bar:
                optimizer.zero_grad()
                
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['label'].to(self.device)
                
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels
                )
                
                loss = outputs.loss
                total_loss += loss.item()
                
                loss.backward()
                torch.nn.utils.clip_grad_norm_(self.model.parameters(), 1.0)
                optimizer.step()
                scheduler.step()
                
                progress_bar.set_postfix({'loss': loss.item()})
            
            avg_loss = total_loss / len(train_loader)
            print(f"平均损失: {avg_loss:.4f}")
        
        print("训练完成!")
        return self
    
    def predict(self, X_test):
        """预测"""
        self.model.eval()
        predictions = []
        
        with torch.no_grad():
            for text in tqdm(X_test, desc="预测"):
                encoding = self.tokenizer.encode_plus(
                    text,
                    add_special_tokens=True,
                    max_length=config.BERT_CONFIG['max_length'],
                    padding='max_length',
                    truncation=True,
                    return_attention_mask=True,
                    return_tensors='pt'
                )
                
                input_ids = encoding['input_ids'].to(self.device)
                attention_mask = encoding['attention_mask'].to(self.device)
                
                outputs = self.model(input_ids=input_ids, attention_mask=attention_mask)
                _, pred = torch.max(outputs.logits, dim=1)
                predictions.append(pred.cpu().numpy()[0])
        
        return np.array(predictions)
    
    def evaluate(self, X_test, y_test):
        """评估模型"""
        print("\n" + "="*50)
        print("评估 BERT Fine-tuning 分类器")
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
            'model_name': 'BERT Fine-tuning',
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
    
    def save(self, path=None):
        """保存模型"""
        if path is None:
            path = os.path.join(config.MODEL_DIR, 'bert_finetuned')
        
        self.model.save_pretrained(path)
        self.tokenizer.save_pretrained(path)
        print(f"模型已保存到: {path}")
    
    def load(self, path=None):
        """加载模型"""
        if path is None:
            path = os.path.join(config.MODEL_DIR, 'bert_finetuned')
        
        self.model = BertForSequenceClassification.from_pretrained(path)
        self.tokenizer = BertTokenizer.from_pretrained(path)
        self.model.to(self.device)
        print(f"模型已加载")
        return self


def train_and_evaluate_bert(use_svm=True):
    """
    训练和评估BERT模型
    
    Args:
        use_svm: True使用BERT+SVM, False使用Fine-tuning
    """
    # 加载数据
    train_df, test_df = load_data()
    X_train, y_train, X_test, y_test = prepare_data(train_df, test_df)
    
    if use_svm:
        # BERT + SVM
        model = BERTEmbeddingSVMClassifier()
    else:
        # BERT Fine-tuning
        model = BERTFineTuneClassifier()
    
    # 训练模型
    model.train(X_train, y_train)
    
    # 评估模型
    results = model.evaluate(X_test, y_test)
    
    # 保存模型
    model.save()
    
    return model, results


if __name__ == "__main__":
    # 可以选择使用 BERT+SVM 或 BERT Fine-tuning
    # use_svm=True: BERT+SVM (更快，适合小数据集)
    # use_svm=False: BERT Fine-tuning (效果更好，但需要更多时间和资源)
    train_and_evaluate_bert(use_svm=True)

