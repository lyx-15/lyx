import os
import random

# 使用绝对路径
input_file = r'C:\Users\Administrator\Desktop\11\UserBehavior.csv'
output_file = r'C:\Users\Administrator\Desktop\11\UserBehavior_sampled.csv'

# 定义表头
header = 'user_id,item_id,category_id,behavior_type,behavior_time'

print(f"Input file: {input_file}")
print(f"Output file: {output_file}")
print(f"Input file exists: {os.path.exists(input_file)}")
print(f"Can write to output directory: {os.access(os.path.dirname(output_file), os.W_OK)}")

# 读取所有行
try:
    print("Reading input file...")
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    print(f"Total lines read: {len(lines)}")
    
    # 随机采样
    if len(lines) >= 50000:
        print("Sampling 50000 lines...")
        random.seed(42)
        sampled_lines = random.sample(lines, 50000)
        print(f"Sampled lines: {len(sampled_lines)}")
        
        # 写入输出文件
        print("Writing output file...")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(header + '\n')
            for line in sampled_lines:
                f.write(line)
        print(f"Output file created: {os.path.exists(output_file)}")
        
        # 验证
        if os.path.exists(output_file):
            with open(output_file, 'r', encoding='utf-8') as f:
                output_lines = f.readlines()
            print(f"Output file lines: {len(output_lines)}")
            print("First 3 lines:")
            for line in output_lines[:3]:
                print(repr(line.strip()))
    else:
        print(f"Not enough lines: {len(lines)}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
