# Cài lịch tự chạy của Windows cho trang thiết kế giải pháp: máy chủ nghe 127.0.0.1 cổng 8794,
# tự bật khi tài khoản Windows này đăng nhập, không giới hạn thời gian chạy, tự chạy lại khi dừng.
# Chạy một lần trong PowerShell, bằng chính tài khoản sẽ đăng nhập trên máy chủ:
#   powershell -ExecutionPolicy Bypass -File automation\solution-designer\install-windows.ps1 -PublicDomain thietkegiaiphap.david.vn
# Gỡ: Unregister-ScheduledTask -TaskName solution-designer -Confirm:$false
# Cập nhật bản mới từ GitHub: git pull trong thư mục repo, rồi chạy
#   Stop-ScheduledTask -TaskName solution-designer; Start-ScheduledTask -TaskName solution-designer
param(
    [Parameter(Mandatory = $true)][string]$PublicDomain
)
$ErrorActionPreference = 'Stop'
$runFile = Join-Path $PSScriptRoot 'run-windows.bat'
$action = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument "/c `"`"$runFile`" $PublicDomain`"" -WorkingDirectory $PSScriptRoot
$trigger = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
# Thời hạn chạy bằng 0 nghĩa là không giới hạn; mặc định của Windows là 72 giờ sẽ tắt trang sau khoảng 3 ngày.
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive
Register-ScheduledTask -TaskName 'solution-designer' -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null
Start-ScheduledTask -TaskName 'solution-designer'
Start-Sleep -Seconds 3
try {
    $answer = Invoke-WebRequest -Uri 'http://127.0.0.1:8794/health' -UseBasicParsing -TimeoutSec 5
    Write-Host "Trang thiết kế giải pháp đang chạy: http://127.0.0.1:8794 trả mã $($answer.StatusCode)"
} catch {
    Write-Host 'Lịch đã cài nhưng trang chưa trả lời; xem nhật ký ở %USERPROFILE%\Documents\1-career\solution-designer\server.log'
}
