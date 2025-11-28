import subprocess
import os

# 啟動後端
backend = subprocess.Popen(["python", "index.py"], cwd="server")

# 啟動前端
frontend = subprocess.Popen("npm start", cwd="client", shell=True)

# 等待
backend.wait()
frontend.wait()
