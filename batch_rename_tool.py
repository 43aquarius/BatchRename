#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量文件名修改工具
功能：从指定根目录读取文本文件中的文件名列表，按顺序为同目录下某文件夹内的文件批量重命名
"""

import os
import pathlib
import sys


def main():
    """主函数"""
    # 定义路径变量
    root_dir = os.path.dirname(os.path.abspath(__file__))  # 获取脚本所在目录
    name_file_path = os.path.join(root_dir, 'name.txt')  # name.txt文件路径
    target_folder = os.path.join(root_dir, 'files_to_rename')  # 待修改文件所在文件夹
    
    # 初始化统计变量
    success_count = 0
    fail_count = 0
    
    try:
        # 检查name.txt文件是否存在
        if not os.path.exists(name_file_path):
            print("未找到 name.txt 文件，请检查根目录")
            return
        
        # 检查目标文件夹是否存在
        if not os.path.exists(target_folder):
            print("目标文件夹不存在，请检查文件夹名称")
            return
        
        if not os.path.isdir(target_folder):
            print("files_to_rename 不是一个有效的文件夹")
            return
        
        # 读取name.txt内容，生成新文件名列表
        print("正在读取name.txt文件...")
        new_names = []
        with open(name_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                stripped_line = line.strip()  # 去除首尾空格和换行符
                if stripped_line:  # 忽略空行
                    new_names.append(stripped_line)
        
        # 获取待修改文件夹中的所有文件（排除子文件夹）
        print("正在扫描目标文件夹...")
        files_to_rename = []
        for item in os.listdir(target_folder):
            item_path = os.path.join(target_folder, item)
            if os.path.isfile(item_path):
                files_to_rename.append(item)
        
        # 校验文件数量是否匹配
        if len(new_names) != len(files_to_rename):
            print(f"文件名数量与文件数量不匹配，请检查 name.txt 或目标文件夹")
            print(f"name.txt中有 {len(new_names)} 个文件名，目标文件夹中有 {len(files_to_rename)} 个文件")
            return
        
        print(f"开始批量重命名，共 {len(files_to_rename)} 个文件...")
        
        # 遍历文件进行重命名
        for i, (old_filename, new_name) in enumerate(zip(files_to_rename, new_names), 1):
            old_path = os.path.join(target_folder, old_filename)
            
            # 处理扩展名
            old_ext = os.path.splitext(old_filename)[1]  # 获取原文件扩展名
            new_ext = os.path.splitext(new_name)[1]  # 获取新文件名中的扩展名
            
            # 如果新文件名不含扩展名，则保留原扩展名
            if not new_ext and old_ext:
                final_new_name = new_name + old_ext
            else:
                final_new_name = new_name
            
            new_path = os.path.join(target_folder, final_new_name)
            
            # 检查新文件名是否已存在
            if os.path.exists(new_path) and new_path != old_path:
                print(f"正在重命名第 {i} 个文件：{old_filename}→{final_new_name}")
                print(f"重命名失败：文件'{final_new_name}'已存在")
                fail_count += 1
                continue
            
            try:
                # 执行重命名
                print(f"正在重命名第 {i} 个文件：{old_filename}→{final_new_name}")
                os.rename(old_path, new_path)
                success_count += 1
            except PermissionError:
                print(f"无权限修改文件'{old_filename}'")
                fail_count += 1
            except Exception as e:
                print(f"重命名文件'{old_filename}'时出错：{str(e)}")
                fail_count += 1
        
        # 显示统计结果
        print("\n重命名操作完成！")
        print(f"成功修改 {success_count} 个文件，失败 {fail_count} 个文件")
        
    except Exception as e:
        print(f"程序运行出错：{str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n程序已结束")

if __name__ == "__main__":
    main()