#!/usr/bin/env python3
"""
获取哔哩哔哩视频信息
"""

import subprocess
import json
import sys

def get_video_info(url):
    """获取视频信息"""
    try:
        # 使用yt-dlp获取详细信息
        cmd = ["yt-dlp", "--dump-json", "--no-download", url]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        data = json.loads(result.stdout)
        
        print("=" * 60)
        print(f"标题: {data.get('title', 'N/A')}")
        print(f"时长: {data.get('duration', 'N/A')} 秒")
        print(f"上传者: {data.get('uploader', 'N/A')}")
        print(f"视频ID: {data.get('id', 'N/A')}")
        print(f"描述: {data.get('description', 'N/A')[:100]}...")
        
        print("\n可用清晰度:")
        for format_info in data.get('formats', []):
            height = format_info.get('height', 'N/A')
            fps = format_info.get('fps', 'N/A')
            vcodec = format_info.get('vcodec', 'N/A')
            ext = format_info.get('ext', 'N/A')
            
            if height:  # 只显示视频格式
                print(f"  - {height}p {ext} (编码: {vcodec}, 帧率: {fps})")
        
        print(f"\n点赞数: {data.get('like_count', 'N/A')}")
        print(f"播放数: {data.get('view_count', 'N/A')}")
        print(f"弹幕数: {data.get('automatic_captions', {}).get('zh-CN', {}).get('count', 'N/A')}")
        
        return data
        
    except subprocess.CalledProcessError:
        try:
            # 备用方法
            cmd = ["you-get", "--info", url]
            result = subprocess.run(cmd, capture_output=True, text=True)
            print("视频信息:")
            print(result.stdout)
            return None
        except subprocess.CalledProcessError as e:
            print(f"获取视频信息失败: {e}")
            return None
    except FileNotFoundError:
        print("错误: 未安装 yt-dlp，请运行: pip install yt-dlp")
        return None
    except json.JSONDecodeError:
        print("解析视频信息失败")
        return None

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("用法: python get_video_info.py <B站视频URL>")
        sys.exit(1)
    
    url = sys.argv[1]
    get_video_info(url)