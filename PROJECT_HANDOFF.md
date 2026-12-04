# InkSight 3.98″ A1 项目交接

## 2026-11-11 照片风格开发进度

- 新增服务端 classic、natural、sepia、gray_atkinson、gray_fs 五个预设。设备配置页相框管理弹窗提供风格选择，作用于整组轮播照片，通过 mode_overrides.MY_ADAPTIVE.photo_style 保存。旧配置默认 classic。
- 部署目录新增 apply_photo_styles.py、photo_styles.py、check_photo_styles.py、PHOTO_STYLES.md。主 Dockerfile 在固定上游源码上应用补丁，并在构建时校验输出。部署包为 packages/inksight-photo-styles.zip。需同时重建 backend、web。
- 已验证五种风格在 2/3/4 色输出下的合法索引与 105984 字节帧长度、不同风格输出差异、默认参数兼容。原有 test_image_processing.py 的五个无 fixture 测试函数直接执行全部通过。前端 TypeScript 检查和完整生产构建通过。
- 算法是独立实现的保守暖调和黑白预设，仍待实屏调参。独立在线体验页使用默认风格，选择入口位于设备配置页。
- 服务器 SSH 为 antsira@192.168.5.125:22921，主机密钥记录在 .tools/known_hosts。2026-11-11 已登录并完成主 Dockerfile 的 Linux 前后端镜像构建、构建内五风格回归及容器切换。配置页 HTTP 200，设备继续正常连接。经 web:3000 的 /api/preview 转发实际请求五种风格，均得到 768×552 PNG、105984 字节帧及不同内容哈希。灰度照片区域为黑白，状态栏仍可能有红黄。实屏偏好待用户比较。用户确认现有屏幕全刷约 16 秒。
- 服务器回退文件为 /inksight-deploy-backup-20261111-photo，旧镜像标记 inksight-backend:before-photo-styles 和 inksight-web:before-photo-styles。验证发现从后端容器回连宿主 LAN 端口超时，改用 Compose 内部 web:3000 并带原 Host 验证网页代理；宿主访问局域网配置页正常。
- 固定版本源码已下载至 inksight-6e71de0d4775765166dcd04796d90be4ec5122ef。开发验证工具位于 .tools。旧 Dockerfile.web-local 未包含此次风格选择，使用主 Dockerfile 部署。

记录日期为 2026-11-11。用户已确认自建站的登录、设备配对、照片预览和实际刷图均正常。后续如果只做图像算法优化，可以从下方的服务端渲染代码开始。

## 工作区

| 位置 | 内容 |
| --- | --- |
| [firmware/](firmware/) | 贴主的原始 ZIP 和单独提取的合并固件 |
| [inksight-deploy/](inksight-deploy/) | 当前 1Panel 编排与镜像构建文件，后续部署修改以这里为准 |
| [packages/inksight-1panel.zip](packages/inksight-1panel.zip) | 当前部署文件的上传包 |
| [archive/](archive/) | 旧版部署包的解压副本，以及原固件 ZIP 的 macOS 元数据 |

上游应用源码由 Docker 构建从固定提交获取。此工作区保留部署文件和固件，算法开发时应检出同一提交。

## 设备与固件

