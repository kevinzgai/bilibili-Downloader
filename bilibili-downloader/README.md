# 哔哩哔哩下载器依赖说明

## 安装方法

### 方法1: 使用 pip (推荐)
```bash
pip install yt-dlp
```

### 方法2: 使用 brew
```bash
brew install yt-dlp
```

### 方法3: 使用 you-get (备选)
```bash
pip install you-get
```

## 依赖说明

### yt-dlp (推荐)
- 功能最全面的视频下载工具
- 支持哔哩哔哩、YouTube等1000+网站
- 活跃维护，更新及时
- 支持清晰度选择、弹幕下载、封面提取

### you-get
- 轻量级下载工具
- 对国内网站支持较好
- 适合简单的下载需求

## 权限说明

某些哔哩哔哩视频可能需要：
1. 登录账号
2. 大会员权限
3. 特定地区访问权限

## 安装验证

```bash
# 验证安装
yt-dlp --version

# 测试下载
yt-dlp --dump-json "https://www.bilibili.com/video/BV1xx411c7mC"
```

## 常见问题

### 1. 网络问题
```bash
# 使用代理
yt-dlp --proxy "socks5://127.0.0.1:1080" "URL"
```

### 2. 更新工具
```bash
# 更新 yt-dlp
pip install -U yt-dlp
```

### 3. FFmpeg 依赖 (用于格式转换)
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# 从 https://ffmpeg.org/download.html 下载
```