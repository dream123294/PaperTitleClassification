"""
Main program - train and evaluate all models
"""

import os
import json
import argparse
import config
from data_loader import load_data, prepare_data
from model_naive_bayes import NaiveBayesClassifier
from model_word2vec_svm import Word2VecSVMClassifier
from model_bert import BERTEmbeddingSVMClassifier, BERTFineTuneClassifier
from visualization import create_all_visualizations


def run_all_models(use_bert_finetune=False):
    """
    运行所有三个模型并进行对比
    
    Args:
        use_bert_finetune: 是否使用BERT Fine-tuning（否则使用BERT+SVM）
    """
    print("="*70)
    print(" "*20 + "论文标题错误分类实验")
    print("="*70)
    
    # 1. 加载数据
    print("\n【步骤1】加载数据")
    train_df, test_df = load_data()
    X_train, y_train, X_test, y_test = prepare_data(train_df, test_df)
    
    results_list = []
    models_with_data = {}
    
    # 2. 训练和评估 Naive Bayes
    print("\n" + "="*70)
    print("【步骤2】Naive Bayes 模型")
    print("="*70)
    nb_model = NaiveBayesClassifier(use_tfidf=True)
    nb_model.train(X_train, y_train)
    nb_results = nb_model.evaluate(X_test, y_test)
    nb_model.save()
    results_list.append(nb_results)
    models_with_data['NaiveBayes'] = (nb_model, X_train, X_test, y_train, y_test)
    
    # 3. 训练和评估 Word2Vec + SVM
    print("\n" + "="*70)
    print("【步骤3】Word2Vec + SVM 模型")
    print("="*70)
    w2v_model = Word2VecSVMClassifier()
    w2v_model.train(X_train, y_train)
    w2v_results = w2v_model.evaluate(X_test, y_test)
    w2v_model.save()
    results_list.append(w2v_results)
    models_with_data['Word2Vec_SVM'] = (w2v_model, X_train, X_test, y_train, y_test)
    
    # 4. 训练和评估 BERT
    print("\n" + "="*70)
    if use_bert_finetune:
        print("【步骤4】BERT Fine-tuning 模型")
    else:
        print("【步骤4】BERT + SVM 模型")
    print("="*70)
    
    if use_bert_finetune:
        bert_model = BERTFineTuneClassifier()
    else:
        bert_model = BERTEmbeddingSVMClassifier()
    
    bert_model.train(X_train, y_train)
    bert_results = bert_model.evaluate(X_test, y_test)
    bert_model.save()
    results_list.append(bert_results)
    models_with_data['BERT'] = (bert_model, X_train, X_test, y_train, y_test)
    
    # 5. 生成对比报告
    print("\n" + "="*70)
    print("【步骤5】生成性能对比报告")
    print("="*70)
    
    print("\n" + "="*70)
    print("最终性能对比汇总")
    print("="*70)
    print(f"{'模型':<20} {'准确率':<10} {'精确率':<10} {'召回率':<10} {'F1分数':<10}")
    print("-"*70)
    for r in results_list:
        print(f"{r['model_name']:<20} {r['accuracy']:<10.4f} {r['precision']:<10.4f} "
              f"{r['recall']:<10.4f} {r['f1']:<10.4f}")
    print("="*70)
    
    # 保存结果到JSON
    results_file = os.path.join(config.RESULT_DIR, 'results.json')
    with open(results_file, 'w', encoding='utf-8') as f:
        # 移除不能序列化的字段
        results_to_save = []
        for r in results_list:
            r_copy = r.copy()
            r_copy.pop('y_pred', None)
            r_copy.pop('y_test', None)
            results_to_save.append(r_copy)
        json.dump(results_to_save, f, indent=4, ensure_ascii=False)
    print(f"\n结果已保存到: {results_file}")
    
    # 6. 生成可视化
    print("\n" + "="*70)
    print("【步骤6】生成可视化图表")
    print("="*70)
    create_all_visualizations(models_with_data, results_list)
    
    print("\n" + "="*70)
    print("所有任务完成!")
    print("="*70)
    print(f"\n结果保存位置:")
    print(f"  - 模型文件: {config.MODEL_DIR}/")
    print(f"  - 评估结果: {config.RESULT_DIR}/")
    print(f"  - 可视化图表: {config.PLOT_DIR}/")
    print("="*70)


def run_single_model(model_name, use_bert_finetune=False):
    """
    运行单个模型
    
    Args:
        model_name: 模型名称 ('nb', 'w2v', 'bert')
        use_bert_finetune: BERT是否使用fine-tuning
    """
    # 加载数据
    train_df, test_df = load_data()
    X_train, y_train, X_test, y_test = prepare_data(train_df, test_df)
    
    if model_name == 'nb':
        model = NaiveBayesClassifier(use_tfidf=True)
        model.train(X_train, y_train)
        results = model.evaluate(X_test, y_test)
        model.save()
        
    elif model_name == 'w2v':
        model = Word2VecSVMClassifier()
        model.train(X_train, y_train)
        results = model.evaluate(X_test, y_test)
        model.save()
        
    elif model_name == 'bert':
        if use_bert_finetune:
            model = BERTFineTuneClassifier()
        else:
            model = BERTEmbeddingSVMClassifier()
        model.train(X_train, y_train)
        results = model.evaluate(X_test, y_test)
        model.save()
    
    else:
        raise ValueError(f"未知模型: {model_name}")
    
    print("\n模型训练和评估完成!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='论文标题错误分类实验')
    parser.add_argument(
        '--model', 
        type=str, 
        choices=['all', 'nb', 'w2v', 'bert'],
        default='all',
        help='选择要运行的模型: all(全部), nb(朴素贝叶斯), w2v(Word2Vec+SVM), bert(BERT)'
    )
    parser.add_argument(
        '--bert-finetune',
        action='store_true',
        help='使用BERT Fine-tuning而不是BERT+SVM'
    )
    
    args = parser.parse_args()
    
    if args.model == 'all':
        run_all_models(use_bert_finetune=args.bert_finetune)
    else:
        run_single_model(args.model, use_bert_finetune=args.bert_finetune)

