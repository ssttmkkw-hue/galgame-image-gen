"""Assemble Cubism-ready texture layers from the generated raster artwork."""
import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageCms, ImageDraw
from psd_tools import PSDImage
from psd_tools.constants import Resource
from psd_tools.psd.image_resources import ImageResource

ROOT = Path(__file__).resolve().parent
V2 = ROOT.parent / "v2_统一规范"
sys.path.insert(0, str(V2 / "tools"))
from face_layers import align_donor

LAYOUT = json.loads((ROOT / "part-layout.json").read_text(encoding="utf-8"))
SIZE = tuple(LAYOUT["canvas"])
FACE_BOX = tuple(LAYOUT["faceBox"])
FACE_SIZE = (FACE_BOX[2] - FACE_BOX[0], FACE_BOX[3] - FACE_BOX[1])
FACE_OFFSET = FACE_BOX[:2]
MOUTH_STATES = {"Closed": None, "A": "02", "I": "I", "U": "U", "E": "06", "O": "01"}
EYE_STATES = {"Open": None, "Half": "14", "Closed": "15"}


@dataclass(frozen=True)
class Part:
    name: str
    image: Image.Image
    origin: tuple[int, int]
    visible: bool = True


def read_image(path):
    with Image.open(path) as image:
        return image.convert("RGBA")


