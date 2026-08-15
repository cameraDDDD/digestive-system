---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---

# 使用 GitHub 个人访问令牌（PAT）推送私有仓库代码

### **使用 GitHub 个人访问令牌（PAT）推送私有仓库代码**

GitHub 不再支持直接使用账号密码进行身份验证，所以需要使用 **Personal Access Token (PAT)** 来代替密码进行身份验证。下面是详细的操作步骤：

------

## **第 1 步：生成 GitHub 个人访问令牌（PAT）**

在 GitHub 账户中生成一个访问令牌：

1. 进入 GitHub 网站：[GitHub 个人设置](https://github.com/settings/tokens)

2. 点击 **"Generate new token (classic)"**（生成新的令牌）

3. 填写 **Note**（标注令牌用途，例如 "Git push access"）

4. 设置 **Expiration**（过期时间）：可以选择 30 天、60 天、90 天，或 **No Expiration**（永不过期）

5. 在 

   "Select scopes"（选择权限）

    中勾选以下选项：

   + `repo`（访问私有仓库所必需）
   + `workflow`（如果要使用 GitHub Actions）
   + `write:packages`（如果需要管理 GitHub Packages）

6. 滑到底部，点击 **"Generate token"**（生成令牌）

7. **复制** 生成的令牌并保存到本地（这个令牌 **只会显示一次**，请妥善保存）

------

## **第 2 步：在 Git 认证时使用 PAT 代替密码**

在 Git 远程仓库 URL 中直接使用 PAT 进行身份验证。

### **方法 1：临时使用（每次 push 需要输入）**

在 `git push` 时，将用户名部分替换为 `TOKEN@`：

```bash
git push https://TOKEN@github.com/你的用户名/你的仓库名.git
```

示例：

```bash
git push https://ghp_ABCDEFG1234567890@github.com/myusername/my-private-repo.git
```

⚠ **注意**：

+ `TOKEN` 是你刚刚复制的个人访问令牌
+ `你的用户名` 是你的 GitHub 用户名
+ `你的仓库名` 是你的 GitHub 仓库名称
+ 这样做会在终端中暴露令牌，不推荐长期使用

------

### **方法 2：使用 Git 记住凭据（推荐）**

如果不想每次推送都输入令牌，可以让 Git 记住身份信息：

#### **方式 2.1：临时存储（仅当前会话）**

```bash
git credential reject https://github.com  # 清除之前的凭据
git push https://github.com/你的用户名/你的仓库名.git
```

Git 会提示输入用户名和密码：

+ **用户名**：输入你的 GitHub 用户名
+ **密码**：粘贴你的个人访问令牌（PAT）

这样做的缺点是 **Git 只会在当前终端窗口记住凭据**，关闭终端后需要重新输入。

------

#### **方式 2.2：永久存储（推荐）**

让 Git **永久存储** 令牌，避免每次输入：

```bash
git config --global credential.helper store
```

然后执行 `git push`，Git 会要求输入：

+ **用户名**：输入你的 GitHub 用户名
+ **密码**：粘贴你的 PAT（而不是 GitHub 密码）

Git 会将令牌存储在本地 `~/.git-credentials` 文件中，后续操作就不需要再输入凭据。

📌 **注意**：

+ 在 **Windows** 上，该凭据可能会存储在 **Windows Credential Manager**
+ 在 **Mac** 上，可能存储在 **Keychain（钥匙串访问）**
+ 在 **Linux** 上，可能存储在 `~/.git-credentials`

如果想手动添加令牌到 `~/.git-credentials`：

```bash
echo "https://你的用户名:TOKEN@github.com" >> ~/.git-credentials
```

（替换 `TOKEN` 为你的访问令牌）

------

### **第 3 步：推送代码**

无论选择哪种方式，最后推送代码：

```bash
git push -u origin main
```

或：

```bash
git push -u origin master
```

这样，你的代码就成功推送到 **GitHub 私有仓库** 了！

------

### **额外：如果要删除存储的凭据**

如果你想删除已经存储的 GitHub 令牌：

```bash
git credential reject https://github.com
```

如果你使用了 `store` 方法，可以编辑 `~/.git-credentials` 文件：

```bash
nano ~/.git-credentials
```

然后手动删除包含 GitHub 令牌的行。

------

### **总结**

| 方法                      | 适用场景                 | 优缺点                               |
| ------------------------- | ------------------------ | ------------------------------------ |
| **直接在 URL 中使用令牌** | 适用于临时使用           | 令牌暴露在终端，安全性较低           |
| **每次 push 输入 PAT**    | 适用于安全性要求高的场景 | 每次 push 需要输入，不方便           |
| **使用 `store` 记住凭据** | 推荐使用，适用于个人设备 | 令牌存储在本地，安全性较好，使用方便 |

------

这就是使用 **GitHub 个人访问令牌（PAT）** 进行身份验证并推送到 **私有仓库** 的完整操作流程。🚀