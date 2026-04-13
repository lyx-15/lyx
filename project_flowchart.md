# 淘宝用户行为数据分析项目流程图

```mermaid
flowchart TD
    subgraph 数据层
        A[数据收集] --> B[数据预处理]
        B --> C[数据存储]
        C --> D[数据分析]
    end
    
    subgraph 分析层
        D --> E[用户行为分析]
        D --> F[时间趋势分析]
        D --> G[商品分析]
        D --> H[RFM用户分层]
    end
    
    subgraph 可视化层
        E --> I[生成可视化图表]
        F --> I
        G --> I
        H --> I
        I --> J[构建可视化大屏]
    end
    
    subgraph 技术实现
        K[Python脚本] --> D
        L[SQL查询] --> D
        M[ECharts] --> I
        N[HTML/CSS/JS] --> J
    end
    
    O[真实数据输入] --> A
    J --> P[展示分析结果]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style P fill:#bbf,stroke:#333,stroke-width:2px
```

## 项目流程说明

1. **数据层**
   - 数据收集：获取淘宝用户行为数据（data.json, user\_behavior.csv）
   - 数据预处理：清洗、转换、标准化数据
   - 数据存储：存储到数据库（使用SQL文件）
   - 数据分析：使用Python脚本进行深度分析
2. **分析层**
   - 用户行为分析：分析用户行为类型分布、转化漏斗等
   - 时间趋势分析：分析24小时、每日、每周的行为趋势
   - 商品分析：分析热门商品、热门品类等
   - RFM用户分层：基于RFM模型对用户进行价值分层
3. **可视化层**
   - 生成可视化图表：使用ECharts生成各种图表
   - 构建可视化大屏：通过dashboard.html展示分析结果
4. **技术实现**
   - Python脚本：analyze\_real\_data.py, run\_analysis.py等
   - SQL查询：create\_table.sql, advanced\_queries.sql
   - ECharts：用于生成交互式图表
   - HTML/CSS/JS：构建可视化大屏界面
5. **数据流向**
   - 真实数据输入 → 数据预处理 → 数据分析 → 可视化生成 → 展示分析结果

## 核心文件说明

- **data/data.json**：真实用户行为数据（JSON格式）
- **data/user\_behavior.csv**：用户行为数据（CSV格式）
- **scripts/analyze\_real\_data.py**：分析真实数据并生成统计结果
- **data/stats.json**：分析生成的统计结果数据
- **dashboard.html**：基于真实数据的可视化大屏
- **visualizations/**：存储生成的可视化图表
- **sql/**：存储SQL查询语句
- **notebooks/taobao\_user\_behavior\_analysis.ipynb**：Jupyter笔记本分析

