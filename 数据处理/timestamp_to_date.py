import csv
import datetime

# 输入和输出文件路径
input_file = 'user_behavior.csv'
output_file = 'user_behavior_with_date.csv'

# 打开输入文件并创建输出文件
with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    
    # 读取并写入表头
    header = next(reader)
    writer.writerow(header)
    
    # 处理每一行数据
    for row in reader:
        if len(row) >= 5:
            # 转换时间戳为日期格式
            timestamp = int(row[4])
            date = datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
            # 替换时间戳列为日期
            row[4] = date
        # 写入修改后的行
        writer.writerow(row)

print(f"时间戳转换完成，结果已保存到 {output_file}")