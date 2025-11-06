# Paper Title Classification

本项目实现了基于机器学习的论文标题分类系统，用于识别CiteSeer中错误提取的论文标题。

## 实现方法

1. **朴素贝叶斯分类器** - 基于TF-IDF特征的文本分类
2. **Word2Vec + SVM** - 基于词向量的分类方法
3. **BERT模型** - 基于预训练语言模型的分类

## 目录结构

```
.
├── config.py                 # 配置参数
├── data_loader.py            # 数据加载
├── model_naive_bayes.py      # 朴素贝叶斯实现
├── model_word2vec_svm.py     # Word2Vec+SVM实现
├── model_bert.py             # BERT实现
├── visualization.py          # 结果可视化
├── main.py                   # 主程序入口
├── requirements.txt          # Python依赖
├── data/                     # 数据文件
├── models/                   # 模型输出
├── results/                  # 评估结果
└── plots/                    # 可视化图表
```

## 使用说明

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 准备数据

将数据文件放入 `data/` 目录：
- `positive_train.txt` - 正样本（正确标题），每行一个
- `negative_train.txt` - 负样本（错误标题），每行一个  
- `test.txt` - 测试集，格式：`标签\t文本` 或 `文本\t标签`

### 3. 运行实验

**运行所有模型：**
```bash
python main.py
```

**运行指定模型：**
```bash
python main.py --model nb      # 朴素贝叶斯
python main.py --model w2v     # Word2Vec+SVM
python main.py --model bert    # BERT
```

**使用BERT Fine-tuning：**
```bash
python main.py --bert-finetune
```

### 4. 查看结果

运行完成后生成：
- `models/` - 训练好的模型文件
- `results/results.json` - 性能指标
- `plots/` - 可视化图表（性能对比、t-SNE降维、混淆矩阵等）

## 评估指标

- Accuracy - 准确率
- Precision - 精确率
- Recall - 召回率
- F1 Score - F1分数（含Binary、Macro、Micro）
- Confusion Matrix - 混淆矩阵

## 参数配置

模型参数可在 `config.py` 中调整，包括：
- 朴素贝叶斯：平滑参数
- Word2Vec：向量维度、窗口大小、训练轮数等
- SVM：正则化参数、核函数类型
- BERT：预训练模型、批次大小、学习率等
- t-SNE：降维参数、困惑度等

## 注意事项

- 首次运行BERT会自动下载预训练模型（约400MB）
- BERT Fine-tuning建议使用GPU
- 如遇内存不足，可减小 `config.py` 中的 `batch_size`
- Python版本要求 3.7+

## 依赖库

- numpy, pandas - 数据处理
- scikit-learn - 机器学习算法
- gensim - Word2Vec实现
- transformers, torch - BERT实现
- matplotlib, seaborn - 可视化

