"""Pilot contract. Dimensions and camera framing use mm. GLB and manifest use m."""
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT.parent / "site" / "data.json"
MANIFEST = ROOT / "objects.json"
MODELS = ROOT
TEXTURES = ROOT / "textures"
QA = ROOT / "qa"
WORK = ROOT / ".work"
PILOT = QA / "pilot.png"
NEUTRAL = QA / "neutral.jpg"
ORIGINAL = QA / "rose-original"
DRAFT = WORK / "draft"
DETAILS = QA / "details.jpg"
COMPARISON = QA / "comparison.jpg"
LOD_PLATE = QA / "lod.jpg"
REVISION = QA / "revision.jpg"
WEAR_PLATE = QA / "wear.jpg"
REVIEW = QA / "review.json"
MM = 0.001
LODS = ("LOD0", "LOD1", "LOD2")
SCENES = ("Near", "Medium", "Far")
TRI_LIMIT = (15000, 3000, 400)
BYTE_TARGET = 600_000
IMAGE_LIMIT = 1_000_000
# Source noise is evaluated at a fixed resolution before resampling for the GPU.
MAP_SIZE = {"default": (256, 256), "wick": (64, 256), "stencil": (512, 512), "craquele": (1024, 256),
            "washi": (512, 512), "washi-stained": (512, 512), "kozo": (512, 512),
            "crosshatch": (1024, 64), "scale": (2048, 128)}
MAP_SIZE.update({key: (512, 512) for key in (
    "lacquer", "hide", "steel", "bakelite", "silt", "lathe", "dial", "pullup", "nap", "mesh", "bristle", "salame", "stripart", "wallpaper", "nacre", "instant", "flannel", "roast", "opal", "press", "bark", "crystals", "rice", "felt", "orchid", "peel", "aggregate", "rubber", "oxide",
    "inkfoot", "swell-n", "backwash")})
MAP_SIZE.update({key: (1024, 1024) for key in ("inkwash", "rotor")})
BYTE_TOTAL = 250_000_000
PACK_DIRECTIONS = True  # KHR_mesh_quantization, normal + tangent only; positions stay float32
POSITION_EPS_M = 0.000002
CONTACT_EPS_MM = 0.012
LOD_SIZE_TOLERANCE = .05
THREADS = 4
SAMPLES = 40
RESOLUTION = 900
CELL = 584
VIEWS = ("front", "side", "back", "bottom", "three_quarter", "detail")
LABELS = ("正面", "右側", "背面", "底部", "四分之三", "近距離")

# Reusable art direction for props stored in a dry, dimly lit environment.
# These are physical wear controls, not ambient shadows baked into pigment.
WEAR = dict(seed=7439, glaze_crazing=.78, salt_bloom=.77, moss=.61,
            petal_dehydration=.81, leaf_scorch=.78, lacquer_loss=.72,
            print_loss=.44, dust=.55, paper_oxidation=.82, tide_mark=.84)
# Ambient strength, camera background (linear), key / strip / rim / fill.
STUDIOS = {
    "night": (.21, (.081, .087, .098), (42., 7., 14., 3.8)),
    "neutral": (.44, (.29, .29, .29), (64., 18., 21., 9.)),
    "original": (.44, (.29, .29, .29), (77., 24., 57., 10.)),
}
LIGHT_CARDS = ((-1.13, 1.53, 1.48, 1.62, 1.37),
               (1.48, .36, .7, .51, 1.87),
               (.62, 1.08, -1.15, .94, .64),
               (-.35, -.65, 1.52, 1.15, .82))


@dataclass(frozen=True)
class Asset:
    id: str
    k: str
    title: str
    object: str
    why: str
    seed: int
    # Uniform scale from the design to the finished object. Keep lenses circular.
    design_mm: float
    size_mm: float
    # Fixed target and horizontal field width for the four orthographic views.
    center: tuple
    fields: tuple
    # (azimuth, elevation, target, horizontal field at focus), perspective
    hero: tuple
    detail: tuple
    confidence: str = "high"

    @property
    def path(self):
        return MODELS / self.id / f"{self.id}.glb"

    @property
    def note(self):
        return self.path.with_name("why.txt")

    @property
    def plate(self):
        return QA / f"{self.id}.jpg"

    @property
    def scale(self):
        return self.size_mm / self.design_mm

    def concept(self):
        return dict(id=self.id, object=self.object, why=self.why,
                    confidence=self.confidence, size_m=[], tris=[], materials=[],
                    seed=self.seed, status="concept")


# Characteristic sizes: flowerpot mouth diameter, camera housing width, wing span.
ROSE = Asset(
    "1a70bb1c", "b", "小王子", "一盆紅玫瑰",
    "小王子替一朵玫瑰澆水、擋風，後來見到滿園的玫瑰，他牽掛的還是那一朵。",
    0x1A70BB1C, 90, 90,
    (0, 117, 0), (277, 277, 277, 195),
    (33, 16, (0, 117, 0), 281), (-22, 46, (7, 206, 6), 98),
)
CAMERA = Asset(
    "1cef70b7", "f", "春光乍現", "底片單眼相機",
    "攝影師反覆放大在公園拍的照片，從模糊的人影中察覺自己可能拍到了一樁命案。",
    0x1CEF70B7, 138, 138,
    (0, 45, 27), (179, 144, 179, 178),
    (33, 23, (0, 44, 18), 188), (-31, 25, (-5, 47, 56), 87),
)
CRANE = Asset(
    "b2bf5710", "d", "Between The Folds", "展翅的紙鶴",
    "紙鶴的長頸、尖喙和雙翼都摺自同一張紙，片中的藝術家和數學家也用摺痕把平面變成立體。",
    0xB2BF5710, 174, 174,
    (0, 38, 0), (198, 209, 198, 211),
    (-38, 21, (0, 34, 0), 211), (-26, 13, (-40, 49, 0), 94),
)
ASSETS = (ROSE, CAMERA, CRANE)

# Additional construction details; these never move the six inspection cameras.
MACROS = {
    ROSE.id: (32, 18, (21, 53, 34), 54),
    CAMERA.id: (42, 8, (50, 18, 21), 39),
    CRANE.id: (-30, 11, (-6, 21, 6), 59),
}
