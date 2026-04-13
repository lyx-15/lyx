import csv
import random
import os

# 输入文件路径
input_file = 'UserBehavior.csv'
# 输出文件路径
output_file = 'UserBehavior_sampled.csv'

# 定义列名
header = ['user_id', 'item_id', 'category_id', 'behavior_type', 'behavior_time']

try:
    print("开始处理数据...")
    print(f"当前工作目录: {os.getcwd()}")
    print(f"输入文件是否存在: {os.path.exists(input_file)}")
    
    # 读取所有数据
    all_rows = []
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            all_rows.append(row)
    
    print(f"原始数据行数: {len(all_rows)}")
    
    # 随机采样50000条数据
    if len(all_rows) >= 50000:
        sampled_rows = random.sample(all_rows, 50000)
        print(f"采样后数据行数: {len(sampled_rows)}")
        
        # 保存为UTF-8编码的CSV文件，包含表头
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # 写入表头
            writer.writerow(header)
            # 写入数据
            writer.writerows(sampled_rows)
        
        print(f"处理完成！数据已保存到: {output_file}")
        print(f"输出文件是否存在: {os.path.exists(output_file)}")
        
        # 验证输出文件
        if os.path.exists(output_file):
            with open(output_file, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                # 读取表头
                output_header = next(reader)
                # 计算行数
                output_rows = sum(1 for row in reader)
                print(f"\n验证：输出文件行数: {output_rows}")
                print("验证：输出文件表头:", output_header)
        else:
            print("验证失败：输出文件不存在")
    else:
        print(f"数据不足50000条，仅{len(all_rows)}条")
except Exception as e:
    print(f"处理过程中出现错误: {e}")
    import traceback
    traceback.print_exc()
