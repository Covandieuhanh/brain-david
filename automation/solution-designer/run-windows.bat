@echo off
chcp 65001 >nul
rem Chạy máy chủ trang thiết kế giải pháp trên máy chủ Windows, tự chạy lại sau 5 giây nếu máy chủ dừng.
rem Dùng: run-windows.bat <tên miền công khai>   (ví dụ: run-windows.bat thietkegiaiphap.david.vn)
rem Dữ liệu khách lưu ngoài repo ở %USERPROFILE%\Documents\1-career\solution-designer\data\leads.jsonl
rem Nhật ký máy chủ ghi ở %USERPROFILE%\Documents\1-career\solution-designer\server.log
rem Lịch tự chạy do install-windows.ps1 cài; tệp này cũng chạy tay được để thử.
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set FOLDER=%~dp0
set DATA_FOLDER=%USERPROFILE%\Documents\1-career\solution-designer
if not exist "%DATA_FOLDER%\data" mkdir "%DATA_FOLDER%\data"
set ALLOWED=
if not "%~1"=="" set ALLOWED=--allowed-host %~1
:start
py -3 -I "%FOLDER%server.py" --host 127.0.0.1 --port 8794 %ALLOWED% --leads-file "%DATA_FOLDER%\data\leads.jsonl" >> "%DATA_FOLDER%\server.log" 2>&1
rem Nghỉ khoảng 5 giây trước khi chạy lại; dùng ping vì timeout lỗi khi không có cửa sổ nhập.
ping -n 6 127.0.0.1 >nul
goto start
