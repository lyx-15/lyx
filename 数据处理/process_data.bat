@echo off
setlocal

set "inputFile=UserBehavior.csv"
set "outputFile=UserBehavior_sampled.csv"
set "header=user_id,item_id,category_id,behavior_type,behavior_time"

echo 开始处理数据...
echo 输入文件: %inputFile%
echo 输出文件: %outputFile%

if exist "%inputFile%" (
    echo 输入文件存在
) else (
    echo 输入文件不存在
    goto end
)

:: 计算文件总行数
echo 正在计算文件行数...
for /f "tokens=*" %%a in ('type "%inputFile%" ^| find /c /v ""') do set "totalLines=%%a"
echo 原始数据行数: %totalLines%

if %totalLines% lss 50000 (
    echo 数据不足50000条，仅%totalLines%条
    goto end
)

:: 写入表头
echo %header% > "%outputFile%"
echo 已写入表头

:: 使用PowerShell命令进行随机采样（绕过执行策略）
echo 开始随机采样...
powershell -Command "Get-Content '%inputFile%' | Get-Random -Count 50000 | Out-File -FilePath '%outputFile%' -Encoding UTF8 -Append"
echo 采样完成

:: 验证输出文件
if exist "%outputFile%" (
    echo 处理完成！数据已保存到: %outputFile%
    echo 正在验证输出文件...
    for /f "tokens=*" %%a in ('type "%outputFile%" ^| find /c /v ""') do set "outputLines=%%a"
    set /a "outputCount=%outputLines%-1"
echo 验证：输出文件行数: %outputCount%
    echo 验证：输出文件前3行:
    for /f "skip=0 tokens=*" %%a in ('type "%outputFile%"') do (
        echo %%a
        set /a "lineCount+=1"
        if !lineCount! equ 4 goto break
    )
    :break
) else (
    echo 处理失败：输出文件不存在
)

:end
echo 处理完成
pause
