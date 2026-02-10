[app]
title = AgriChatBot
package.name = agrichatbot
package.domain = org.agri

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,pkl

version = 1.0

requirements = python3,kivy,kivymd,google-generativeai,joblib,numpy,lightgbm,scikit-learn,plyer,android

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 31
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True

android.archs = arm64-v8a,armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
