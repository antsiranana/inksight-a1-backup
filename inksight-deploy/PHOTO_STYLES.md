# 相框照片风格

在设备配置页打开相框图片管理，选择照片风格，然后确认预览或加入轮播并保存配置。选择作用于该设备整组照片。预览完成后可使用现有“应用到屏幕”按钮。

| 风格 | 用途 |
| --- | --- |
| 经典四色 | 原有增强与 Atkinson，作为对照 |
| 自然暖调 | 保留暖色，降低冷色饱和度，适合人像 |
| 复古暖调 | 按亮度映射暖色渐变，再量化为屏幕颜色 |
| 黑白·清晰颗粒 | 只使用黑白像素，Atkinson 抖动 |
| 黑白·柔和层次 | 只使用黑白像素，Floyd–Steinberg 抖动 |

独立在线体验页的上传入口沿用默认风格。风格选择入口位于设备配置页的相框弹窗。API 可通过 MY_ADAPTIVE 的 mode_override.photo_style 指定 classic、natural、sepia、gray_atkinson 或 gray_fs。

将本目录全部文件上传至服务器 /inksight-deploy。通过 1Panel 终端执行以下命令，同时更新前后端。

```sh
cd /inksight-deploy
docker compose -f compose.yaml up -d --build --wait backend web
```

使用主 Dockerfile 构建。本次新增的 apply_photo_styles.py、photo_styles.py、check_photo_styles.py 必须与 Dockerfile 同目录。旧 Dockerfile.web-local 的备用构建不包含风格选择功能。

构建时自动检查五种风格在黑白、三色和四色屏的合法索引、768×552 的 105984 字节输出，以及默认行为。旧配置缺少 photo_style 时使用 classic。算法是独立实现的保守预设，具体参数仍需本机实屏比较。

本地验证使用原有 C++ 算法编译出的 Windows 动态库。服务器 Linux 镜像会重新编译自己的动态库并重跑检查。
