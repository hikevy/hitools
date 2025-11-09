#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
版本管理辅助工具
用于统一更新版本号
"""

import re
from pathlib import Path


def update_version(new_version):
    """更新所有文件中的版本号"""
    base_dir = Path(__file__).parent
    
    # 需要更新版本号的文件
    files_to_update = [
        base_dir / "setup.py",
        base_dir / "__init__.py",
    ]
    
    updated_files = []
    
    for file_path in files_to_update:
        if not file_path.exists():
            print(f"⚠️  文件不存在: {file_path}")
            continue
        
        try:
            content = file_path.read_text(encoding='utf-8')
            original_content = content
            
            # 更新版本号
            # 匹配 version="x.x.x" 或 version='x.x.x' 或 __version__ = "x.x.x"
            patterns = [
                (r'version\s*=\s*["\']([^"\']+)["\']', f'version="{new_version}"'),
                (r'__version__\s*=\s*["\']([^"\']+)["\']', f'__version__ = "{new_version}"'),
            ]
            
            for pattern, replacement in patterns:
                content = re.sub(pattern, replacement, content)
            
            if content != original_content:
                file_path.write_text(content, encoding='utf-8')
                updated_files.append(file_path)
                print(f"✅ 已更新: {file_path.name}")
            else:
                print(f"ℹ️  未找到版本号: {file_path.name}")
                
        except Exception as e:
            print(f"❌ 更新 {file_path.name} 时出错: {e}")
    
    if updated_files:
        print(f"\n✅ 版本号已更新为: {new_version}")
        print(f"已更新 {len(updated_files)} 个文件")
    else:
        print("\n⚠️  未更新任何文件")


def get_current_version():
    """获取当前版本号"""
    try:
        init_file = Path(__file__).parent / "__init__.py"
        if init_file.exists():
            content = init_file.read_text(encoding='utf-8')
            match = re.search(r'__version__\s*=\s*["\']([^"\']+)["\']', content)
            if match:
                return match.group(1)
    except Exception:
        pass
    return None


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="版本管理工具")
    parser.add_argument("version", nargs="?", help="新版本号（如 0.2.0）")
    parser.add_argument("-c", "--current", action="store_true", help="显示当前版本")
    
    args = parser.parse_args()
    
    if args.current:
        version = get_current_version()
        if version:
            print(f"当前版本: {version}")
        else:
            print("无法获取当前版本")
    elif args.version:
        # 验证版本号格式
        if not re.match(r'^\d+\.\d+\.\d+$', args.version):
            print("❌ 版本号格式错误，应为 x.y.z（如 0.2.0）")
            sys.exit(1)
        update_version(args.version)
    else:
        parser.print_help()


if __name__ == "__main__":
    import sys
    main()

