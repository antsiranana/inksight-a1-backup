# 来源与第三方许可

## 应用代码

前后端基于 datascale-ai/inksight v0.6.0，提交 `6e71de0d4775765166dcd04796d90be4ec5122ef`。原作者为 datascale-ai，代码使用 MIT 许可。上游版权与许可全文保存在 LICENSE 和 licenses/InkSight-Upstream-MIT.txt。本项目 A1 照片风格、界面扩展与部署改动也按 MIT 分发。 [上游项目](https://github.com/datascale-ai/inksight)

## 字体

字体来自固定上游源码包。后端的 TTF、PCF 和前端 app/fonts 中的副本遵循各自字体许可。复制、转换或修改字体时需保留版权声明，并遵守保留字体名称等条件。

| 字体 | 字体文件中的版权信息 | 许可 |
| --- | --- | --- |
| Inter | Copyright 2016 The Inter Project Authors | SIL Open Font License 1.1 |
| Noto Serif SC | (c) 2017–2024 Adobe | SIL Open Font License 1.1 |
| Lora | Copyright 2011 The Lora Project Authors，保留字体名称 Lora | SIL Open Font License 1.1 |
| WenQuanYi Bitmap Song / Zen Hei | Qianqian Fang、WenQuanYi 项目及其贡献者，详见随附说明 | GPL v2，附字体嵌入例外 |

许可全文与原项目说明保存在 licenses/。WenQuanYi 源字体可从原项目获取，对字体的再分发和修改应满足其 GPL 条款。 [WenQuanYi 原项目](https://sourceforge.net/projects/wqy/) · [Inter](https://github.com/rsms/inter) · [Noto CJK](https://github.com/notofonts/noto-cjk) · [Lora](https://github.com/cyrealtype/Lora-Cyrillic)

WenQuanYi 随附 README 的文档许可为 GFDL，参见其中声明及 licenses/GFDL-1.2.txt。其他字体 OFL 文件也包含各自发布源的版权声明，字体二进制中的版权信息继续保留。

## 运行依赖与资源

Python 和 npm 依赖由 backend/requirements.txt、webapp/package.json 与 package-lock.json 定义，分发依赖及容器镜像时需保留各依赖自带的 LICENSE/NOTICE。上游图标和示例图片沿用固定源码包中的文件及可用来源声明，第三方权利继续由原权利人持有。

## 固件与波形

本项目当前发布内容为前后端及部署工具。应用内固件下载功能沿用上游发布源，使用前应核对对应屏幕批次、来源和许可。

后续添加固件、屏幕驱动或 LUT 时，随发布提供来源仓库、具体提交或版本、原作者、许可全文、修改说明及构建方法。GPL 组件按其条款提供对应源码及构建材料。上游未明确授予再分发权限的二进制应先取得授权。应用的 MIT 许可只覆盖有权按 MIT 授权的项目代码。

A1 驱动与波形研究参考包含 krstc/InkSight_adapt_HUAWEI_eink、Natsuki-Min/jd79665aa-driver 和 atunverse/moink。引用其实现时逐项核对相应版本许可。 [A1 适配](https://github.com/krstc/InkSight_adapt_HUAWEI_eink) · [JD79665AA 研究](https://github.com/Natsuki-Min/jd79665aa-driver) · [MoInk](https://github.com/atunverse/moink)
