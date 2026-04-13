import pandas as pd
import numpy as np
import os

# 输入文件路径
input_file = 'UserBehavior.csv'
# 输出文件路径
output_file = 'UserBehavior_sampled.csv'

# 定义列名
columns = ['user_id', 'item_id', 'category_id', 'behavior_type', 'behavior_time']

try:
    print("开始处理数据...")
    print(f"当前工作目录: {os.getcwd()}")
    print(f"输入文件是否存在: {os.path.exists(input_file)}")
    
    # 读取CSV文件，不包含表头
    df = pd.read_csv(input_file, header=None, names=columns)
    
    print(f"原始数据行数: {len(df)}")
    
    # 随机采样50000条数据
    sampled_df = df.sample(n=50000, random_state=42)
    
    print(f"采样后数据行数: {len(sampled_df)}")
    
    # 保存为UTF-8编码的CSV文件，包含表头
    sampled_df.to_csv(output_file, index=False, encoding='utf-8')
    
    print(f"处理完成！数据已保存到: {output_file}")
    print(f"输出文件是否存在: {os.path.exists(output_file)}")
    print("\n数据前5行预览:")
    print(sampled_df.head())
    
    # 验证输出文件
    try:
        test_df = pd.read_csv(output_file)
        print(f"\n验证：输出文件行数: {len(test_df)}")
        print("验证：输出文件列名:", test_df.columns.tolist())
        print("验证：输出文件前3行:")
        print(test_df.head(3))
    except Exception as e:
        print(f"验证失败: {e}")
except Exception as e:
    print(f"处理过程中出现错误: {e}")
    import traceback
    traceback.print_exc()
