"""Apply the photo-style extension to the pinned InkSight source during builds."""
from pathlib import Path
import sys

root = Path(sys.argv[1])

def replace(path, old, new, count=1):
    target = root / path
    text = target.read_text(encoding="utf-8")
    if text.count(old) != count:
        raise RuntimeError(f"Unexpected upstream content in {path}: {old!r}")
    target.write_text(text.replace(old, new), encoding="utf-8")

path = "backend/core/image_processing.py"
replace(path, "from . import native_dither", "from . import native_dither\nfrom .photo_styles import prepare_photo_style, quantize_gray")
replace(path, "    photo_enhance: bool = False,", "    photo_enhance: bool = False,\n    photo_style: str = 'classic',", 2)
replace(path, "    prepared = enhance_photo_for_eink(rgb) if photo_enhance else rgb.convert(\"RGB\")", "    if photo_style in ('gray_atkinson', 'gray_fs'):\n        return quantize_gray(rgb, colors, photo_style)\n    prepared = enhance_photo_for_eink(rgb) if photo_enhance else rgb.convert(\"RGB\")\n    prepared = prepare_photo_style(prepared, photo_style)")
replace(path, "        photo_enhance=photo_enhance,", "        photo_enhance=photo_enhance,\n        photo_style=photo_style,")
path = "backend/core/json_renderer.py"
replace(path, '    photo_enhance = bool(block.get("photo_enhance", False))', '    photo_enhance = bool(block.get("photo_enhance", False))\n    photo_style = ctx.content.get("photo_style", "classic") if photo_enhance else "classic"')
replace(path, "            photo_enhance=photo_enhance,", "            photo_enhance=photo_enhance,\n            photo_style=photo_style,", 3)
replace(path, "                photo_enhance=photo_enhance,\n            photo_style=photo_style,", "                photo_enhance=photo_enhance,\n                photo_style=photo_style,")
path = "webapp/app/config/page.tsx"
replace(path, '  const [adaptiveImageUrls, setAdaptiveImageUrls] = useState<string[]>([]);', '  const [adaptiveImageUrls, setAdaptiveImageUrls] = useState<string[]>([]);\n  const [photoStyle, setPhotoStyle] = useState("classic");')
replace(path, '        if (adaptiveOv) {', '        setPhotoStyle(typeof adaptiveOv?.photo_style === "string" ? adaptiveOv.photo_style : "classic");\n        if (adaptiveOv) {')
replace(path, 'image_urls: [...adaptiveImageUrls], image_url: adaptiveImageUrls[0] || ""', 'image_urls: [...adaptiveImageUrls], image_url: adaptiveImageUrls[0] || "", photo_style: photoStyle')
replace(path, '              <div className="grid grid-cols-3 gap-2">', '''              <label className="block text-sm text-ink">
                {tr("照片风格（整组轮播）", "Photo style (all photos)")}
                <select value={photoStyle} onChange={(event) => setPhotoStyle(event.target.value)} className="mt-2 block w-full rounded border border-ink/20 bg-white p-2">
                  <option value="classic">{tr("经典四色", "Classic colors")}</option>
                  <option value="natural">{tr("自然暖调 · 人像", "Natural warmth · portraits")}</option>
                  <option value="sepia">{tr("复古暖调 · 红黄层次", "Sepia · warm tones")}</option>
                  <option value="gray_atkinson">{tr("黑白 · 清晰颗粒", "Monochrome · Atkinson")}</option>
                  <option value="gray_fs">{tr("黑白 · 柔和层次", "Monochrome · Floyd–Steinberg")}</option>
                </select>
              </label>
              <div className="grid grid-cols-3 gap-2">''')