- 硬件为 ESP32-C3 SuperMini，串口识别为 ESP32-C3 QFN32 v0.4、4 MB Flash、原生 USB-Serial/JTAG。调试时 Windows 端口为 `COM4`，设备 MAC 为 `44:7B:30:4E:43:60`。
- 屏幕为华为拆机 3.98″ A1，`768×552`，黑、白、黄、红四色。当前运行的是贴主提供的 A0/A1 固件，已从诊断程序恢复，恢复后通过写入校验和启动验证。[贴主发布说明](https://3dgo.app/models/makerworld/3005143)
- 当前固件原件是 [firmware_merged.bin](firmware/firmware_merged.bin)，与 [原始 ZIP](firmware/firmware_merged_A1_A0.zip) 内的同名文件逐字节一致。合并镜像从 `0x0` 烧录。上次恢复时只重写原镜像中的 `app0`（`0x10000`），板上的分区表和启动槽先经校验。整份合并镜像写入时会覆盖其范围内的配网存储。
- SHA-256 为 `b845fa17eac3c33839855c4ced6e42633657ee933b3dc514ae95db6bebbbd216`。
- 原固件配网热点为 `InkSight-4360`，配网页地址为 `http://192.168.4.1`。配网历史上出现过间歇掉线，最小热点测试也曾复现，具体硬件原因未定位。当前实际刷图已稳定。
- [krstc 的 A1 开源分支](https://github.com/krstc/InkSight_adapt_HUAWEI_eink) 可用来研究 JD79665 的屏幕驱动和像素映射。该分支的固件未在这块板上实测。贴主定制服务器的公开源码未找到。

## 服务器与版本

| 项目 | 当前配置 |
| --- | --- |
| 主机 | Ubuntu x86_64，主机名 `mudrockspotato`，局域网 IP `192.168.5.125` |
| 管理 | 1Panel + Docker Compose，项目名 `inksight` |
| 服务端路径 | `/inksight-deploy/compose.yaml`，Dockerfile 与其同目录 |
| 用户和设备入口 | `http://192.168.5.125:18300`，设备配置页为 `/zh/config` |
| 上游版本 | [datascale-ai/inksight v0.6.0](https://github.com/datascale-ai/inksight/releases/tag/v0.6.0)，固定提交 `6e71de0d4775765166dcd04796d90be4ec5122ef` |
| 后端 | `inksight-backend-1`，Python 3.11、FastAPI、容器内部端口 8080 |
| 前端 | `inksight-web-1`，Node.js 22、Next.js 16.1.6，容器端口 3000 映射到 `192.168.5.125:18300` |
| 转发 | 网页容器将 `/api` 请求转发到 `http://backend:8080` |
| 持久化 | Docker 卷 `inksight_data` 挂载到后端 `/data`，保存主库、缓存、上传图片和登录签名密钥 |

局域网是已经验证的入口。Cloudflare Tunnel 的公网入口未在本次交接中核实。服务端修复和预览调试可直接使用局域网地址。

## 部署文件中的修复

- [Dockerfile](inksight-deploy/Dockerfile) 使用发布包里的 Inter 和 Noto Serif SC 本地字体。Next.js 启动仍需 TypeScript，因此镜像构建后保留它，并在构建时检查可加载。
- 后端构建阶段用上游 `backend/scripts/build_native_dither.py` 编译 `libeink_dither.so`，复制到运行镜像的 `/app/core/native/`。缺少该库时，自建站的照片预览会报错。构建会验证 `768×552` 四色索引和 `105984` 字节的 2 bpp 输出。
- 网页增加 **3.98″ A1** 尺寸选项，对应 `768×552`。照片预览颜色选择 **黑白红黄**。
- [Dockerfile.web-local](inksight-deploy/Dockerfile.web-local) 用于镜像站拉取 Node 超时时，从正在运行的前端镜像构建，只补入 A1 尺寸选项。新部署优先用主 Dockerfile。

从 1Panel 终端按需重建服务。

```bash
cd /inksight-deploy
docker compose -f compose.yaml up -d --build --no-deps --wait backend
docker compose -f compose.yaml up -d --build --no-deps web
```

如果 1Panel 镜像站拉取 Node 再次超时，把 `Dockerfile.web-local` 上传到 `/inksight-deploy`，可复用本地前端镜像。

```bash
cd /inksight-deploy &&
docker image tag "$(docker inspect -f '{{.Image}}' inksight-web-1)" inksight-web-base:local &&
docker buildx build --builder default --pull=false --network=none --load \
  -f Dockerfile.web-local -t inksight-web:latest . &&
docker compose -f compose.yaml up -d --no-build --no-deps --pull never --force-recreate web
```

## 算法优化入口

相框模式 `MY_ADAPTIVE` 处理本地上传的照片。网页预览输出调色板 PNG，设备请求四色渲染时接收 2 bpp 原始帧。屏幕固件负责把逻辑颜色索引映射到驱动芯片并刷新。

| 上游文件 | 用途 |
| --- | --- |
| `backend/core/modes/builtin/my_adaptive.json` | 相框布局、裁切方式、照片增强开关 |
| `backend/core/image_processing.py` | EXIF 方向处理、缩放裁切、照片增强和四色量化入口 |
| `backend/core/native/eink_dither.cpp` | Atkinson 抖动、最近颜色计算、四色调色板 |
| `backend/core/native_dither.py` | Python 与 C++ 的接口，加载原生库并生成索引图 |
| `backend/core/config.py` | Python 侧颜色定义，调色板改动要和 C++ 对照 |
| `backend/core/json_renderer.py` | 读取上传图像并渲染到对应布局 |
| `backend/api/routes/render.py` | 网页预览、预览流和设备取图入口 |
| `backend/core/renderer.py` | 调色板 PNG 和 2 bpp 输出编码 |
| `backend/api/routes/device.py` | 「应用到屏幕」的预览推送队列 |
| `webapp/components/ui/screen-size-select.tsx` | 网页预览尺寸选择，当前部署在镜像构建时加入 A1 选项 |

当前四色逻辑索引为 `0=黑、1=白、2=黄、3=红`。每字节从高位到低位打包四个像素，`768×552` 帧长度为 `105984` 字节。优化时先保留这些设备协议约定，优先比较逐图裁切、亮度、对比度、饱和度和抖动算法。用固定照片对比网页预览与实屏效果，尤其留意人像肤色、红黄分界和暗部细节。

## 已验证的回归基线

- 后端更新后，局域网接口对示例照片返回了 HTTP 200、`768×552` 的调色板 PNG，实际使用索引 0、1、2、3。[四色预览测试](http://192.168.5.125:18300/api/preview?persona=MY_ADAPTIVE&w=768&h=552&colors=4&no_cache=1&mode_override=%7B%22image_url%22%3A%22%2Fstatic%2Fart%2Fmoyun.png%22%7D)
- 前端带 A1 尺寸选项的生产构建已在本地通过。用户随后确认当前功能正常。
- 相框模式可以先保存，再等待设备按刷新周期拉取。「应用到屏幕」要求设备处于活跃状态。当前 v0.6.0 后端以 15 分钟未收到心跳判定离线，排查时结合刷新周期和「上次在线时间」。
