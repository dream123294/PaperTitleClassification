"""
Visualization module
t-SNE dimensionality reduction and performance comparison
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.manifold import TSNE
import pandas as pd
import config

# 设置中文字体（Windows系统）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号


def plot_tsne_2d(features, labels, title, save_path=None):
    """
    使用t-SNE将特征降维到2D并可视化
    
    Args:
        features: 特征矩阵
        labels: 标签
        title: 图表标题
        save_path: 保存路径
    """
    print(f"\n正在进行t-SNE降维可视化: {title}")
    
    # t-SNE降维
    tsne = TSNE(
        n_components=config.TSNE_CONFIG['n_components'],
        perplexity=config.TSNE_CONFIG['perplexity'],
        random_state=config.TSNE_CONFIG['random_state'],
        n_iter=config.TSNE_CONFIG['n_iter']
    )
    features_2d = tsne.fit_transform(features)
    
    # 绘图
    plt.figure(figsize=(10, 8))
    
    # 分别绘制正样本和负样本
    mask_positive = labels == 1
    mask_negative = labels == 0
    
    plt.scatter(
        features_2d[mask_negative, 0], 
        features_2d[mask_negative, 1],
        c='red', 
        label='错误标题 (负样本)',
        alpha=0.6,
        s=50
    )
    
    plt.scatter(
        features_2d[mask_positive, 0], 
        features_2d[mask_positive, 1],
        c='green', 
        label='正确标题 (正样本)',
        alpha=0.6,
        s=50
    )
    
    plt.title(title, fontsize=16, fontweight='bold')
    plt.xlabel('t-SNE 维度 1', fontsize=12)
    plt.ylabel('t-SNE 维度 2', fontsize=12)
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"图表已保存到: {save_path}")
    
    plt.tight_layout()
    plt.close()


def plot_model_comparison(results_list, save_path=None):
    """
    绘制多个模型的性能对比图
    
    Args:
        results_list: 结果列表，每个元素是一个字典
        save_path: 保存路径
    """
    print("\n正在绘制模型性能对比图...")
    
    # 提取数据
    model_names = [r['model_name'] for r in results_list]
    
    metrics = {
        'Accuracy': [r['accuracy'] for r in results_list],
        'Precision': [r['precision'] for r in results_list],
        'Recall': [r['recall'] for r in results_list],
        'F1 Score': [r['f1'] for r in results_list],
    }
    
    # 创建DataFrame
    df = pd.DataFrame(metrics, index=model_names)
    
    # 绘制柱状图
    fig, ax = plt.subplots(figsize=(12, 6))
    
    x = np.arange(len(model_names))
    width = 0.2
    multiplier = 0
    
    colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12']
    
    for i, (metric, values) in enumerate(metrics.items()):
        offset = width * multiplier
        bars = ax.bar(x + offset, values, width, label=metric, color=colors[i])
        
        # 在柱子上添加数值标签
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.3f}',
                   ha='center', va='bottom', fontsize=9)
        
        multiplier += 1
    
    ax.set_xlabel('模型', fontsize=12, fontweight='bold')
    ax.set_ylabel('分数', fontsize=12, fontweight='bold')
    ax.set_title('三种模型性能对比', fontsize=16, fontweight='bold')
    ax.set_xticks(x + width * 1.5)
    ax.set_xticklabels(model_names)
    ax.legend(loc='upper left', fontsize=10)
    ax.set_ylim(0, 1.1)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"对比图已保存到: {save_path}")
    
    plt.close()


def plot_macro_micro_comparison(results_list, save_path=None):
    """
    绘制Macro和Micro平均指标对比
    
    Args:
        results_list: 结果列表
        save_path: 保存路径
    """
    print("\n正在绘制Macro/Micro指标对比图...")
    
    model_names = [r['model_name'] for r in results_list]
    
    # 准备数据
    data = {
        'F1 (Binary)': [r['f1'] for r in results_list],
        'F1 (Macro)': [r['f1_macro'] for r in results_list],
        'F1 (Micro)': [r['f1_micro'] for r in results_list],
    }
    
    df = pd.DataFrame(data, index=model_names)
    
    # 绘图
    fig, ax = plt.subplots(figsize=(10, 6))
    df.plot(kind='bar', ax=ax, color=['#3498db', '#e74c3c', '#2ecc71'])
    
    ax.set_xlabel('模型', fontsize=12, fontweight='bold')
    ax.set_ylabel('F1 分数', fontsize=12, fontweight='bold')
    ax.set_title('不同平均方式的F1分数对比', fontsize=16, fontweight='bold')
    ax.set_xticklabels(model_names, rotation=0)
    ax.legend(fontsize=10)
    ax.set_ylim(0, 1.1)
    ax.grid(True, alpha=0.3, axis='y')
    
    # 添加数值标签
    for container in ax.containers:
        ax.bar_label(container, fmt='%.3f', fontsize=9)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Macro/Micro对比图已保存到: {save_path}")
    
    plt.close()


def plot_confusion_matrices(results_list, save_path=None):
    """
    绘制所有模型的混淆矩阵
    
    Args:
        results_list: 结果列表
        save_path: 保存路径
    """
    print("\n正在绘制混淆矩阵...")
    
    n_models = len(results_list)
    fig, axes = plt.subplots(1, n_models, figsize=(6*n_models, 5))
    
    if n_models == 1:
        axes = [axes]
    
    for i, results in enumerate(results_list):
        from sklearn.metrics import confusion_matrix
        cm = confusion_matrix(results['y_test'], results['y_pred'])
        
        sns.heatmap(
            cm, 
            annot=True, 
            fmt='d', 
            cmap='Blues',
            xticklabels=['错误标题', '正确标题'],
            yticklabels=['错误标题', '正确标题'],
            ax=axes[i]
        )
        
        axes[i].set_title(f'{results["model_name"]} 混淆矩阵', 
                         fontsize=14, fontweight='bold')
        axes[i].set_xlabel('预测标签', fontsize=12)
        axes[i].set_ylabel('真实标签', fontsize=12)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"混淆矩阵已保存到: {save_path}")
    
    plt.close()


def create_all_visualizations(models_with_data, results_list):
    """
    创建所有可视化图表
    
    Args:
        models_with_data: 字典，包含模型和数据 {model_name: (model, X_train, X_test, y_train, y_test)}
        results_list: 评估结果列表
    """
    print("\n" + "="*50)
    print("生成可视化图表")
    print("="*50)
    
    # 1. 模型性能对比
    plot_model_comparison(
        results_list,
        save_path=os.path.join(config.PLOT_DIR, 'model_comparison.png')
    )
    
    # 2. Macro/Micro对比
    plot_macro_micro_comparison(
        results_list,
        save_path=os.path.join(config.PLOT_DIR, 'macro_micro_comparison.png')
    )
    
    # 3. 混淆矩阵
    plot_confusion_matrices(
        results_list,
        save_path=os.path.join(config.PLOT_DIR, 'confusion_matrices.png')
    )
    
    # 4. t-SNE可视化（每个模型）
    for model_name, (model, X_train, X_test, y_train, y_test) in models_with_data.items():
        # 训练集可视化
        print(f"\n处理 {model_name} 训练集...")
        if hasattr(model, 'get_feature_vectors'):
            train_features = model.get_feature_vectors(X_train[:500])  # 限制样本数以加快速度
            plot_tsne_2d(
                train_features,
                y_train[:500],
                f'{model_name} - 训练集 t-SNE 可视化',
                save_path=os.path.join(config.PLOT_DIR, f'tsne_{model_name}_train.png')
            )
        
        # 测试集可视化
        print(f"处理 {model_name} 测试集...")
        if hasattr(model, 'get_feature_vectors'):
            test_features = model.get_feature_vectors(X_test)
            plot_tsne_2d(
                test_features,
                y_test,
                f'{model_name} - 测试集 t-SNE 可视化',
                save_path=os.path.join(config.PLOT_DIR, f'tsne_{model_name}_test.png')
            )
    
    print("\n所有可视化图表已生成!")
    print(f"图表保存在: {config.PLOT_DIR}")


if __name__ == "__main__":
    # 示例
    results_list = [
        {
            'model_name': 'Naive Bayes',
            'accuracy': 0.85,
            'precision': 0.83,
            'recall': 0.87,
            'f1': 0.85,
            'f1_macro': 0.84,
            'f1_micro': 0.85,
        },
        {
            'model_name': 'Word2Vec + SVM',
            'accuracy': 0.88,
            'precision': 0.86,
            'recall': 0.90,
            'f1': 0.88,
            'f1_macro': 0.87,
            'f1_micro': 0.88,
        },
        {
            'model_name': 'BERT',
            'accuracy': 0.92,
            'precision': 0.91,
            'recall': 0.93,
            'f1': 0.92,
            'f1_macro': 0.91,
            'f1_micro': 0.92,
        }
    ]
    
    plot_model_comparison(results_list)
    plot_macro_micro_comparison(results_list)

