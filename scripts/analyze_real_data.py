import json
import pandas as pd
from datetime import datetime

# 加载JSON数据
with open('../data/data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 转换为DataFrame
df = pd.DataFrame(data)

# 数据预处理
df['behavior_time'] = pd.to_datetime(df['behavior_time'])
df['date'] = df['behavior_time'].dt.date
df['hour'] = df['behavior_time'].dt.hour
df['day_of_week'] = df['behavior_time'].dt.dayofweek

# 1. 基本统计
print('=== 基本统计 ===')
total_users = df['user_id'].nunique()
total_behavior = len(df)

behavior_dist = df['behavior_type'].value_counts()
print(f'总用户数: {total_users}')
print(f'总行为数: {total_behavior}')
print('行为类型分布:')
print(behavior_dist)

# 2. 行为类型统计
pv_count = behavior_dist.get('pv', 0)
fav_count = behavior_dist.get('fav', 0)
cart_count = behavior_dist.get('cart', 0)
buy_count = behavior_dist.get('buy', 0)

# 3. 转化率计算
if pv_count > 0:
    conversion_rate = (buy_count / pv_count) * 100
else:
    conversion_rate = 0

print(f'购买转化率: {conversion_rate:.2f}%')

# 4. 时间趋势分析
hourly_dist = df.groupby('hour').size()
daily_dist = df.groupby('date').size()
weekday_dist = df.groupby('day_of_week').size()

# 5. 热门商品和品类
top_products = df[df['behavior_type'] == 'buy'].groupby('item_id').size().sort_values(ascending=False).head(10)
top_categories = df[df['behavior_type'] == 'buy'].groupby('category_id').size().sort_values(ascending=False).head(10)

# 6. 生成统计结果JSON
stats = {
    'basic': {
        'total_users': int(total_users),
        'total_behavior': int(total_behavior),
        'pv_count': int(pv_count),
        'fav_count': int(fav_count),
        'cart_count': int(cart_count),
        'buy_count': int(buy_count),
        'conversion_rate': round(conversion_rate, 2)
    },
    'behavior_dist': {
        'pv': int(pv_count),
        'fav': int(fav_count),
        'cart': int(cart_count),
        'buy': int(buy_count)
    },
    'hourly_dist': hourly_dist.to_dict(),
    'daily_dist': {str(k): int(v) for k, v in daily_dist.items()},
    'weekday_dist': weekday_dist.to_dict(),
    'top_products': top_products.to_dict(),
    'top_categories': top_categories.to_dict()
}

# 保存统计结果
with open('../data/stats.json', 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)

print('\n统计结果已保存到 data/stats.json')
print('=== 分析完成 ===')