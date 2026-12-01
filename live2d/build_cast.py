"""Separate gallery artwork into PSD and PNG textures.

Raster face changes come from the supplied ImageGen source atlas and clean plate.
The original fullbody.png supplies the pose, colors and silhouette throughout.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
PREVIOUS = REPO / "assets" / "1122_galgame女主_配色变体" / "live2d"
sys.path.insert(0, str(PREVIOUS))
from build_parts import (align_donor, assemble_frame, blend_skin, compose, ellipse_mask,
                         mouth_ink, polygon_mask, read_image, region_part, save_psd, split_alpha, write_json)

LAYOUT = json.loads((ROOT / "cast-layout.json").read_text(encoding="utf-8"))
SIZE = tuple(LAYOUT["canvas"])
FACE = tuple(LAYOUT["faceBox"])
FACE_ORIGIN = FACE[:2]
FACE_SIZE = (FACE[2] - FACE[0], FACE[3] - FACE[1])
CELLS = ("Closed", "I", "A", "U", "E", "O")


def alpha_matte(original, mask):
    """Apply the checked silhouette mask without redrawing the subject."""
    rgb = np.asarray(original.convert("RGB"), dtype=np.float32)
    raw_alpha = np.asarray(mask.convert("L"), dtype=np.float32)
    alpha = np.clip((raw_alpha - 8) / (248 - 8), 0, 1)
    # Remove the original neutral background color from translucent edges.
    background = np.median(np.concatenate([rgb[:, :48], rgb[:, -48:]], axis=1), axis=1)
    a = alpha[:, :, None]
    edge_colors = np.divide(rgb - background[:, None, :] * (1 - a), np.maximum(a, 0.05))
    rgba = np.dstack((np.clip(np.rint(edge_colors), 0, 255), np.rint(alpha * 255))).astype(np.uint8)
    rgba[rgba[:, :, 3] == 0, :3] = 0
    return Image.fromarray(rgba)


def region(center, template, feather):
    cx, cy = center
    return polygon_mask(FACE_SIZE, [(cx + x, cy + y) for x, y in template], feather)


def facial_regions(profile):
    eye_template = [(-35, -8), (-27, -17), (-10, -22), (13, -21), (30, -14), (35, -2),
                    (30, 15), (18, 21), (-4, 24), (-27, 19), (-36, 7)]
    brow_template = [(-33, -23), (-29, -34), (-12, -42), (13, -41), (30, -34),
                     (31, -23), (19, -19), (-13, -20), (-29, -17)]
    eye = {side: region(profile["eye" + side], eye_template, 5) for side in ("R", "L")}
    brow = {side: region(profile["eye" + side], brow_template, 5) for side in ("R", "L")}
    mouth = ellipse_mask(profile["mouth"], profile.get("mouthRadius", (37, 25)), 6, FACE_SIZE)
    return eye, brow, mouth


def align(reference, donor, erase, name):
    aligned, registration = align_donor(reference, donor, Image.fromarray(np.uint8(erase * 255)))
    if not registration["applied"]:
        raise ValueError(f"{name}: image registration could not be verified")
    return aligned, registration


def atlas_frames(path):
    atlas = read_image(path)
    if not math.isclose(atlas.width / atlas.height, 1.5, abs_tol=0.015):
        raise ValueError(f"Expected a 3 x 2 atlas, got {atlas.size}")
    for i, name in enumerate(CELLS):
        column, row = i % 3, i // 3
        yield name, atlas.crop((round(atlas.width * column / 3), round(atlas.height * row / 2),
                                round(atlas.width * (column + 1) / 3), round(atlas.height * (row + 1) / 2)))


def face_patch(reference, variant, mask):
    """Match the donor's local skin tone while keeping its painted features."""
    original = np.asarray(reference, dtype=np.float32)
    patch = np.asarray(variant, dtype=np.float32).copy()
    outside = cv2.dilate((mask > 0).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    ring = outside & (mask <= 0)
    offset = np.clip(np.median((original[:, :, :3] - patch[:, :, :3])[ring], axis=0), -9, 9)
    patch[:, :, :3] = np.clip(patch[:, :, :3] + offset, 0, 255)
    return Image.fromarray(np.uint8(patch))


def build_parts(profile, base, reference, source):
    eyes, brows, mouth_mask = facial_regions(profile)
    erase = np.maximum.reduce([*eyes.values(), *brows.values(), mouth_mask])
    clean, registration = align(reference, read_image(source / "face_clean.png"), erase, "clean plate")
    skin = blend_skin(reference, clean, erase)
    aligned = {}
    transforms = {"clean": registration}
    for name, tile in atlas_frames(source / "expression_atlas.png"):
        aligned[name], transforms[name] = align(reference, tile, erase, f"atlas:{name}")

    # Put the face reconstruction above the body while leaving the jaw and
    # individual hair inflection points on the stable master where possible.
    face_hull = cv2.dilate((erase > 0).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    face_hull = cv2.GaussianBlur(face_hull.astype(np.float32), (11, 11), 2.2)
    face_hull = np.maximum(erase, np.clip(face_hull, 0, 1))
    body_alpha = np.asarray(base, dtype=np.float32)[:, :, 3] / 255
    hair_parts = []
    for side in ("R", "L"):
        if side in profile:
            matte = polygon_mask(SIZE, profile[side], 25)
            body_alpha, hair_alpha = split_alpha(body_alpha, matte)
            hair_parts.append(region_part(f"Hair_{side}_Outer", base, hair_alpha))
    position = np.s_[FACE[1]:FACE[3], FACE[0]:FACE[2]]
    body_alpha[position], face_alpha = split_alpha(body_alpha[position], face_hull)
    parts = [region_part("Body_Fixed", base, body_alpha), *hair_parts,
             region_part("Face_Skin", skin, face_alpha, FACE_ORIGIN)]
    for side in ("R", "L"):
        parts.append(region_part(f"Brow_{side}", reference, brows[side], FACE_ORIGIN))
        parts.append(region_part(f"Eye_{side}_Open", reference, eyes[side], FACE_ORIGIN))
        for name, tile in (("Half", "I"), ("Closed", "Closed")):
            patch = face_patch(reference, aligned[tile], eyes[side])
            parts.append(region_part(f"Eye_{side}_{name}", patch, eyes[side], FACE_ORIGIN, False))
    # Keep the gallery's expression visible by default, even if it is open.
    parts.append(region_part("Mouth_Original", reference, mouth_mask, FACE_ORIGIN))
    for name in CELLS:
        patch = face_patch(reference, aligned[name], mouth_mask)
        part = mouth_ink(f"Mouth_{name}", patch, skin, profile["mouth"], offset=FACE_ORIGIN)
        parts.append(part)
    return parts, transforms


def apply_state(parts, profile, right, left, mouth, movement=0, breath=0):
    return assemble_frame(parts, right, left, mouth, movement, breath,
                          {"hairStart": profile["hairAnchor"]}, SIZE)


def isolation_checks(parts, profile, neutral):
    reference = np.asarray(neutral)
    result = {}
    for states, prefix in [(("Closed", "Open", "Original"), "Eye_R_"),
                           (("Open", "Closed", "Original"), "Eye_L_"),
                           (("Open", "Open", "Closed"), "Mouth_")]:
        allowed = np.zeros((SIZE[1], SIZE[0]), dtype=bool)
        for part in parts:
            if part.name.startswith(prefix):
                x, y = part.origin
                width, height = part.image.size
                allowed[y:y + height, x:x + width] |= np.asarray(part.image)[:, :, 3] > 0
        updated = np.asarray(apply_state(parts, profile, *states))
        difference = np.any(updated != reference, axis=2)
        if not difference.any() or (difference & ~allowed).any():
            raise AssertionError(f"Failed independent region check: {profile['id']} {prefix}")
        result[prefix.rstrip("_")] = {"changedPixels": int(difference.sum()), "outsidePixels": 0}
    return result


def motion_preview(folder, parts, profile):
    mouth_sequence = ("Original", "Closed", "A", "I", "U", "E", "O", "Closed")
    frames = []
    right_blink = {18: "Half", 19: "Closed", 20: "Half", 52: "Half", 53: "Closed", 54: "Half"}
    left_blink = {52: "Half", 53: "Closed", 54: "Half"}
    preview_box = (174, 0, 850, 760)
    for i in range(72):
        phase = math.tau * i / 72
        frame = apply_state(parts, profile, right_blink.get(i, "Open"), left_blink.get(i, "Open"),
                            mouth_sequence[i // 9], profile["hairTravel"] * math.sin(phase),
                            1.35 * (1 - math.cos(phase)))
        frames.append(frame.crop(preview_box).resize((384, 432), Image.Resampling.LANCZOS))
    path = folder / "motion-preview.webp"
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=56, loop=0, quality=85, method=4)
    with Image.open(path) as loaded:
        return loaded.n_frames


def build(profile):
    sprite_dir = REPO / profile["lane"] / profile["id"]
    folder = sprite_dir / "live2d"
    source = folder / "sources"
    original = read_image(sprite_dir / "fullbody.png")
    reference = original.crop(FACE)
    mask = read_image(source / "silhouette_alpha.png").convert("L")
    base = alpha_matte(original, mask).crop((0, 0, *SIZE))
    parts, transformations = build_parts(profile, base, reference, source)
    neutral = compose([part for part in parts if part.visible], SIZE)
    checks = isolation_checks(parts, profile, neutral)
    delta = np.abs(np.asarray(base, dtype=np.int16) - np.asarray(neutral, dtype=np.int16))
    opaque = np.asarray(base)[:, :, 3] >= 245
    changed_opaque = float((delta[:, :, :3].max(axis=2)[opaque] > 12).mean())
    assert changed_opaque < 0.004, changed_opaque
    assert delta[:, :, 3].max() <= 5, int(delta[:, :, 3].max())

    textures = folder / "textures"
    textures.mkdir(parents=True, exist_ok=True)
    listings = []
    for z, part in enumerate(parts):
        file = textures / f"{part.name}.png"
        part.image.save(file)
        listings.append({"name": part.name, "png": file.relative_to(folder).as_posix(),
                         "position": list(part.origin), "size": list(part.image.size),
                         "drawOrder": z, "defaultVisible": part.visible})
    psd = save_psd(parts, folder, profile["id"], SIZE)
    neutral.save(folder / "neutral-preview.png")
    frame_count = motion_preview(folder, parts, profile)
    assert frame_count == 72

    parameters = {
        "ParamEyeROpen": {"keys": [0, 0.5, 1], "textures": ["Eye_R_Closed", "Eye_R_Half", "Eye_R_Open"]},
        "ParamEyeLOpen": {"keys": [0, 0.5, 1], "textures": ["Eye_L_Closed", "Eye_L_Half", "Eye_L_Open"]},
        "ParamMouthOpenY": {"keys": [0, 0.35, 1], "textures": ["Mouth_Closed", "Mouth_O", "Mouth_A"]},
        "ParamMouthForm": {"range": [-1, 1], "extraMouthTextures": ["Mouth_I", "Mouth_U", "Mouth_E"]},
        "ParamHairSide": {"textures": [p.name for p in parts if p.name.startswith("Hair_")],
                          "previewMaxPixels": profile["hairTravel"], "rootFixedAboveY": profile["hairAnchor"]},
        "ParamBreath": {"deform": ["Body_Fixed"], "range": [0, 1]},
    }
    write_json(folder / "layers.json", {"name": profile["name"], "sourcePose": "../fullbody.png",
                                       "canvas": list(SIZE), "color": "sRGB 8-bit",
                                       "psd": psd, "parts": listings, "suggestedParameters": parameters})
    report = {"character": profile["id"], "layers": len(parts), "previewFrames": frame_count,
              "isolatedMotion": checks, "neutralMaxAlphaChange": int(delta[:, :, 3].max()),
              "opaqueNeutralPixelsChangedOver12": round(changed_opaque, 6), "registration": transformations}
    write_json(folder / "verification.json", report)
    print(json.dumps({"character": profile["id"], "layers": len(parts),
                      "frames": frame_count, "neutralDifference": round(changed_opaque, 6)}, ensure_ascii=True),
          flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("characters", nargs="*", help="Optional character IDs")
    chosen = cli.parse_args().characters
    profiles = LAYOUT["characters"]
    unknown = set(chosen) - {profile["id"] for profile in profiles}
    if unknown:
        cli.error(f"Unknown characters: {', '.join(sorted(unknown))}")
    for profile in profiles:
        if not chosen or profile["id"] in chosen:
            build(profile)
