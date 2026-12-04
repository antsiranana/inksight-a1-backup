"""Exercise presets, palette indices, legacy behavior and device frame packing."""
import ast
from pathlib import Path
from PIL import Image
from core.image_processing import convert_image_block, quantize_image_for_eink
from core.photo_styles import prepare_photo_style

# Load the actual packing function without importing unrelated renderer services.
tree = ast.parse(Path("core/renderer.py").read_text(encoding="utf-8"))
function = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                and node.name == "image_to_raw_2bpp")
namespace = {"Image": Image}
exec(compile(ast.Module(body=[function], type_ignores=[]), "renderer.py", "exec"), namespace)
pack = namespace["image_to_raw_2bpp"]
image = Image.new("RGB", (768, 552))
image.putdata([(x * 255 // 767, y * 255 // 551, (x + y) % 256)
               for y in range(552) for x in range(768)])
styles = ("classic", "natural", "sepia", "gray_atkinson", "gray_fs")
outputs = []
for style in styles:
    for colors in (2, 3, 4):
        result = convert_image_block(image, 768, 552, colors,
                                     photo_enhance=True, photo_style=style)
        allowed = {0, 255} if colors == 2 else ({0, 1, 3} if colors == 3 else {0, 1, 2, 3})
        if colors >= 3 and style.startswith("gray_"):
            allowed = {0, 1}
        assert set(result.getdata()) <= allowed, (style, colors)
        assert len(pack(result)) == 105984
        if colors == 4:
            outputs.append(result.tobytes())
    print("PASS", style)
assert len(set(outputs)) == len(styles)
assert quantize_image_for_eink(image, colors=4).tobytes() == quantize_image_for_eink(image, colors=4, photo_style="classic").tobytes()
assert prepare_photo_style(image, "unknown").tobytes() == image.tobytes()
print("PASS legacy defaults, distinct styles, valid palettes and frame lengths")
