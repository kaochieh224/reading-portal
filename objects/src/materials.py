"""Aged finishes shared by all props. Values are sRGB swatches and PBR multipliers."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Finish:
    color: str
    metallic: float
    roughness: float
    albedo: str = ""
    normal: str = ""
    relief: float = 1.0
    pitch: float = 0.0  # mm per tile, zero for custom charts
    response: str = ""  # G roughness, B metallic

    @property
    def textured(self):
        return bool(self.albedo or self.normal or self.response)

    @property
    def linear(self):
        def channel(v):
            return v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
        return [round(channel(int(self.color[i:i+2], 16)/255), 7)
                for i in (0, 2, 4)] + [1.0]


def surface(stem, pitch, relief, color="FFFFFF", metal=0, roughness=1):
    return Finish(color, metal, roughness, stem, stem+"-n" if relief else "", relief,
                  pitch, stem+"-mr")


# Deeper tints are used for interiors and folded returns. Contact shadows belong
# to the renderer. Stage of wear and procedural mask strengths live in config.
FINISHES = {
    "Clay.Bisque": surface("terracotta", 37, .7),
    "Clay.Chip": surface("terracotta", 7, 1.25, "D5E7EC"),
    "Clay.Fracture": surface("terracotta", 4, 1.35, "C8C4B9"),
    "Clay.Foot": surface("damp-clay", 56, .8),
    "Glaze.Pine": surface("craquele", 61, .67),
    "Glaze.Spruce": surface("craquele", 61, .72, "BECACB"),
    "Earth.Loam": surface("loam", 34, .9),
    "Earth.Bark": surface("terracotta", 5, .91, "ACBFA6"),
    "Earth.Pumice": surface("terracotta", 4, 1.15, "FFF8DD"),
    "Flora.Stalk": Finish("556232", 0, .68),
    "Flora.Thorn": Finish("764432", 0, .63),
    "Flora.Leaf": surface("pinnate", 32, .56),
    "Flora.Vein": Finish("7C884A", 0, .59),
    "Flora.Sepal": Finish("4B602D", 0, .61),
    "Flora.Carmine": surface("velvet", 31, .40),
    "Flora.Cut": Finish("6A2321", 0, .83),
    "Flora.Margin": Finish("875333", 0, .82),
    "Paper.Aged": surface("washi", 79, .25),
    "Paper.Tide": Finish("FFFFFF", 0, 1, "washi-stained", "washi-n", .25, 79, "washi-mr"),
    "Paper.Return": surface("washi", 79, .25, "D0CABA"),
    "Paper.Ivory": Finish("FFFFFF", 0, 1, "kozo", "washi-n", .26, 67, "washi-mr"),
    "Paper.Cut": Finish("D8C9A5", 0, .87),
    "Paper.Fuzz": Finish("E7DABA", 0, .94),
    "Metal.Satin": surface("nickel", 48, .37, metal=.88),
    "Metal.Chrome": Finish("C9C3B8", .94, .257),
    "Metal.Gunmetal": Finish("5E5850", .82, .45),
    "Metal.BlackOxide": Finish("313234", .74, .42),
    "Metal.Brass": Finish("FFFFFF", .94, 1, "brass", "nickel-n", .52, 27, "nickel-mr"),
    "Metal.Scale": surface("scale", 0, .38, metal=.6),
    "Metal.Knurl": surface("crosshatch", 0, .79, metal=.48),
    "Rubber.Pebble": surface("grain", 31, .84),
    "Rubber.Backing": surface("terracotta", 12, .82, "9B987E"),
    "Rubber.Charcoal": Finish("2C2926", 0, .69),
    "Enamel.Carbon": Finish("1A1A1D", .17, .42),
    "Enamel.Ivory": Finish("CAB896", .08, .51),
    "Enamel.Vermilion": Finish("AD3824", .09, .45),
    "Residue.Dust": Finish("826D50", 0, .9),
    "Optics.Blue": Finish("1E3246", .58, .118),
    "Optics.Iris": Finish("0F1720", .31, .126),
    "Optics.Violet": Finish("493D64", .74, .168),
    "Optics.Cyan": Finish("367479", .59, .19),
}

# Shared workshop stock. Colours modulate the same periodic base, normal and
# roughness maps. The finish name is the batching key, never an asset ID.
for family, tile, pitch, relief, metal, rough, swatches in (
    ("Timber", "timber", 173, .69, 0, 1, {
        "Ash": "EAD8BB", "Oak": "C69B71", "Walnut": "855239", "Ebony": "483B35",
        "Oiled": "AE684B", "Red": "9A4538", "Drift": "968E81"}),
    ("Paint", "lacquer", 93, .52, .58, 1, {
        "Ivory": "DACDB2", "Coal": "36373B", "Oxide": "8E3224", "Ochre": "D39632",
        "Forest": "325248", "Sea": "36706F", "Navy": "304960", "Sage": "717762",
        "Burgundy": "682534", "Slate": "70757C", "Peach": "BA795D", "Wine": "694D64"}),
    ("Steel", "steel", 86, .6, .89, 1, {
        "Cast": "8D8E8B", "Worn": "EBEAE2", "Blue": "626A73", "Rust": "B3764B"}),
    ("Cloth", "twill", 48, .81, 0, 1, {
        "Linen": "DDD0B7", "Canvas": "A5875F", "Indigo": "42556F", "Khaki": "6A6C49",
        "Wine": "892F35", "Flax": "CF9846", "Coal": "3A393B", "Teal": "376F6F",
        "Rose": "CE978F", "Violet": "72516C"}),
    ("Hide", "hide", 73, .66, 0, 1, {
        "Saddle": "E3C9AF", "Tobacco": "886959", "Black": "49566B", "Oxblood": "BD645F"}),
    ("China", "slip", 67, .41, 0, .94, {
        "Bone": "EFECE5", "Jade": "7CACA3", "Cobalt": "384F77", "Ink": "353537",
        "Ochre": "CE8946", "Coral": "B94437"}),
    ("Paper", "washi", 101, .28, 0, 1, {
        "Kraft": "C8A475", "Teal": "438186", "Carbon": "3D3C3C", "Ruby": "A24338",
        "Saffron": "E8B552"}),
    ("Organic", "slip", 48, .68, 0, 1.9, {
        "Pale": "E8C89A", "Gold": "EA983A", "Green": "758B41", "Rouge": "CA4735",
        "Brown": "865035", "Blush": "E38A73", "Violet": "533855"}),
):
    for label, rgb in swatches.items():
        FINISHES[family+"."+label] = surface(tile, pitch, relief, rgb, metal, min(rough, 1))

FINISHES.update({
    "Glass.Bottle": Finish("20473D", .24, .138, "lacquer", "lacquer-n", .12, 68, "slip-mr"),
    "Glass.Milk": Finish("D3D4BB", .135, .58, "slip", "slip-n", .09, 50, "slip-mr"),
    "Glass.Amber": Finish("7F421A", .24, .54, "lacquer", "lacquer-n", .16, 58, "slip-mr"),
    "Glass.Smoke": Finish("3F505A", .31, .54, "lacquer", "lacquer-n", .095, 72, "slip-mr"),
    "Glass.Mirror": Finish("ABB7BA", .93, .31, "lacquer", "lacquer-n", .08, 93, "slip-mr"),
    "Stone.Basalt": surface("damp-clay", 90, .79, "96ABBF"),
    "Stone.Lime": surface("washi", 153, 1.15, "BBBDBA"),
    "Metal.Copper": Finish("DB8F68", .92, 1, "nickel", "nickel-n", .54, 37, "nickel-mr"),
    "Light.Phosphor": Finish("79C8A4", .19, .31),
    "Light.Amber": Finish("F5B15A", .1, .29),
})

FINISHES["Print.Stencil"] = surface("stencil", 0, .41, metal=.46)
