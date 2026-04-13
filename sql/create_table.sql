-- 创建数据库
CREATE DATABASE IF NOT EXISTS taobao_analysis CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE taobao_analysis;

-- 创建用户行为表（与实际表结构匹配）
CREATE TABLE IF NOT EXISTS user_behavior (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    item_id BIGINT NOT NULL,
    category_id BIGINT NOT NULL,
    behavior_type VARCHAR(10) NOT NULL,
    behavior_time DATETIME NOT NULL,
    -- 索引优化
    INDEX idx_user_id (user_id),
    INDEX idx_item_id (item_id),
    INDEX idx_category_id (category_id),
    INDEX idx_behavior_type (behavior_type),
    INDEX idx_behavior_time (behavior_time),
    -- 联合索引，优化多条件查询
    INDEX idx_user_behavior (user_id, behavior_type),
    INDEX idx_item_time (item_id, behavior_time)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

