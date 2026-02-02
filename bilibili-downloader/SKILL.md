---
name: bilibili-downloader
description: 下载哔哩哔哩视频，支持多种清晰度和格式选项。当用户要求下载、保存或抓取B站视频时使用此技能。支持各种清晰度设置（最佳、1080p、720p、480p、360p）、多种格式（mp4、flv、mkv）和仅音频下载为MP3。
---

# 哔哩哔哩视频下载器

下载哔哩哔哩视频，完全控制清晰度和格式设置。

## 快速开始

最简单的视频下载方式：

```bash
python scripts/download_bilibili.py "https://www.bilibili.com/video/BV_VIDEO_ID"
```

这会将视频以最佳可用质量下载为MP4格式到 `~/Downloads/Bilibili/videos/`。

## 选项

### 清晰度设置

使用 `-q` 或 `--quality` 指定视频清晰度：

- `best` (默认): 最高可用质量
- `1080p`: 全高清
- `720p`: 高清
- `480p`: 标清
- `360p`: 低质量
- `audio`: 仅音频

### 格式设置

使用 `-f` 或 `--format` 指定输出格式：

- `mp4` (默认): 通用视频格式
- `flv`: B站原始格式
- `mkv`: 高质量容器
- `mp3`: 仅音频（需要设置 `-q audio`）

## 使用示例

### 基本下载
```bash
# 下载默认最佳质量
python scripts/download_bilibili.py "https://www.bilibili.com/video/BV1xx411c7mC"

# 指定清晰度
python scripts/download_bilibili.py "https://www.bilibili.com/video/BV1xx411c7mC" -q 720p

# 下载音频为MP3
python scripts/download_bilibili.py "https://www.bilibili.com/video/BV1xx411c7mC" -q audio -f mp3
```

### 批量下载
```bash
# 从文件读取链接列表
python scripts/download_bilibili.py -i playlist.txt

# 下载整个播放列表
python scripts/download_bilibili.py -p "https://www.bilibili.com/playlist?pl_id=PLAYLIST_ID"
```

### 高级选项
```bash
# 下载到指定目录
python scripts/download_bilibili.py "https://www.bilibili.com/video/BV1xx411c7mC" -o /Users/kevin/Videos/

# 使用默认目录 (~/Downloads/Bilibili)
python scripts/download_bilibili.py --default-dir "https://www.bilibili.com/video/BV1xx411c7mC"
```

## 输出位置

### 默认位置
下载的文件保存在 `~/Downloads/Bilibili/` 目录下：
- 视频文件：`~/Downloads/Bilibili/videos/`
- 音频文件：`~/Downloads/Bilibili/audio/`
- 弹幕文件：`~/Downloads/Bilibili/subtitles/`
- 封面图片：`~/Downloads/Bilibili/thumbnails/`

### 自定义位置
使用 `-o` 参数指定任意目录：
```bash
python scripts/download_bilibili.py "URL" -o /path/to/your/folder/
```

## 何时使用此技能

当用户说以下内容时触发此技能：

- "下载这个B站视频"
- "帮我下载哔哩哔哩的视频"
- "把这个链接的视频下载下来"
- "批量下载B站视频"
- "下载视频音频版本"
- "下载弹幕"

## 指令

当用户请求下载B站视频时：

### 1. 分析请求
- 确定视频URL
- 检查是否需要特定清晰度
- 确认输出格式要求
- 识别是否需要额外内容（弹幕、封面等）

### 2. 验证视频信息
```bash
# 获取视频信息
python scripts/get_video_info.py "B站视频URL"
```

检查：
- 视频标题
- 可用清晰度
- 视频时长
- 是否需要登录

### 3. 构建下载命令
根据用户需求构建合适的命令：
```bash
python scripts/download_bilibili.py [URL] [选项]
```

### 4. 执行下载
- 显示进度条
- 处理错误情况
- 通知完成状态

### 5. 后续处理
- 显示下载位置
- 建议播放器
- 提供批量下载建议

## 错误处理

### 常见问题及解决方案

**"视频需要登录才能下载"**
```bash
python scripts/download_bilibili.py --login "URL"
```

**"网络错误"**
```bash
python scripts/download_bilibili.py --retry 3 --timeout 60 "URL"
```

**"该地区不支持"**
```bash
python scripts/download_bilibili.py --proxy "URL"
```

## 注意事项

### 法律和版权
- 仅下载您有权下载的内容
- 遵守哔哩哔哩的使用条款
- 不要重新分发受版权保护的材料

### 技术限制
- 某些视频可能需要B站大会员
- 4K视频可能需要特殊权限
- 部分海外IP可能受到访问限制

### 最佳实践
- 检查可用存储空间
- 使用稳定的网络连接
- 对于长视频，考虑分章节下载
- 定期更新下载工具

## 示例对话

### 例子1：基本下载
**用户**: "下载这个视频 https://www.bilibili.com/video/BV1xx411c7mC"

**响应**: 
1. 获取视频信息：标题、时长、可用清晰度
2. 选择最佳下载选项
3. 执行下载并显示进度
4. 报告完成和文件位置

### 例子2：指定要求下载
**用户**: "帮我把这个B站视频下载成1080p的mp4格式，还要弹幕"

**响应**:
1. 验证1080p是否可用
2. 使用 `-q 1080p -f mp4 --subtitle` 选项
3. 下载视频和弹幕文件
4. 提供文件列表和播放建议

### 例子3：批量处理
**用户**: "我有一个播放列表要全部下载"

**响应**:
1. 分析播放列表内容
2. 提供批量下载选项
3. 使用 `-p` 参数下载整个列表
4. 显示进度和完成状态

## 相关技能

- **youtube-downloader**: YouTube视频下载
- **video-converter**: 视频格式转换
- **file-organizer**: 整理下载的文件