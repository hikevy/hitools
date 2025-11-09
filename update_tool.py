#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hitools 更新工具
用于检查并更新 hitools 包
"""

import sys
import subprocess
import json
import urllib.request
import urllib.error
from pathlib import Path

# GitHub 仓库信息（需要根据实际情况修改）
GITHUB_REPO = "hikevy/hitools"  # 格式：username/repo
GITHUB_API_URL = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
GITHUB_INSTALL_URL = f"https://github.com/{GITHUB_REPO}.git"

# 当前版本（从 __init__.py 读取）
def get_current_version():
    """获取当前版本号"""
    try:
        # 尝试从已安装的包导入
        import importlib.util
        init_path = Path(__file__).parent / "__init__.py"
        if init_path.exists():
            spec = importlib.util.spec_from_file_location("hitools_init", init_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return getattr(module, "__version__", "0.1.0")
    except Exception:
        pass
    
    # 备用方法：直接读取文件
    try:
        init_file = Path(__file__).parent / "__init__.py"
        if init_file.exists():
            content = init_file.read_text(encoding='utf-8')
            for line in content.split('\n'):
                if line.startswith('__version__'):
                    version = line.split('=')[1].strip().strip('"').strip("'")
                    return version
    except Exception:
        pass
    
    return "0.1.0"

CURRENT_VERSION = get_current_version()


def get_latest_version():
    """从 GitHub API 获取最新版本"""
    try:
        with urllib.request.urlopen(GITHUB_API_URL, timeout=10) as response:
            data = json.loads(response.read().decode())
            return data.get('tag_name', '').lstrip('v'), data.get('html_url', '')
    except urllib.error.URLError:
        # 如果无法访问 GitHub API，尝试从仓库直接获取
        return None, None
    except Exception as e:
        print(f"获取版本信息时出错: {e}")
        return None, None


def get_latest_version_from_git():
    """从 Git 仓库获取最新版本（备用方法）"""
    try:
        result = subprocess.run(
            ['git', 'ls-remote', '--tags', f'https://github.com/{GITHUB_REPO}.git'],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            tags = result.stdout.strip().split('\n')
            if tags:
                # 获取最新的 tag
                latest_tag = tags[-1].split('\t')[-1].replace('refs/tags/', '').lstrip('v')
                return latest_tag
    except Exception:
        pass
    return None


def check_update():
    """检查是否有更新"""
    print(f"当前版本: {CURRENT_VERSION}")
    print("正在检查更新...")
    
    latest_version, release_url = get_latest_version()
    
    if not latest_version:
        # 尝试备用方法
        latest_version = get_latest_version_from_git()
        release_url = f"https://github.com/{GITHUB_REPO}/releases"
    
    if not latest_version:
        print("⚠️  无法连接到 GitHub，请检查网络连接")
        print(f"   您也可以手动更新: pip install --upgrade git+https://github.com/{GITHUB_REPO}.git")
        return False
    
    print(f"最新版本: {latest_version}")
    
    if latest_version == CURRENT_VERSION:
        print("✅ 您已安装最新版本！")
        return False
    else:
        print(f"🆕 发现新版本 {latest_version}！")
        if release_url:
            print(f"   发布页面: {release_url}")
        return True


def update_package():
    """更新包"""
    print("\n开始更新 hitools...")
    try:
        # 使用 pip 从 GitHub 安装最新版本
        cmd = [sys.executable, "-m", "pip", "install", "--upgrade", 
               f"git+https://github.com/{GITHUB_REPO}.git"]
        
        print(f"执行命令: {' '.join(cmd)}")
        result = subprocess.run(cmd, check=True)
        
        if result.returncode == 0:
            print("✅ 更新成功！")
            print("请重新运行命令以使用新版本。")
            return True
        else:
            print("❌ 更新失败")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ 更新失败: {e}")
        print(f"\n您可以手动执行以下命令更新:")
        print(f"pip install --upgrade git+https://github.com/{GITHUB_REPO}.git")
        return False
    except Exception as e:
        print(f"❌ 更新时出错: {e}")
        return False


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="hitools 更新工具")
    parser.add_argument("-c", "--check", action="store_true", 
                       help="仅检查更新，不执行更新")
    parser.add_argument("-u", "--update", action="store_true",
                       help="检查并更新到最新版本")
    
    args = parser.parse_args()
    
    if args.check:
        check_update()
    elif args.update:
        if check_update():
            response = input("\n是否要更新到最新版本？(y/n): ")
            if response.lower() in ['y', 'yes', '是']:
                update_package()
            else:
                print("已取消更新")
        else:
            print("无需更新")
    else:
        # 默认行为：检查更新
        if check_update():
            print("\n提示: 使用 'hitools-update -u' 或 'hitools-update --update' 来更新")


if __name__ == "__main__":
    main()

