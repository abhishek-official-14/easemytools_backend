
# from PIL import Image
# import io

# def compress_image(image, target_kb, output_format):
#     target_bytes = target_kb * 1024
#     output_format = output_format.upper()

#     if output_format == 'JPEG' or image.mode in ('RGBA','P'):
#         image = image.convert("RGB")

#     img_io = io.BytesIO()
#     quality = 90

#     image.save(img_io, format=output_format, quality=quality, optimize=True)

#     while img_io.tell() > target_bytes:
#         w,h = image.size
#         image = image.resize((int(w*0.9), int(h*0.9)))
#         img_io.seek(0)
#         img_io.truncate(0)
#         image.save(img_io, format=output_format, quality=quality, optimize=True)

#     img_io.seek(0)
#     return img_io




# from PIL import Image
# import io


# def compress_image(image, target_kb, output_format=None):
#     target_bytes = target_kb * 1024

#     # ---------- AUTO FORMAT DETECT ----------
#     if output_format is None or output_format == "":
#         output_format = image.format or "JPEG"

#     output_format = output_format.upper()

#     # ---------- MODE FIX ----------
#     if output_format in ["JPEG", "JPG"] and image.mode in ("RGBA", "P"):
#         image = image.convert("RGB")

#     if output_format == "WEBP" and image.mode != "RGB":
#         image = image.convert("RGB")

#     img_io = io.BytesIO()

#     # ---------- QUALITY SEARCH ----------
#     min_q = 1
#     max_q = 95
#     best_quality = 85

#     if output_format not in ["PNG"]:
#         while min_q <= max_q:
#             mid = (min_q + max_q) // 2
#             img_io.seek(0)
#             img_io.truncate(0)

#             image.save(
#                 img_io,
#                 format=output_format,
#                 quality=mid,
#                 optimize=True
#             )

#             if img_io.tell() > target_bytes:
#                 max_q = mid - 1
#             else:
#                 best_quality = mid
#                 min_q = mid + 1

#     # ---------- SAVE BEST QUALITY ----------
#     img_io.seek(0)
#     img_io.truncate(0)

#     if output_format == "PNG":
#         image.save(img_io, format=output_format, optimize=True)
#     else:
#         image.save(
#             img_io,
#             format=output_format,
#             quality=best_quality,
#             optimize=True
#         )

#     current_size = img_io.tell()

#     # ---------- MICRO RESIZE ----------
#     while current_size > target_bytes:
#         w, h = image.size
#         image = image.resize((int(w * 0.98), int(h * 0.98)), Image.LANCZOS)

#         img_io.seek(0)
#         img_io.truncate(0)

#         if output_format == "PNG":
#             image.save(img_io, format=output_format, optimize=True)
#         else:
#             image.save(
#                 img_io,
#                 format=output_format,
#                 quality=best_quality,
#                 optimize=True
#             )

#         current_size = img_io.tell()

#     img_io.seek(0)
#     return img_io, output_format















from PIL import Image
import io


def compress_image(image, target_kb, output_format=None):
    target_bytes = target_kb * 1024

    # Auto detect format
    if not output_format:
        output_format = image.format or "JPEG"

    output_format = output_format.upper()

    # Mode fixes
    if output_format in ["JPEG", "JPG"] and image.mode in ("RGBA", "P"):
        image = image.convert("RGB")

    if output_format == "WEBP" and image.mode != "RGB":
        image = image.convert("RGB")

    img_io = io.BytesIO()

    # ---------- QUALITY SEARCH ----------
    min_q = 1
    max_q = 95
    best_quality = 85

    if output_format != "PNG":
        while min_q <= max_q:
            mid = (min_q + max_q) // 2

            img_io.seek(0)
            img_io.truncate(0)

            image.save(
                img_io,
                format=output_format,
                quality=mid,
                optimize=True
            )

            if img_io.tell() > target_bytes:
                max_q = mid - 1
            else:
                best_quality = mid
                min_q = mid + 1

    # Save with best quality
    img_io.seek(0)
    img_io.truncate(0)

    if output_format == "PNG":
        image.save(img_io, format=output_format, optimize=True)
    else:
        image.save(
            img_io,
            format=output_format,
            quality=best_quality,
            optimize=True
        )

    current_size = img_io.tell()

    # ---------- MICRO RESIZE ----------
    while current_size > target_bytes:
        w, h = image.size
        image = image.resize((int(w * 0.98), int(h * 0.98)), Image.LANCZOS)

        img_io.seek(0)
        img_io.truncate(0)

        if output_format == "PNG":
            image.save(img_io, format=output_format, optimize=True)
        else:
            image.save(
                img_io,
                format=output_format,
                quality=best_quality,
                optimize=True
            )

        current_size = img_io.tell()

    img_io.seek(0)
    return img_io, output_format
