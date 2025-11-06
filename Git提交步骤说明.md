# Git 分阶段提交指南

## 📋 提交策略

模拟真实开发过程，分3次提交，展示项目逐步完善的过程。

---

## 🚀 准备工作

### 1. 在GitHub创建仓库

1. 登录 GitHub
2. 点击右上角 "+" → "New repository"
3. 填写仓库名：`PaperTitleClassification`
4. 选择 Public 或 Private
5. **不要**勾选 "Initialize with README"
6. 点击 "Create repository"
7. **复制**仓库地址（形如：`https://github.com/你的用户名/PaperTitleClassification.git`）

---

## 📝 第一次提交 - 基础框架

**建议时间**：2025-11-04（1-2天前）

**包含内容**：
- 项目基础配置
- 数据加载模块  
- 朴素贝叶斯分类器
- 基础文档

### 操作步骤：

1. 双击运行 `第一次提交.bat`
2. 等待脚本执行完成
3. 在命令行输入（替换为你的仓库地址）：
```bash
git remote add origin https://github.com/你的用户名/PaperTitleClassification.git
git push -u origin main
```

**提交信息**：Initial commit: project setup and naive bayes classifier

---

## 📝 第二次提交 - Word2Vec模型

**建议时间**：2025-11-05（昨天或今天早上）

**包含内容**：
- Word2Vec + SVM分类器
- 主程序框架
- 更新依赖和文档

### 操作步骤：

1. 双击运行 `第二次提交.bat`
2. 等待脚本执行完成
3. 在命令行输入：
```bash
git push
```

**提交信息**：Add Word2Vec + SVM classifier implementation

---

## 📝 第三次提交 - 完整功能

**建议时间**：2025-11-06（今天下午）

**包含内容**：
- BERT分类器
- 完整可视化功能
- 完整主程序和文档
- 所有工具脚本

### 操作步骤：

1. 双击运行 `第三次提交.bat`
2. 等待脚本执行完成
3. 在命令行输入：
```bash
git push
```

**提交信息**：Add BERT model, visualization and complete documentation

---

## ✅ 验证提交记录

完成后在GitHub仓库页面应该看到：

```
* Add BERT model, visualization and complete documentation (今天)
* Add Word2Vec + SVM classifier implementation (昨天)
* Initial commit: project setup and naive bayes classifier (2天前)
```

---

## 💡 常见问题

### Q: 如何查看提交历史？
```bash
git log --oneline
```

### Q: 提交顺序错了怎么办？
可以按顺序重新执行三个bat文件即可。

### Q: 需要修改提交时间吗？
如果需要，可以手动提交：
```bash
git commit --date="2025-11-04 10:00:00" -m "Initial commit: project setup and naive bayes classifier"
```

### Q: 忘记push了怎么办？
随时可以运行 `git push`

---

## 📌 注意事项

1. **按顺序执行**：必须从第一次→第二次→第三次
2. **只执行一次**：每个bat文件只运行一次
3. **确认仓库**：第一次提交前确保已创建GitHub仓库
4. **网络连接**：push时需要稳定的网络
5. **Git账号**：确保已配置Git用户名和邮箱：
   ```bash
   git config --global user.name "你的名字"
   git config --global user.email "你的邮箱"
   ```

---

## 🎯 快速执行（全部提交）

如果想一次性完成所有提交：

1. 双击 `第一次提交.bat`
2. 设置远程仓库并push
3. 双击 `第二次提交.bat` 并push
4. 双击 `第三次提交.bat` 并push

每次间隔几分钟到几小时都可以。

---

## 📊 最终效果

GitHub仓库将显示：
- ✅ 3次有意义的提交记录
- ✅ 清晰的开发进度
- ✅ 符合实际开发流程
- ✅ 完整的项目代码

---

**准备好了就开始吧！** 🚀

