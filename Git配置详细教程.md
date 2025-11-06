# Git 配置详细教程

## 第一部分：安装 Git

### Windows 系统

1. **检查是否已安装 Git**
   - 按 `Win + R`，输入 `cmd`，按回车
   - 输入 `git --version`
   - 如果显示版本号（如 `git version 2.x.x`），说明已安装，跳到第二部分
   - 如果提示"不是内部或外部命令"，需要安装

2. **下载 Git**
   - 访问：https://git-scm.com/download/win
   - 下载会自动开始
   - 或者直接下载：https://github.com/git-for-windows/git/releases

3. **安装 Git**
   - 双击下载的安装包
   - 一路点击 "Next"（使用默认设置即可）
   - 最后点击 "Install"
   - 安装完成后点击 "Finish"

4. **验证安装**
   - 重新打开命令行（关闭旧的，重新打开）
   - 输入 `git --version`
   - 应该显示版本号

---

## 第二部分：配置 Git 用户信息（必做）

### 为什么需要配置？
Git 需要知道是谁在提交代码，这样每次提交都会记录作者信息。

### 配置步骤（两种方式）

#### 方式1：使用命令行（推荐）

1. **打开命令行**
   - 按 `Win + R`
   - 输入 `cmd` 或 `powershell`
   - 按回车

2. **配置用户名**
   ```bash
   git config --global user.name "你的名字"
   ```
   
   示例：
   ```bash
   git config --global user.name "Zhang San"
   ```
   
   注意：
   - 引号内填写你想显示的名字
   - 可以是中文或英文
   - 这个名字会显示在GitHub提交记录中

3. **配置邮箱**
   ```bash
   git config --global user.email "你的邮箱@example.com"
   ```
   
   示例：
   ```bash
   git config --global user.email "zhangsan@example.com"
   ```
   
   注意：
   - **建议使用你的GitHub注册邮箱**
   - 如果邮箱和GitHub一致，你的头像会显示在提交记录中
   - 邮箱不会公开显示（除非你在GitHub设置中允许）

4. **验证配置**
   ```bash
   git config --global --list
   ```
   
   应该看到类似输出：
   ```
   user.name=Zhang San
   user.email=zhangsan@example.com
   ```

#### 方式2：手动编辑配置文件

1. **找到配置文件**
   - Windows 位置：`C:\Users\你的用户名\.gitconfig`
   - 或者运行：`notepad %USERPROFILE%\.gitconfig`

2. **编辑文件**
   添加以下内容：
   ```ini
   [user]
       name = 你的名字
       email = 你的邮箱@example.com
   ```

3. **保存文件**

---

## 第三部分：配置 GitHub 身份验证

### 方法A：使用 Personal Access Token（推荐，最安全）

#### 1. 创建 Token

1. **登录 GitHub**
   - 访问：https://github.com

2. **进入设置**
   - 点击右上角头像
   - 选择 "Settings"（设置）

3. **创建 Token**
   - 左侧菜单最底部，点击 "Developer settings"
   - 点击 "Personal access tokens"
   - 点击 "Tokens (classic)"
   - 点击 "Generate new token"
   - 选择 "Generate new token (classic)"

4. **配置 Token**
   - Note（备注）：填写 `PaperTitleClassification Project`
   - Expiration（过期时间）：选择 `90 days` 或 `No expiration`（不过期）
   - 勾选权限：
     - ✅ `repo`（完整仓库访问权限）- 必选
     - 其他不用勾选
   - 点击页面底部 "Generate token"

5. **复制 Token**
   - ⚠️ **重要**：Token 只显示一次！
   - 点击复制按钮，复制 Token（形如：`ghp_xxxxxxxxxxxxxxxxxxxx`）
   - 保存到安全的地方（记事本、密码管理器等）

#### 2. 使用 Token

第一次 push 时，系统会要求输入：
- Username：你的 GitHub 用户名
- Password：粘贴你的 Token（不是 GitHub 密码！）

**Windows 会记住凭据**，下次就不用再输入了。

---

### 方法B：使用 GitHub Desktop（最简单）

1. **下载 GitHub Desktop**
   - 访问：https://desktop.github.com/
   - 下载并安装

