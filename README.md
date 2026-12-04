# InkSight A1 照片风格版本备份

本仓库保存华为 3.98 英寸 A1 四色墨水屏的 InkSight 前后端源码快照与可复现部署文件。备份整理于 2026-12-05，最近一次服务器部署和线上验证记录为 2026-11-11。

上游为 datascale-ai/inksight v0.6.0，固定提交 `6e71de0d4775765166dcd04796d90be4ec5122ef`。沿用上游 LICENSE，源码文件校验值见 SOURCE_MANIFEST.json。

## 前后端设计

```mermaid
flowchart LR
  Browser[设备配置网页] --> Web[Next.js 16.1.6 / Node.js 22]
  Web -->|API 代理| API[FastAPI / Python 3.11]
  API --> Config[设备配置与 SQLite]
  API --> Images[裁切、增强、风格、抖动]
  Images --> PNG[调色板 PNG 预览]
  Images --> Frame[2 bpp 设备帧]
  Frame --> Device[ESP32-C3 / A1 四色屏]
```

前端的设备配置页在相框图片管理弹窗提供照片风格选择。选择随 `mode_overrides.MY_ADAPTIVE.photo_style` 保存，作用于该设备整组轮播照片。独立在线体验页使用默认风格。

后端沿用静态内容参数合并与现有渲染入口，将风格交给图片块的共同处理流程。网页 PNG 预览与设备取图使用相同的渲染逻辑。默认值为 classic，缺少新参数的旧配置沿用默认处理。

| 参数 | 照片处理 |
| --- | --- |
| classic | 原有照片增强和 Atkinson 量化 |
| natural | 保留暖色并降低冷色饱和度，再四色量化 |
| sepia | 根据亮度生成暖色渐变，再四色量化 |
| gray_atkinson | 灰度转换和 Atkinson 黑白抖动 |
| gray_fs | 灰度转换和 Floyd–Steinberg 黑白抖动 |

黑白风格的照片区域限定为黑白像素，布局状态栏可使用红黄。彩色色阶 LUT、快刷和局刷仍处于资料研究阶段，当前备份的照片预设输出标准四色帧。

## 代码位置

| 路径 | 职责 |
| --- | --- |
| backend/core/photo_styles.py | 自然暖调、复古暖调及黑白风格 |
| backend/core/image_processing.py | 缩放裁切、照片增强和量化入口 |
| backend/core/json_renderer.py | 读取风格参数并渲染本地、预取和远程图片 |
| backend/core/native/ | 原生 C++ Atkinson 实现 |
| backend/core/renderer.py | PNG 和 2 bpp 输出 |
| webapp/app/config/page.tsx | 风格选择、预览与配置保存 |
| webapp/components/ui/screen-size-select.tsx | 768×552 A1 尺寸选项 |
| webapp/app/layout.tsx | 本地字体加载 |
| inksight-deploy/ | 当前生产部署配方、源码补丁与构建检查 |

## 部署和恢复

从 `inksight-deploy` 目录部署。该目录的 Dockerfile 下载校验过的上游提交，再应用同目录补丁并构建镜像。仓库根目录的 backend 与 webapp 是已应用改动的独立源码快照，用于阅读和后续开发。修改快照后应同步部署补丁，保证两者一致。

```sh
cd inksight-deploy
docker compose -f compose.yaml up -d --build --wait backend web
```

Compose 保留原部署的局域网绑定 `192.168.5.125:18300`。更换主机时同步修改端口绑定、允许的 Host 和 CORS 配置。后端容器内部端口为 8080，网页容器内部端口为 3000。

`inksight_data` 卷挂载后端 `/data`，保存数据库、图片和登录密钥。恢复已有运行数据需要另行恢复该卷。本仓库备份源码和部署配方，运行数据存放于原服务器。

完整部署需要同目录的 apply_photo_styles.py、photo_styles.py 和 check_photo_styles.py。Dockerfile.web-local 是历史备用构建，只包含尺寸补丁。

## 验证记录与显示协议

2026-11-11 已通过五种风格在 2/3/4 色下的合法索引与帧长度检查、默认行为兼容检查、原有五项图片处理测试、前端 TypeScript 检查和完整生产构建。服务器 Linux 镜像构建和构建内检查通过。线上五种 PNG 预览具有不同内容哈希，配置页返回 HTTP 200，设备持续连接。

A1 可见分辨率为 768×552，四色逻辑索引为 `0=黑、1=白、2=黄、3=红`，每字节高位优先打包四像素，帧长 105984 字节。用户确认当前实机刷新约 16 秒。照片风格的实屏偏好仍需人工比较。

原有屏幕固件的版本来源、校验值和历史排查保存在 PROJECT_HANDOFF.md。此备份以当前前后端和部署文件为范围。
