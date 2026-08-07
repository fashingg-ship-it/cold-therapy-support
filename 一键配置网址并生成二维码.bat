@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo === 配置 GitHub Pages 根地址并重新生成两个二维码 PNG ===
echo （用于解决手机扫码 404：占位域名必须换成你的真实地址）
echo.
if exist "assets\SILK_PRINT_LOCKED.txt" (
  echo 【已锁定】丝印二维码已印到产品上，禁止覆盖 PNG。
  echo 当前锁定文件：assets\qr-entry-support.png / assets\qr-entry-guide.png
  echo 核对编码网址：assets\qr-encoded-urls.txt
  echo.
  echo 可继续改网站内容并 push；不要改已印码对应的根地址/表单链接。
  echo 若必须重新生成（需重印产品），请手动运行：
  echo   python generate_qr_pngs.py --force
  echo.
  pause
  exit /b 2
)
echo 示例：用户名 zhangsan  仓库名 cold-machine-code
echo 则根地址为 https://zhangsan.github.io/cold-machine-code/
echo.
set /p GH_USER=请输入你的 GitHub 用户名: 
set /p GH_REPO=请输入仓库名（与 GitHub 上完全一致）: 
if "%GH_USER%"=="" goto bad
if "%GH_REPO%"=="" goto bad

> "site-base-url.txt" (
  echo # 由「一键配置网址并生成二维码.bat」自动生成，可用手动编辑修改。
  echo # 根地址不要带 ?entry=
  echo https://%GH_USER%.github.io/%GH_REPO%/
)

echo.
echo 已写入 site-base-url.txt，正在生成 PNG...
python generate_qr_pngs.py
if errorlevel 1 (
  echo 失败：请先安装 Python，并执行 pip install qrcode
  pause
  exit /b 1
)
echo.
echo 完成。请用手机扫 assets 里的两个 PNG 测试。
echo 若仍 404：先按 GITHUB_PAGES_DEPLOY.txt 把网站部署到 GitHub Pages，再重新运行本脚本。
type site-base-url.txt | findstr /v "^#"
echo.
pause
exit /b 0

:bad
echo 用户名或仓库名不能为空。
pause
exit /b 1
