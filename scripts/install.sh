# 使用阿里源
sudo sed -i "s@deb.debian.org@mirrors.aliyun.com@g" /etc/apt/sources.list

# 更新 apt 并安装 ffmpeg
sudo apt update && sudo apt upgrade -y
sudo apt install -y ffmpeg
# sudo apt install -y exiftool

# 更新 pip 并安装 markitdown
pip install -U pip && pip install markitdown[all]

# 安装 fastapi
pip install fastapi uvicorn[standard] python-multipart