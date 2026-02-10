# Run this in Google Colab to build APK

# Install buildozer
!pip install buildozer
!pip install cython

# Install dependencies
!sudo apt update
!sudo apt install -y git zip unzip openjdk-17-jdk autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

# Upload your project folder to Colab, then:
%cd /content/AgriChatBot

# Build APK
!buildozer android debug

# Download the APK from bin/ folder
