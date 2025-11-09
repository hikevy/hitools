#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件夹树结构打印工具
支持设置深度、输出到文件等功能
"""

import os
import argparse
import sys
from pathlib import Path


def print_tree(directory, prefix="", depth=1, max_depth=None, is_last=True, output_file=None):
    """
    递归打印文件夹树结构
    
    Args:
        directory: 要打印的目录路径
        prefix: 当前行的前缀（用于显示树形结构）
        depth: 当前深度
        max_depth: 最大深度限制
        is_last: 是否为最后一个项目
        output_file: 输出文件对象
    """
    if max_depth is not None and depth > max_depth:
        return
    
    # 获取目录名称
    dir_name = os.path.basename(directory) if directory != "." else "."
    
    # 打印当前目录
    connector = "└── " if is_last else "├── "
    line = f"{prefix}{connector}{dir_name}/"
    
    if output_file:
        output_file.write(line + "\n")
    else:
        print(line)
    
    # 如果不是最大深度，继续递归
    if max_depth is None or depth < max_depth:
        try:
            # 获取目录下的所有项目
            items = []
            for item in os.listdir(directory):
                item_path = os.path.join(directory, item)
                if os.path.isdir(item_path):
                    items.append((item, item_path, True))
                else:
                    items.append((item, item_path, False))
            
            # 按名称排序
            items.sort(key=lambda x: x[0].lower())
            
            # 递归打印子项目
            for i, (name, path, is_dir) in enumerate(items):
                is_last_item = (i == len(items) - 1)
                new_prefix = prefix + ("    " if is_last else "│   ")
                
                if is_dir:
                    # 递归打印子目录
                    print_tree(path, new_prefix, depth + 1, max_depth, is_last_item, output_file)
                else:
                    # 打印文件
                    connector = "└── " if is_last_item else "├── "
                    line = f"{new_prefix}{connector}{name}"
                    if output_file:
                        output_file.write(line + "\n")
                    else:
                        print(line)
                        
        except PermissionError:
            error_line = f"{prefix}    [权限不足，无法访问]"
            if output_file:
                output_file.write(error_line + "\n")
            else:
                print(error_line)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="打印文件夹树结构")
    parser.add_argument("directory", nargs="?", default=".", 
                       help="要打印的目录路径（默认为当前目录）")
    parser.add_argument("-d", "--depth", default="1", 
                       help="打印深度：数字（如1,2,3）或'all'表示全部（默认为1）")
    parser.add_argument("-o", "--output", 
                       help="输出到指定文件（如：tree.txt）")
    
    args = parser.parse_args()
    
    # 解析深度参数
    if args.depth.lower() == "all":
        max_depth = None
    else:
        try:
            max_depth = int(args.depth)
            if max_depth < 1:
                print("错误：深度必须大于0")
                sys.exit(1)
        except ValueError:
            print("错误：深度参数必须是数字或'all'")
            sys.exit(1)
    
    # 检查目录是否存在
    if not os.path.exists(args.directory):
        print(f"错误：目录 '{args.directory}' 不存在")
        sys.exit(1)
    
    if not os.path.isdir(args.directory):
        print(f"错误：'{args.directory}' 不是一个目录")
        sys.exit(1)
    
    # 获取绝对路径
    abs_directory = os.path.abspath(args.directory)
    
    # 输出到文件或控制台
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                print(f"正在生成目录树结构到文件: {args.output}")
                print(f"目录: {abs_directory}")
                print(f"深度: {args.depth}")
                print("-" * 50)
                
                f.write(f"目录树结构\n")
                f.write(f"目录: {abs_directory}\n")
                f.write(f"深度: {args.depth}\n")
                f.write("-" * 50 + "\n")
                
                print_tree(abs_directory, max_depth=max_depth, output_file=f)
                
            print(f"\n目录树已保存到: {args.output}")
        except Exception as e:
            print(f"错误：无法写入文件 '{args.output}': {e}")
            sys.exit(1)
    else:
        print(f"目录树结构")
        print(f"目录: {abs_directory}")
        print(f"深度: {args.depth}")
        print("-" * 50)
        print_tree(abs_directory, max_depth=max_depth)


if __name__ == "__main__":
    main()
