# 设置文件路径
$inputFile = "UserBehavior.csv"
$outputFile = "UserBehavior_sampled.csv"

# 定义表头
$header = "user_id,item_id,category_id,behavior_type,behavior_time"

Write-Host "开始处理数据..."
Write-Host "输入文件: $inputFile"
Write-Host "输出文件: $outputFile"
Write-Host "输入文件是否存在: $(Test-Path $inputFile)"

# 读取所有数据
Write-Host "开始读取数据..."
$allLines = Get-Content -Path $inputFile
$totalLines = $allLines.Count
Write-Host "原始数据行数: $totalLines"

if ($totalLines -ge 50000) {
    # 随机采样50000条数据
    Write-Host "开始采样..."
    $sampledLines = $allLines | Get-Random -Count 50000
    $sampledCount = $sampledLines.Count
    Write-Host "采样后数据行数: $sampledCount"
    
    # 写入文件（添加表头）
    Write-Host "开始写入文件..."
    $header | Out-File -FilePath $outputFile -Encoding UTF8
    $sampledLines | Out-File -FilePath $outputFile -Encoding UTF8 -Append
    
    Write-Host "处理完成！数据已保存到: $outputFile"
    Write-Host "输出文件是否存在: $(Test-Path $outputFile)"
    
    # 验证输出文件
    if (Test-Path $outputFile) {
        Write-Host "开始验证输出文件..."
        $outputLines = Get-Content -Path $outputFile
        $outputCount = $outputLines.Count - 1  # 减去表头
        Write-Host "验证：输出文件行数: $outputCount"
        Write-Host "验证：输出文件表头: $($outputLines[0])"
        Write-Host "验证：输出文件前3行数据:"
        $outputLines[1..3] | ForEach-Object { Write-Host $_ }
    } else {
        Write-Host "验证失败：输出文件不存在"
    }
} else {
    Write-Host "数据不足50000条，仅$totalLines条"
}
