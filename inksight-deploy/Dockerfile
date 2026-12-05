# syntax=docker/dockerfile:1
FROM python:3.11-slim-bookworm AS source
ADD --checksum=sha256:60531b1d7409652032bbce404d314aea2e29e1dc8ecbdd3e8f660f66cb92b5d1 https://codeload.github.com/datascale-ai/inksight/tar.gz/6e71de0d4775765166dcd04796d90be4ec5122ef /tmp/inksight.tar.gz
RUN mkdir /source \
    && tar -xzf /tmp/inksight.tar.gz -C /source --strip-components=1 --wildcards '*/backend' '*/webapp'
COPY apply_photo_styles.py /tmp/apply_photo_styles.py
COPY photo_styles.py /source/backend/core/photo_styles.py
RUN python /tmp/apply_photo_styles.py /source

FROM python:3.11-slim-bookworm AS dither
WORKDIR /app
RUN apt-get update \
    && apt-get install -y --no-install-recommends g++ \
    && rm -rf /var/lib/apt/lists/*
COPY --from=source /source/backend/scripts/build_native_dither.py ./scripts/
COPY --from=source /source/backend/core/native/eink_dither.cpp ./core/native/
RUN python scripts/build_native_dither.py

FROM python:3.11-slim-bookworm AS backend
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
RUN apt-get update \
    && apt-get install -y --no-install-recommends libopus0 libstdc++6 tzdata \
    && rm -rf /var/lib/apt/lists/*
COPY --from=source /source/backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY --from=source /source/backend/ ./
COPY --from=dither /app/core/native/libeink_dither.so ./core/native/
COPY licenses/ ./licenses/
COPY check_photo_styles.py /tmp/check_photo_styles.py
RUN PYTHONPATH=/app python /tmp/check_photo_styles.py
RUN python - <<'PY'
from PIL import Image
from core.config import EINK_4COLOR_PALETTE
from core.image_processing import quantize_image_for_eink
from core.renderer import image_to_raw_2bpp

width, height = 768, 552
image = Image.new("RGB", (width, height))
for index in range(4):
    color = tuple(EINK_4COLOR_PALETTE[3 * index:3 * index + 3])
    image.paste(color, (192 * index, 0, 192 * (index + 1), height))

preview = quantize_image_for_eink(image, colors=4)
assert preview.mode == "P"
assert [preview.getpixel((192 * index + 96, 276)) for index in range(4)] == [0, 1, 2, 3]
assert len(image_to_raw_2bpp(preview)) == 105984
PY
RUN sed -i '/^_DB_DIR = /c\_DB_DIR = "/data"' core/db.py \
    && sed -i '/^_CACHE_DB_PATH = /c\_CACHE_DB_PATH = "/data/cache.db"' core/cache.py \
    && sed -i '/^DB_PATH = /c\DB_PATH = "/data/inksight.db"' core/stats_store.py \
    && sed -i '/^    secret_file = /c\    secret_file = "/data/.jwt_secret"' core/auth.py \
    && mkdir -p /data/uploads \
    && ln -s /data/uploads /app/runtime_uploads \
    && chown -R 10001:10001 /data \
    && chmod 0700 /data
USER 10001:10001
CMD ["python", "-m", "uvicorn", "api.index:app", "--host", "0.0.0.0", "--port", "8080"]

FROM node:22-bookworm-slim AS web
WORKDIR /app
COPY licenses/ ./licenses/
ENV INKSIGHT_BACKEND_API_BASE=http://backend:8080 NEXT_TELEMETRY_DISABLED=1
COPY --from=source /source/webapp/package.json /source/webapp/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY --from=source /source/webapp/ ./
COPY --from=source /source/backend/fonts/truetype/Inter_24pt-Medium.ttf /source/backend/fonts/truetype/NotoSerifSC-Regular.ttf /source/backend/fonts/truetype/NotoSerifSC-Bold.ttf ./app/fonts/
RUN node <<'JS'
const fs = require('node:fs')
const path = 'app/layout.tsx'
const original = fs.readFileSync(path, 'utf8')
const importLine = 'import { Inter, Noto_Serif_SC } from "next/font/google";'
const fontDeclarations = /const inter = Inter\(\{[\s\S]*?\}\);\s*const notoSerifSc = Noto_Serif_SC\(\{[\s\S]*?\}\);/
if (!original.includes(importLine) || !fontDeclarations.test(original)) {
  throw new Error('Unexpected upstream font declarations')
}
const localFonts = `const inter = localFont({
  src: "./fonts/Inter_24pt-Medium.ttf",
  weight: "500",
  variable: "--font-inter",
});

const notoSerifSc = localFont({
  src: [
    { path: "./fonts/NotoSerifSC-Regular.ttf", weight: "400" },
    { path: "./fonts/NotoSerifSC-Bold.ttf", weight: "700" },
  ],
  preload: false,
  variable: "--font-noto-serif-sc",
});`
fs.writeFileSync(path, original
  .replace(importLine, 'import localFont from "next/font/local";')
  .replace(fontDeclarations, localFonts))

const sizePickerPath = 'components/ui/screen-size-select.tsx'
const sizePicker = fs.readFileSync(sizePickerPath, 'utf8')
const optionsStart = 'const OPTIONS = ['
if (!sizePicker.includes(optionsStart)) {
  throw new Error('Unexpected upstream screen size selector')
}
const a1Option = `  { w: 768, h: 552, zh: '3.98" A1', en: '3.98" A1' },`
fs.writeFileSync(sizePickerPath, sizePicker.replace(optionsStart, optionsStart + '\n' + a1Option))
JS
RUN npm run build \
    && node -e "require.resolve('typescript')" \
    && chown -R node:node .next
ENV NODE_ENV=production
USER node
CMD ["npm", "run", "start", "--", "--hostname", "0.0.0.0"]
