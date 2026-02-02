#!/usr/bin/env python3
"""
哔哩哔哩视频下载脚本
依赖: you-get, yt-dlp 或 annie
"""

import argparse
import os
import sys
import subprocess
from pathlib import Path

class BilibiliDownloader:
    def __init__(self, custom_output_dir=None):
        if custom_output_dir:
            self.output_base = custom_output_dir
        else:
            # 默认下载目录：用户Home目录下的Downloads/Bilibili
            self.output_base = os.path.expanduser("~/Downloads/Bilibili")
        self.create_output_dirs()
    
    def create_output_dirs(self):
        """创建输出目录"""
        dirs = [
            os.path.join(self.output_base, "videos"),
            os.path.join(self.output_base, "audio"), 
            os.path.join(self.output_base, "subtitles"),
            os.path.join(self.output_base, "thumbnails")
        ]
        
        created_dirs = []
        for dir_path in dirs:
            try:
                Path(dir_path).mkdir(parents=True, exist_ok=True)
                created_dirs.append(dir_path)
            except PermissionError:
                print(f"✗ 权限错误，无法创建目录: {dir_path}")
                raise
            except Exception as e:
                print(f"✗ 创建目录失败: {dir_path} - {e}")
                raise
        
        return created_dirs
    
    def get_video_info(self, url):
        """获取视频信息"""
        try:
            # 使用yt-dlp获取信息
            cmd = ["yt-dlp", "--dump-json", "--no-download", url]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return result.stdout
        except subprocess.CalledProcessError:
            try:
                # 备用: you-get
                cmd = ["you-get", "--info", url]
                result = subprocess.run(cmd, capture_output=True, text=True)
                return result.stdout
            except subprocess.CalledProcessError as e:
                return f"获取信息失败: {e}"
    
    def download_video(self, url, quality="best", format="mp4", audio_only=False):
        """下载视频"""
        output_dir = os.path.join(self.output_base, "audio" if audio_only else "videos")
        
        # 构建下载命令
        if quality == "audio":
            cmd = [
                "yt-dlp",
                "-x", "--audio-format", "mp3",
                "-o", f"{output_dir}/%(title)s.%(ext)s",
                url
            ]
        else:
            # 设置清晰度
            quality_map = {
                "best": "best",
                "1080p": "best[height<=1080]",
                "720p": "best[height<=720]", 
                "480p": "best[height<=480]",
                "360p": "best[height<=360]"
            }
            
            format_selector = quality_map.get(quality, "best")
            if format == "mp4":
                format_selector += "+bestaudio/best"
            
            cmd = [
                "yt-dlp",
                "-f", format_selector,
                "--merge-output-format", format,
                "-o", f"{output_dir}/%(title)s.%(ext)s",
                url
            ]
        
        return self.execute_command(cmd)
    
    def download_subtitles(self, url):
        """下载弹幕"""
        subtitle_dir = os.path.join(self.output_base, "subtitles")
        cmd = [
            "yt-dlp",
            "--write-sub",
            "--write-auto-sub",
            "--sub-lang", "zh-CN,zh",
            "-o", f"{subtitle_dir}/%(title)s.%(ext)s",
            url
        ]
        return self.execute_command(cmd)
    
    def download_thumbnail(self, url):
        """下载封面"""
        thumbnail_dir = os.path.join(self.output_base, "thumbnails")
        cmd = [
            "yt-dlp",
            "--write-thumbnail",
            "-o", f"{thumbnail_dir}/%(title)s.%(ext)s",
            url
        ]
        return self.execute_command(cmd)
    
    def download_playlist(self, playlist_url, quality="best", format="mp4"):
        """下载播放列表"""
        output_dir = os.path.join(self.output_base, "videos")
        cmd = [
            "yt-dlp",
            "-f", f"best[height<=1080]+bestaudio/best" if quality == "best" else f"best[height<={quality}]+bestaudio/best",
            "--merge-output-format", format,
            "-o", f"{output_dir}/%(playlist_title)s/%(playlist_index)s - %(title)s.%(ext)s",
            playlist_url
        ]
        return self.execute_command(cmd)
    
    def execute_command(self, cmd):
        """执行命令并返回结果"""
        try:
            print(f"执行命令: {' '.join(cmd)}")
            result = subprocess.run(cmd, check=True, capture_output=True, text=True)
            return {
                "success": True,
                "output": result.stdout,
                "error": None
            }
        except subprocess.CalledProcessError as e:
            return {
                "success": False,
                "output": None,
                "error": f"命令执行失败: {e.stderr if e.stderr else str(e)}"
            }
        except FileNotFoundError:
            return {
                "success": False,
                "output": None,
                "error": "下载工具未安装，请安装 yt-dlp: pip install yt-dlp"
            }

