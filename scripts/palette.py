"""Compare thumbnail palettes without writing to source images."""
import argparse
import sys


def brightness(rgb):
    return sum(x * w for x, w in zip(rgb, (0.2126, 0.7152, 0.0722)))


def hex_color(rgb):
    return "#%02X%02X%02X" % tuple(rgb)


def inspect(path):
    from PIL import Image, ImageOps

    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGBA")
    print(path, image.size)
    image.thumbnail((256, 256))
    data = getattr(image, "get_flattened_data", image.getdata)()
    pixels = [(r, g, b) for r, g, b, a in data if a >= 128]
    if not pixels:
        print("没有足够不透明的像素")
        return
    n = len(pixels)
    sample = Image.new("RGB", (n, 1))
    sample.putdata(pixels)
    colors = sample.quantize(colors=7)
    palette = colors.getpalette()
    for count, i in sorted(colors.getcolors(), reverse=True):
        print(hex_color(palette[i*3:i*3+3]), f"{count/n:.1%}", end="  ")
    top = sorted(pixels, key=brightness)[-max(1, n//100):]
    mean = [round(sum(channel)/len(top)) for channel in zip(*top)]
    print("\n最亮 1% 均色", hex_color(mean))
    print(f"暗部占比（加权亮度 < 64） {sum(brightness(p)<64 for p in pixels)/n:.1%}")


if __name__ == "__main__":
    sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="比较一张或多张图片的配色")
    parser.add_argument("images", nargs="+")
    args = parser.parse_args()
    for path in args.images:
        try:
            inspect(path)
        except ImportError:
            parser.error("请先安装 Pillow")
        except OSError as exc:
            parser.error(str(exc))
