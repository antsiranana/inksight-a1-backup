# InkSight A1

面向华为拆机 3.98 英寸 A1 四色墨水屏的自托管电子相框与信息看板，基于 InkSight 扩展照片风格和 A1 显示尺寸支持。

通过网页上传照片、选择显示风格、预览并应用到设备，支持多图轮播。图像由服务器完成裁切、增强和抖动处理，ESP32-C3 接收设备帧并驱动屏幕。

## 功能

- A1 可见分辨率 768×552，黑、白、黄、红四色。
- 相框支持最多 6 张图片，按设备刷新周期轮播。
- 经典四色、自然暖调、复古暖调、Atkinson 黑白和 Floyd–Steinberg 黑白五种照片风格。
- 网页预览和设备取图共用渲染流程，风格选择随设备配置保存。
- Docker Compose 部署，支持 1Panel，数据通过 Docker 卷持久化。
- 使用本地字体与原生 C++ 抖动库。

## 使用

```sh
git clone https://github.com/antsiranana/inksight-a1-backup.git
cd inksight-a1-backup/inksight-deploy
```

根据部署主机地址调整 compose.yaml 中的端口绑定、允许的 Host 和 CORS，然后启动服务。

```sh
docker compose up -d --build --wait backend web
```

在网页中登录并配对设备，打开设备配置页的相框图片管理，上传照片并选择风格，确认预览或加入轮播后保存。风格作用于该设备整组照片。

| 风格 | 显示效果 |
| --- | --- |
| 经典四色 | 原有照片增强和 Atkinson 四色抖动 |
| 自然暖调 | 保留暖色并降低冷色饱和度 |
| 复古暖调 | 按亮度生成红黄暖色渐变 |
| 黑白·清晰颗粒 | Atkinson 黑白抖动 |
| 黑白·柔和层次 | Floyd–Steinberg 黑白抖动 |

独立在线体验页使用默认风格。黑白风格作用于照片区域，状态栏可使用红黄。A1 原厂四色全刷实机约 16 秒，具体效果与屏幕批次和照片内容有关。

## 开发

前端采用 Next.js 16.1.6、React 和 TypeScript，后端采用 Python 3.11、FastAPI、Pillow 与 C++ 抖动库。前端代理 `/api` 到后端，后端将配置和上传图片保存在持久化数据卷。

| 路径 | 内容 |
| --- | --- |
| backend/ | API、设备配置、图像处理与渲染 |
| backend/core/photo_styles.py | 照片风格算法 |
| backend/core/image_processing.py | 裁切、增强和量化 |
| backend/core/json_renderer.py | 图片块渲染 |
| webapp/ | 网页界面 |
| webapp/app/config/page.tsx | 相框管理与风格选择 |
| inksight-deploy/ | Docker 构建、部署补丁与输出检查 |

部署 Dockerfile 从固定上游提交构建并应用本目录补丁。修改 backend 或 webapp 时，同步更新 `inksight-deploy/apply_photo_styles.py` 和 `photo_styles.py`，使部署输出与源码一致。构建会检查五种风格的合法颜色索引和设备帧长度。

设备输出采用 2 bpp，颜色索引为 `0=黑、1=白、2=黄、3=红`，每字节高位优先打包四个像素，768×552 帧长为 105984 字节。彩色色阶和自定义波形是后续开发方向。

欢迎通过 Issue 和 Pull Request 改进图像算法、界面和硬件适配。提交显示相关改动时，请注明屏幕批次、分辨率及实屏测试结果。

## 开源许可

项目代码采用 MIT 许可，允许使用、修改、分发和二次开发。分发时保留版权和许可声明，字体及其他第三方组件遵循各自许可。来源与固件分发说明见 THIRD_PARTY_NOTICES.md。 [MIT 许可](LICENSE)

本项目基于 InkSight v0.6.0，固定上游提交为 `6e71de0d4775765166dcd04796d90be4ec5122ef`。 [InkSight 上游](https://github.com/datascale-ai/inksight)