def main():
    parser = argparse.ArgumentParser(description="哔哩哔哩视频下载器")
    parser.add_argument("url", nargs="?", help="视频或播放列表URL")
    parser.add_argument("-q", "--quality", default="best", 
                      choices=["best", "1080p", "720p", "480p", "360p", "audio"],
                      help="视频清晰度")
    parser.add_argument("-f", "--format", default="mp4", 
                      choices=["mp4", "flv", "mkv", "mp3"],
                      help="输出格式")
    parser.add_argument("-o", "--output", help="输出目录")
    parser.add_argument("-i", "--input", help="批量下载，从文件读取URL")
    parser.add_argument("--default-dir", action="store_true", help="使用默认下载目录 (~/Downloads/Bilibili)")
    parser.add_argument("-p", "--playlist", action="store_true", help="下载播放列表")
    parser.add_argument("--subtitle", action="store_true", help="下载弹幕")
    parser.add_argument("--thumbnail", action="store_true", help="下载封面")
    parser.add_argument("--info", action="store_true", help="仅获取视频信息")
    parser.add_argument("--retry", type=int, default=3, help="重试次数")
    parser.add_argument("--timeout", type=int, default=60, help="超时时间")
    
    args = parser.parse_args()
    
    # 初始化下载器，支持自定义输出目录
    if args.output:
        downloader = BilibiliDownloader(args.output)
        print(f"✓ 使用自定义下载目录: {args.output}")
    else:
        downloader = BilibiliDownloader()
        print(f"✓ 使用默认下载目录: {downloader.output_base}")
    
    # 获取视频信息
    if args.info and args.url:
        info = downloader.get_video_info(args.url)
        print("视频信息:")
        print(info)
        return
    
    # 批量下载
    if args.input:
        try:
            with open(args.input, 'r', encoding='utf-8') as f:
                urls = [line.strip() for line in f if line.strip()]
            
            for url in urls:
                print(f"正在下载: {url}")
                result = downloader.download_video(url, args.quality, args.format)
                if result["success"]:
                    print(f"✓ 下载完成: {url}")
                else:
                    print(f"✗ 下载失败: {url} - {result['error']}")
        except FileNotFoundError:
            print(f"文件未找到: {args.input}")
        except Exception as e:
            print(f"批量下载出错: {e}")
        return
    
    # 播放列表下载
    if args.playlist and args.url:
        result = downloader.download_playlist(args.url, args.quality, args.format)
        if result["success"]:
            print("✓ 播放列表下载完成")
        else:
            print(f"✗ 播放列表下载失败: {result['error']}")
        return
    
    # 单个视频下载
    if args.url:
        audio_only = args.quality == "audio" or args.format == "mp3"
        
        # 下载视频/音频
        result = downloader.download_video(args.url, args.quality, args.format, audio_only)
        if result["success"]:
            print("✓ 视频/音频下载完成")
        else:
            print(f"✗ 下载失败: {result['error']}")
        
        # 下载弹幕
        if args.subtitle:
            sub_result = downloader.download_subtitles(args.url)
            if sub_result["success"]:
                print("✓ 弹幕下载完成")
            else:
                print(f"✗ 弹幕下载失败: {sub_result['error']}")
        
        # 下载封面
        if args.thumbnail:
            thumb_result = downloader.download_thumbnail(args.url)
            if thumb_result["success"]:
                print("✓ 封面下载完成")
            else:
                print(f"✗ 封面下载失败: {thumb_result['error']}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()