def write_json(path, content):
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def polygon_mask(size, vertices, feather):
    mask = Image.new("L", size)
    ImageDraw.Draw(mask).polygon([tuple(point) for point in vertices], fill=255)
    distance = cv2.distanceTransform(np.asarray(mask), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
    ramp = np.clip((distance - 1) / feather, 0, 1)
    return ramp * ramp * (3 - 2 * ramp)


def region_part(name, texture, opacity, offset=(0, 0), visible=True):
    pixels = np.asarray(texture).copy()
    pixels[:, :, 3] = np.rint(np.clip(opacity, 0, 1) * 255).astype(np.uint8)
    pixels[pixels[:, :, 3] == 0, :3] = 0
    rgba = Image.fromarray(pixels)
    box = rgba.getbbox(alpha_only=True)
    if not box:
        raise ValueError(f"Empty texture for {name}")
    return Part(name, rgba.crop(box), (offset[0] + box[0], offset[1] + box[1]), visible)


def split_alpha(original, matte):
    """Separate an overlapping texture without darkening the stationary seam."""
    top = original * matte
    remaining = np.divide(original - top, 1 - top, out=np.zeros_like(top), where=top < 1)
    return remaining, top


def ellipse_mask(center, radius, feather, size=FACE_SIZE):
    x, y = center
    y_grid, x_grid = np.indices((size[1], size[0]), dtype=np.float32)
    radius_ratio = np.hypot((x_grid - x) / radius[0], (y_grid - y) / radius[1])
    return np.clip((1 - radius_ratio) * min(radius) / feather, 0, 1)


def blend_skin(reference, candidate, erase):
    """Color-match the generated skin in a ring outside the face edit."""
    reference_rgb = np.asarray(reference, dtype=np.float32)[:, :, :3]
    candidate_rgb = np.asarray(candidate, dtype=np.float32)[:, :, :3]
    ring = (cv2.dilate((erase > 0).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0) & (erase <= 0)
    color_shift = np.clip(np.median((reference_rgb - candidate_rgb)[ring], axis=0), -10, 10)
    clean_rgb = np.clip(candidate_rgb + color_shift, 0, 255)
    rgb = np.rint(reference_rgb * (1 - erase[:, :, None]) + clean_rgb * erase[:, :, None])
    pixels = np.asarray(reference).copy()
    pixels[:, :, :3] = rgb.astype(np.uint8)
    return Image.fromarray(pixels)


def mouth_ink(name, artwork, clean_skin, center, visible=False, offset=FACE_OFFSET):
    """Use existing raster mouth art and remove the surrounding baked skin."""
    area = ellipse_mask(center, (28, 18), 4, artwork.size)
    pixels = np.asarray(artwork, dtype=np.float32)
    skin = np.asarray(clean_skin, dtype=np.float32)
    darkening = skin[:, :, 1] - pixels[:, :, 1]
    threshold = 5 if visible else 16
    seed = ((darkening > threshold) & (area > 0.6)).astype(np.uint8)
    count, labels, stats, centers = cv2.connectedComponentsWithStats(seed)
    if count < 2:
        raise ValueError(f"No mouth pixels isolated for {name}")
    x, y = center
    scores = stats[1:, cv2.CC_STAT_AREA] / (1 + np.hypot(centers[1:, 0] - x, centers[1:, 1] - y))
    lips = (labels == (int(np.argmax(scores)) + 1)).astype(np.uint8)
    if visible:
        lips |= seed & (ellipse_mask(center, (22, 10), 3, artwork.size) > 0.4)
    near_lips = cv2.dilate(lips, np.ones((5, 5), np.uint8)) > 0
    alpha = np.clip((darkening - 2) / 16, 0, 1) * near_lips * area
    color = np.divide(pixels[:, :, :3] - skin[:, :, :3] * (1 - alpha[:, :, None]),
                      alpha[:, :, None], out=np.zeros_like(pixels[:, :, :3]),
                      where=alpha[:, :, None] > 0)
    pixels[:, :, :3] = np.clip(np.rint(color), 0, 255)
    return region_part(name, Image.fromarray(pixels.astype(np.uint8)), alpha, offset, visible)


def place(canvas, part):
    canvas.alpha_composite(part.image, part.origin)


def compose(parts, size=SIZE):
    canvas = Image.new("RGBA", size)
    for part in parts:
        place(canvas, part)
    return canvas


def remap_rgba(image, x_map, y_map):
    premultiplied = np.asarray(image.convert("RGBa"))
    mapped = cv2.remap(premultiplied, x_map.astype(np.float32), y_map.astype(np.float32), cv2.INTER_LINEAR)
    return Image.fromarray(mapped, mode="RGBa").convert("RGBA")


def sway(part, amplitude, start):
    left, top = part.origin
    margin = 12
    full = Image.new("RGBA", (part.image.width + margin * 2, part.image.height))
    full.alpha_composite(part.image, (margin, 0))
    rows, cols = np.indices((full.height, full.width), dtype=np.float32)
    progress = np.clip((rows + top - start) / max(1, top + full.height - start), 0, 1)
    image = remap_rgba(full, cols - amplitude * progress ** 1.4, rows)
    return Part(part.name, image, (left - margin, top))


def save_psd(parts, folder, character, size=SIZE):
    psd = PSDImage.new(mode="RGBA", size=size, depth=8)
    srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    psd.image_resources[Resource.ICC_PROFILE] = ImageResource(key=Resource.ICC_PROFILE, data=srgb)
    for part in parts:
        layer = psd.create_pixel_layer(part.image, name=part.name, left=part.origin[0], top=part.origin[1])
        layer.visible = part.visible
    filename = folder / f"{character}_import.psd"
    psd.save(filename)
    reopened = PSDImage.open(filename)
    assert reopened.size == size and reopened.depth == 8
    assert len(reopened) == len(parts)
    for layer, part in zip(reopened, parts):
        assert layer.name == part.name and layer.visible == part.visible
        assert (layer.left, layer.top) == part.origin
        assert (layer.width, layer.height) == part.image.size
        assert layer.mask is None and layer.has_pixels()
        actual = np.asarray(layer.topil().convert("RGBA"))
        assert np.array_equal(actual, np.asarray(part.image)), layer.name
    return filename.name


def frame_index(pose, index):
    return read_image(next(pose.glob(f"{index}_*.png"))).crop(FACE_BOX)


def build_parts(character, profile):
    cast = V2 / "native_1024x1536" / profile["name"]
    pose = cast / "P01_daily"
    base = read_image(cast / "bodies" / "P01_daily.png").crop((0, 0, *SIZE))
    reference = base.crop(FACE_BOX)
    eyes = {k: polygon_mask(FACE_SIZE, profile[k], 5) for k in ("eyeR", "eyeL")}
    brows = {k: polygon_mask(FACE_SIZE, profile[k], 4) for k in ("browR", "browL")}
    mouth_support = ellipse_mask(profile["mouth"], (30, 19), 6)
    face_cut = polygon_mask(FACE_SIZE, [[45, 36], [132, 11], [207, 9], [253, 30], [251, 98],
                                        [221, 145], [174, 180], [121, 173], [70, 143], [48, 96]], 9)
    erase = np.maximum.reduce([*eyes.values(), *brows.values(), mouth_support])
    donor = read_image(ROOT / "sources" / f"{character}_face_clean.png")
    aligned, skin_registration = align_donor(reference, donor, Image.fromarray(np.uint8(erase * 255)))
    clean = blend_skin(reference, aligned, erase)

    master_alpha = np.asarray(base, dtype=np.float32)[:, :, 3] / 255
    hair_alphas = {}
    for side in ("L", "R"):
        hair_matte = polygon_mask(SIZE, profile[f"hair{side}"], 28 if character != "wakaba" else 19)
        master_alpha, hair_alphas[side] = split_alpha(master_alpha, hair_matte)
    face_slice = np.s_[FACE_BOX[1]:FACE_BOX[3], FACE_BOX[0]:FACE_BOX[2]]
    master_alpha[face_slice], face_alpha = split_alpha(master_alpha[face_slice], face_cut)

    parts = [region_part("Body_Fixed", base, master_alpha),
             region_part("Hair_R_Outer", base, hair_alphas["R"]),
             region_part("Hair_L_Outer", base, hair_alphas["L"]),
             region_part("Face_Skin", clean, face_alpha, FACE_OFFSET)]
    for side in ("R", "L"):
        parts.append(region_part(f"Brow_{side}", reference, brows[f"brow{side}"], FACE_OFFSET))
    eye_registrations = {}
    for state, index in EYE_STATES.items():
        if index is None:
            texture = reference
        else:
            blink_path = next((V2 / "sources" / "face_candidates" / character).glob(f"{index}_*.png"))
            donor = read_image(blink_path)
            eye_support = np.maximum.reduce(list(eyes.values()))
            texture, eye_registrations[state] = align_donor(
                reference, donor, Image.fromarray(np.uint8(eye_support * 255)))
        for side in ("R", "L"):
            parts.append(region_part(f"Eye_{side}_{state}", texture, eyes[f"eye{side}"], FACE_OFFSET, index is None))

    mouth_registrations = {}
    for state, index in MOUTH_STATES.items():
        if index is None:
            texture = reference
        elif index in ("I", "U"):
            donor = read_image(ROOT / "sources" / f"{character}_mouth_{index}.png")
            texture, mouth_registrations[index] = align_donor(
                reference, donor, Image.fromarray(np.uint8(mouth_support * 255)))
        else:
            texture = frame_index(pose, index)
        parts.append(mouth_ink(f"Mouth_{state}", texture, clean, profile["mouth"], index is None))
    for name, index in (("FX_Blush", "05"), ("FX_Tears", "08")):
        region = next((pose / "layers").glob(f"{index}_*")) / "cheeks.png"
        texture = read_image(region)
        parts.append(region_part(name, texture, np.asarray(texture)[:, :, 3] / 255, FACE_OFFSET, False))

    return base, parts, {"cleanFace": skin_registration, **eye_registrations, **mouth_registrations}


def assemble_frame(parts, eye_r, eye_l, mouth, hair=0, breath=0, profile=None, size=SIZE):
    states = {f"Eye_R_{eye_r}", f"Eye_L_{eye_l}", f"Mouth_{mouth}"}
    stack = []
    for part in parts:
        if part.name.startswith(("Eye_", "Mouth_")):
            if part.name in states:
                stack.append(part)
        elif part.visible:
            if hair and part.name.startswith("Hair_"):
                strength = hair if part.name.startswith("Hair_L_") else -0.72 * hair
                stack.append(sway(part, strength, profile["hairStart"]))
            else:
                stack.append(part)
    image = compose(stack, size)
    if breath:
        rows, cols = np.indices((size[1], size[0]), dtype=np.float32)
        shoulder = np.clip((rows - 316) / 120, 0, 1)
        waist = np.clip((size[1] - rows) / 240, 0, 1)
        movement = breath * shoulder * waist
        image = remap_rgba(image, cols - (cols - size[0] / 2) * movement / 280, rows + movement)
    return image


def save_previews(folder, parts, profile):
    preview_box = (140, 0, 890, SIZE[1])
    frames = []
    sequence = ["Closed", "A", "I", "U", "E", "O", "Closed"]
    for frame in range(72):
        time = frame / 72 * math.tau
        mouth = sequence[min(len(sequence) - 1, frame // 9)]
        blink_r = {19: "Half", 20: "Closed", 21: "Half", 50: "Half", 51: "Closed", 52: "Half"}
        blink_l = {50: "Half", 51: "Closed", 52: "Half"}
        thumbnail = assemble_frame(parts, blink_r.get(frame, "Open"), blink_l.get(frame, "Open"),
                                   mouth, math.sin(time) * profile["hairTravel"],
                                   1.7 * (1 - math.cos(time)), profile)
        frames.append(thumbnail.crop(preview_box).resize((375, 440), Image.Resampling.LANCZOS))
    frames[0].save(folder / "motion-preview.webp", save_all=True, append_images=frames[1:],
                   duration=55, loop=0, quality=85, method=4)
    neutral = assemble_frame(parts, "Open", "Open", "Closed")
    neutral.save(folder / "neutral-preview.png")
    return neutral


def build(character, profile):
    folder = ROOT / character
    textures = folder / "textures"
    textures.mkdir(parents=True, exist_ok=True)
    base, parts, registration = build_parts(character, profile)
    manifest = []
    for order, part in enumerate(parts):
        path = textures / f"{part.name}.png"
        part.image.save(path)
        manifest.append({"name": part.name, "png": path.relative_to(folder).as_posix(),
                         "position": list(part.origin), "size": list(part.image.size),
                         "drawOrder": order, "defaultVisible": part.visible})
    psd = save_psd(parts, folder, character)
    neutral = save_previews(folder, parts, profile)
    original = np.asarray(base, dtype=np.int16)
    output = np.asarray(neutral, dtype=np.int16)
    rgb_change = np.max(np.abs(output[:, :, :3] - original[:, :, :3]), axis=2)
    opaque = original[:, :, 3] > 225
    alpha_change = np.max(np.abs(output[:, :, 3] - original[:, :, 3]))
    isolation_checks = {}
    for eyes_mouth, prefix in (( ("Closed", "Open", "Closed"), "Eye_R_"),
                              ( ("Open", "Closed", "Closed"), "Eye_L_"),
                              ( ("Open", "Open", "A"), "Mouth_")):
        alternate = np.asarray(assemble_frame(parts, *eyes_mouth))
        allowed = np.zeros((SIZE[1], SIZE[0]), dtype=bool)
        for part in parts:
            if part.name.startswith(prefix):
                left, top = part.origin
                allowed[top:top+part.image.height, left:left+part.image.width] |= np.asarray(part.image)[:, :, 3] > 0
        changed = np.any(alternate != output, axis=2)
        assert np.any(changed) and not np.any(changed & ~allowed), prefix
        isolation_checks[prefix.rstrip("_")] = {"editedPixels": int(changed.sum()), "outsidePixels": 0}
    with Image.open(folder / "motion-preview.webp") as animation:
        frames = animation.n_frames
        assert frames >= 60
    assert alpha_change <= 4 and np.mean(rgb_change[opaque] > 10) < 0.002
    assert all(item["applied"] for item in registration.values()), registration
    parameters = {
        "ParamEyeROpen": {"range": [0, 1], "default": 1, "keys": [0, 0.5, 1],
                         "textures": ["Eye_R_Closed", "Eye_R_Half", "Eye_R_Open"]},
        "ParamEyeLOpen": {"range": [0, 1], "default": 1, "keys": [0, 0.5, 1],
                         "textures": ["Eye_L_Closed", "Eye_L_Half", "Eye_L_Open"]},
        "ParamMouthOpenY": {"range": [0, 1], "default": 0, "keys": [0, 0.35, 1],
                           "textures": ["Mouth_Closed", "Mouth_O", "Mouth_A"]},
        "ParamMouthForm": {"range": [-1, 1], "default": 0, "textures": ["Mouth_I", "Mouth_U", "Mouth_E"]},
        "ParamBrowLY": {"range": [-1, 1], "default": 0, "textures": ["Brow_L"]},
        "ParamBrowRY": {"range": [-1, 1], "default": 0, "textures": ["Brow_R"]},
        "ParamHairSide": {"range": [-1, 1], "default": 0, "textures": ["Hair_L_Outer", "Hair_R_Outer"],
                          "previewMaxPixels": profile["hairTravel"], "rootFixedAboveY": profile["hairStart"]},
        "ParamBreath": {"range": [0, 1], "default": 0, "deform": ["Body_Fixed"],
                        "previewShoulderMaxPixels": 3.4},
    }
    write_json(folder / "layers.json", {"character": character, "name": profile["name"],
                                       "sourcePose": f"../../v2_统一规范/native_1024x1536/{profile['name']}/bodies/P01_daily.png",
                                       "canvas": list(SIZE), "color": "sRGB, 8-bit RGBA",
                                       "psd": psd, "parts": manifest, "suggestedParameters": parameters})
    report = {"character": character, "layers": len(parts), "frames": frames,
              "maxNeutralAlphaError": int(alpha_change),
              "opaqueNeutralPixelsChangedOver10": round(float(np.mean(rgb_change[opaque] > 10)), 6),
              "isolatedMotion": isolation_checks, "imagegenRegistration": registration}
    print(json.dumps(report, ensure_ascii=True), flush=True)
    return report


if __name__ == "__main__":
    write_json(ROOT / "verification.json", [build(cid, profile) for cid, profile in LAYOUT["characters"].items()])
