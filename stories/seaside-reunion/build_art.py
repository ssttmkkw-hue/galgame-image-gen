"""Package the ImageGen backgrounds, CG and aligned expression sprites."""
import json
from pathlib import Path
import sys

import cv2
import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO / "live2d"))
from build_cast import align, alpha_matte, face_patch, polygon_mask, read_image

ART = ROOT / "art"
SOURCES = ROOT / "sources"
SCENE_SIZE = (1664, 936)
FACE = (320, 0, 704, 384)
FACE_SIZE = (384, 384)
CHARACTERS = {
    "hiiro": {
        "path": "cast-v3/amamiya-hiiro",
        "states": ("surprise", "shy", "relief"),
        "face_mask": [(146, 163), (175, 139), (211, 134), (239, 113), (267, 121),
                      (279, 153), (274, 190), (265, 215), (252, 239), (228, 251),
                      (195, 241), (165, 224), (148, 207), (142, 182)],
    },
    "rinka": {
        "path": "cast-v3/kuroba-rinka",
        "states": ("serious", "moved", "warm"),
        "face_mask": [(146, 150), (172, 130), (203, 122), (237, 109), (262, 116),
                      (275, 136), (273, 171), (268, 192), (258, 217), (238, 239),
                      (213, 232), (186, 221), (164, 207), (150, 188), (143, 167)],
    },
    "suiha": {
        "path": "cast-v3/kazami-suiha",
        "states": ("listen", "surprise", "smile"),
        "face_mask": [(121, 148), (149, 128), (179, 123), (209, 111), (237, 115),
                      (254, 135), (249, 173), (242, 199), (229, 221), (206, 236),
                      (179, 230), (155, 216), (137, 197), (124, 175)],
    },
}


def atlas_tile(atlas, index):
    column, row = index % 2, index // 2
    half_width, half_height = atlas.width // 2, atlas.height // 2
    return atlas.crop((half_width * column, half_height * row,
                       half_width * (column + 1), half_height * (row + 1)))


def build_sprite_set(actor, profile):
    source = REPO / profile["path"]
    original = read_image(source / "fullbody.png")
    matte = read_image(source / "live2d" / "sources" / "silhouette_alpha.png").convert("L")
    base_image = alpha_matte(original, matte)
    base = np.asarray(base_image)
    reference = original.crop(FACE)
    mask = polygon_mask(FACE_SIZE, profile["face_mask"], 8)
    atlas = read_image(SOURCES / f"{actor}-atlas.png")
    if atlas.width != atlas.height or atlas.width % 2:
        raise ValueError(f"Not a square 2 by 2 atlas: {atlas.size}")
    out = ART / "sprites" / actor
    out.mkdir(parents=True, exist_ok=True)
    base_image.save(out / "base.webp", lossless=True)
    reports = []
    for index, name in enumerate(profile["states"], 1):
        candidate, registration = align(reference, atlas_tile(atlas, index), mask, f"{actor}:{name}")
        matched = np.asarray(face_patch(reference, candidate, mask))
        x1, y1, x2, y2 = FACE
        output = base.copy()
        area = mask[:, :, None]
        source_rgb = base[y1:y2, x1:x2, :3]
        output[y1:y2, x1:x2, :3] = np.rint(source_rgb * (1 - area) + matched[:, :, :3] * area)
        differ = np.any(output != base, axis=2)
        allowed = np.zeros(differ.shape, bool)
        allowed[y1:y2, x1:x2] = mask > 0
        assert differ.sum() > 250
        assert not (differ & ~allowed).any()
        assert np.array_equal(output[:, :, 3], base[:, :, 3])
        path = out / f"{name}.webp"
        Image.fromarray(output).save(path, lossless=True, method=5)
        persisted = np.asarray(read_image(path))
        # WebP may normalize RGB values under fully transparent pixels.
        assert np.array_equal(persisted[base[:, :, 3] > 0], output[base[:, :, 3] > 0])
        assert np.array_equal(persisted[:, :, 3], base[:, :, 3])
        reports.append({"actor": actor, "expression": name, "changedPixels": int(differ.sum()),
                        "outsideFaceChangedPixels": 0, "alphaChangedPixels": 0,
                        "registration": registration})
    return reports


def scenery_image(stem):
    original = read_image(SOURCES / f"{stem}.png").convert("RGB")
    return ImageOps.fit(original, SCENE_SIZE, Image.Resampling.LANCZOS)


def scene_registration(day, dusk):
    """Measure whether the dusk edit still aligns with the station layout."""
    clahe = cv2.createCLAHE(clipLimit=2, tileGridSize=(12, 12))
    detector = cv2.SIFT_create(nfeatures=4800)
    points, descriptions = [], []
    for image in (day, dusk):
        gray = clahe.apply(cv2.cvtColor(np.asarray(image), cv2.COLOR_RGB2GRAY))
        mask = np.ones(gray.shape, np.uint8) * 255
        # Exclude shifting clouds and sea glints from the geometry measurement.
        mask[60:430, 440:1290] = 0
        keypoints, features = detector.detectAndCompute(gray, mask)
        points.append(keypoints)
        descriptions.append(features)
    pairs = cv2.BFMatcher().knnMatch(descriptions[1], descriptions[0], k=2)
    good = [p[0] for p in pairs if len(p) == 2 and p[0].distance < .72 * p[1].distance]
    src = np.float32([points[1][m.queryIdx].pt for m in good])
    target = np.float32([points[0][m.trainIdx].pt for m in good])
    matrix, inliers = cv2.estimateAffinePartial2D(src, target, method=cv2.RANSAC, ransacReprojThreshold=3)
    if matrix is None or inliers is None or int(inliers.sum()) < 60:
        raise ValueError("Day and dusk layout could not be verified")
    stable = inliers.ravel().astype(bool)
    displacement = np.linalg.norm(src[stable] - target[stable], axis=1)
    result = {
        "matchingLandmarks": int(inliers.sum()),
        "medianDisplacementPixels": round(float(np.median(displacement)), 3),
        "translationPixels": [round(float(value), 3) for value in matrix[:, 2]],
    }
    if result["medianDisplacementPixels"] > 3:
        raise ValueError(f"Station structures drift between day and dusk: {result}")
    return result


if __name__ == "__main__":
    ART.mkdir(exist_ok=True)
    day, dusk = scenery_image("station-day"), scenery_image("station-dusk")
    registration = scene_registration(day, dusk)
    additional_scenes = ("reunion-cg", "boardwalk", "waiting-room", "coast-cg", "waiting-cg")
    scenes = [("station-day", day), ("station-dusk", dusk)]
    scenes.extend((stem, scenery_image(stem)) for stem in additional_scenes)
    for stem, image in scenes:
        image.save(ART / f"{stem}.webp", quality=95, method=6)
    sprites = [report for actor, profile in CHARACTERS.items() for report in build_sprite_set(actor, profile)]
    output = {"sceneryCanvas": list(SCENE_SIZE), "stationAlignment": registration,
              "spriteCanvas": [1024, 1536], "expressions": sprites}
    (ROOT / "verification.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"station": registration, "expressions": len(sprites)}))