2. **登录 GitHub**
   - 打开 GitHub Desktop
   - 点击 "Sign in to GitHub.com"
   - 在浏览器中登录
   - 授权 GitHub Desktop

3. **克隆仓库**
   - File → Clone repository
   - 选择 `PaperTitleClassification`
   - 选择本地路径
   - Clone

4. **使用图形界面提交**
   - 不需要命令行
   - 界面化操作更简单

---

## 第四部分：实战操作（针对你的项目）

### 准备工作

1. **确认 Git 已配置**
   ```bash
   git config --global user.name
   git config --global user.email
   ```
   应该显示你配置的信息

2. **进入项目文件夹**
   ```bash
   cd C:\Users\dream\Desktop\PaperTitleClassification
   ```

---

### 第一次提交完整步骤

#### Step 1: 双击运行 `第一次提交.bat`

这会：
- 初始化 Git 仓库
- 添加基础文件
- 创建第一次提交

#### Step 2: 连接 GitHub 仓库

打开命令行，输入（替换为你的仓库地址）：

```bash
git remote add origin https://github.com/dream123294/PaperTitleClassification.git
```

**你的完整命令就是**：
```bash
git remote add origin https://github.com/dream123294/PaperTitleClassification.git
```

#### Step 3: 推送到 GitHub

```bash
git push -u origin main
```

**首次推送会提示输入**：
```
Username for 'https://github.com': dream123294
Password for 'https://dream123294@github.com': [粘贴你的Token]
```

⚠️ **注意**：
- Username 输入你的 GitHub 用户名：`dream123294`
- Password 输入你的 Token（不是密码！）
- 密码输入时不会显示，直接粘贴后按回车

#### Step 4: 验证成功

刷新你的 GitHub 页面，应该看到代码已上传！

---

### 第二次和第三次提交

更简单！只需：

1. **双击对应的 bat 文件**
   - `第二次提交.bat` 或 `第三次提交.bat`

2. **推送到 GitHub**
   ```bash
   git push
   ```
   
   （不需要再输入用户名密码，Windows 已记住）

---

## 第五部分：常见问题解决

### 问题1：提示"git不是内部或外部命令"

**解决方法**：
1. 重新安装 Git
2. 安装时确保勾选 "Add Git to PATH"
3. 重启命令行

### 问题2：push 时提示 "Authentication failed"

**解决方法**：
- 检查 Token 是否正确
- Token 是否已过期
- Username 是否正确（应该是 `dream123294`）
- 密码框输入的是 Token（不是 GitHub 密码）

### 问题3：提示 "fatal: not a git repository"

**解决方法**：
- 确认在正确的文件夹内：`C:\Users\dream\Desktop\PaperTitleClassification`
- 先运行 `第一次提交.bat` 初始化仓库

### 问题4：中文乱码

**解决方法**：
```bash
git config --global core.quotepath false
git config --global gui.encoding utf-8
git config --global i18n.commitencoding utf-8
```

### 问题5：每次都要输入密码

**解决方法**：
```bash
git config --global credential.helper store
```

下次输入一次后就会记住。

---

## 第六部分：有用的 Git 命令

### 查看状态
```bash
git status
```
显示当前有哪些文件改动

### 查看提交历史
```bash
git log --oneline
```
查看所有提交记录

### 查看远程仓库
```bash
git remote -v
```
查看连接的 GitHub 地址

### 取消上一次提交（慎用）
```bash
git reset --soft HEAD~1
```

---

## 第七部分：快速参考卡

### Git 配置（首次必做）
```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

### 连接 GitHub
```bash
git remote add origin https://github.com/dream123294/PaperTitleClassification.git
```

### 推送代码
```bash
git push -u origin main    # 第一次
git push                   # 之后
```

### 查看配置
```bash
git config --global --list
```

---

## 需要帮助？

- Git 官方文档：https://git-scm.com/doc
- GitHub 帮助：https://docs.github.com/cn
- Git 中文教程：https://www.liaoxuefeng.com/wiki/896043488029600

---

**准备好了吗？开始你的第一次提交吧！** 🚀

