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
