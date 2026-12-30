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
        "Ash": "C2B9AC", "Oak": "A79380", "Walnut": "72594B", "Ebony": "4C4946",
        "Oiled": "896558", "Red": "80514C", "Drift": "A49D95"}),
    ("Paint", "lacquer", 175, .77, .86, 1, {
        "Ivory": "B4AF9F", "Coal": "383838", "Oxide": "783930", "Ochre": "A9854D",
        "Forest": "384640", "Sea": "39504F", "Navy": "354453", "Sage": "646659",
        "Burgundy": "592F35", "Slate": "626468", "Peach": "986E59", "Wine": "5B4C58"}),
    ("Steel", "steel", 148, .62, .89, 1, {
        "Cast": "8D8E8B", "Worn": "EBEAE2", "Blue": "626A73", "Rust": "B3764B"}),
    ("Cloth", "twill", 48, .81, 0, 1, {
        "Linen": "DDD0B7", "Canvas": "A5875F", "Indigo": "42556F", "Khaki": "6A6C49",
        "Wine": "892F35", "Flax": "CF9846", "Coal": "3A393B", "Teal": "376F6F",
        "Rose": "CE978F", "Violet": "72516C"}),
    ("Hide", "hide", 123, .74, 0, 1, {
        "Saddle": "C3AA9A", "Tobacco": "897469", "Black": "51606B", "Oxblood": "975954"}),
    ("China", "slip", 67, .41, 0, .94, {
        "Bone": "EFECE5", "Jade": "7CACA3", "Cobalt": "384F77", "Ink": "353537",
        "Ochre": "CE8946", "Coral": "B94437"}),
    ("Paper", "washi", 101, .28, 0, 1, {
        "Kraft": "C8A475", "Teal": "438186", "Carbon": "3D3C3C", "Ruby": "A24338",
        "Saffron": "E8B552"}),
    ("Organic", "slip", 48, .68, 0, 1, {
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

# Later production uses a cooler range of shop stock than the camera sample.
FINISHES.update({
    "Alloy.Foxed": surface("oxide", 82, .72, metal=.89),
    "Alloy.Patina": surface("steel", 103, .58, "DAAD72", .86),
    "Alloy.Tin": surface("steel", 133, .48, "B3B4AF", .8),
    "Alloy.OldNickel": surface("steel", 91, .54, "D1C7B2", .82),
    "Alloy.Pitted": surface("steel", 146, .84, "786757", .64),
    "Alloy.Tempered": surface("rotor", 312, .48, metal=.91),
    "Alloy.Blackened": surface("steel", 106, .64, "615F5F", .78),
    "Alloy.Bare": Finish("9A9386", .85, .34),
    "Alloy.File": Finish("B4AC9B", .91, .29),
    "Residue.Oil": Finish("3E3329", .27, .32),
    "Oxide.Crust": Finish("724633", .14, .79),
    "Oxide.Wash": Finish("524635", .23, .66),
    "Oxide.Verdigris": Finish("51665A", .12, .84),
    "Rubber.Soot": surface("rubber", 79, .55, "9B9B99", 0),
    "Rubber.Fretted": surface("rubber", 104, .87),
    "Resin.Moulded": surface("bakelite", 125, .46, "BBB4AF", .11),
    "Resin.Polish": surface("bakelite", 72, .31, "D7CEC5", .27, .56),
    "Resin.Smoke": surface("bakelite", 123, .57, "A5AEB5", .14),
    "Regolith.Soot": surface("silt", 189, .96,"968F84"),
    "Regolith.Chalk": surface("silt", 149, .79,"F0F0ED"),
    "Regolith.Casting": surface("silt", 158, .67,"B0AFAB",.74,.69),
    "Timber.Turned": surface("lathe", 72, .43),
    "Timber.Incision": Finish("331F17",0,.81),
    "Timber.Scrape": surface("timber", 104, .65, "D8CBB1"),
    "Paint.Moss": surface("lacquer", 192, .77,"39453B",.66),
    "Paint.Asphalt": surface("lacquer", 151, .69,"55524B",.78),
    "Paint.Garnet": surface("lacquer", 143, .73,"5D2926",.73),
    "Paint.Fog": surface("lacquer", 137, .64,"9C9B92",.55),
    "Paint.Primer": surface("lacquer", 165, .66,"795744",.63),
    "Paint.Petrol": surface("lacquer", 210, .83,"343A40",.76),
    "Paint.Aubergine": surface("lacquer", 148, .65,"49383D",.53),
    "Print.Dial": surface("dial", 140, .31),
    "Print.Inkwash": surface("inkwash", 560, .22),
    "Hide.Pullup": surface("pullup", 155, .81),
    "Hide.Lining": surface("hide", 101, .73,"766451"),
    "Hide.Nap": Finish("FFFFFF",0,1,"nap","pullup-n",.84,133,"pullup-mr"),
    "Hide.Blonde": surface("pullup", 115, .84,"D6C9B8"),
    "Hide.Charred": surface("pullup", 112, .89,"5A5854"),
    "Wax.Thread": Finish("AB9270",.01,.76),
    "Dust.Talc": Finish("A7A399",0,.9),
    "Dust.Seam": Finish("635949",0,.93),
    "Crystal.Optical": Finish("D3E3E2",0,.092),
    "Crystal.Flint": Finish("DFD3B1",0,.126),
})
OPTICAL = {
    name: {
        "KHR_materials_ior":{"ior":index},
        "KHR_materials_transmission":{"transmissionFactor":.96},
        "KHR_materials_volume":{"thicknessFactor":.009, "attenuationDistance":.027,
                                "attenuationColor": tint}
    }
    for name,index,tint in (("Crystal.Optical",1.52,[.5,.81,.84]),("Crystal.Flint",1.62,[.87,.71,.49]))
}

FINISHES.update({
    "Glass.Silvered": Finish("BFC0BD",.95,.21,"","lacquer-n",.04,248,"slip-mr"),
    "Glass.Opal": Finish("D5C6A8",.18,.52,"","slip-n",.065,104,"slip-mr"),
    "Alloy.Boiler": surface("steel",1142,.58,"C1BFBB",.84),
    "Alloy.Hot": surface("steel",615,.84,"776858",.65),
    "Timber.Plank": surface("timber",664,.68,"A8967E"),
    "Timber.Beam": surface("timber",823,.78,"795743"),
    "Timber.Salt": surface("timber",536,.89,"ABA99F"),
    "Timber.Spruce": surface("timber",501,.53,"E6C399",0,.87),
    "Cloth.Wool": surface("twill",165,.94,"807362"),
    "Cloth.Duck": surface("twill",226,.86,"BFAB8C"),
    "Cloth.Olive": surface("twill",176,.87,"51554B"),
    "Cloth.Plum": surface("twill",134,.78,"532B36"),
    "Alloy.Gilt": Finish("D1B479",.84,.88,"oxide","nickel-n",.49,175,"nickel-mr"),
    "Alloy.Leaf": Finish("E1B275",.86,1,"nickel","nickel-n",.49,61,"nickel-mr"),
    "Paint.Carmine": surface("lacquer",487,.78,"772F32",.63),
    "Paint.Green": surface("lacquer",733,.58,"415B52",.61),
    "Paint.Midnight": surface("lacquer",627,.61,"273747",.69),
    "Paint.English": surface("lacquer",622,.74,"816454",.59),
    "Paint.Linseed": surface("lacquer",482,.67,"C2BBA7",.57),
})


FINISHES["Alloy.Woven"] = surface("mesh",35,.78,metal=.8)

FINISHES.update({
    "Stone.Ash":surface("aggregate",612,.95,"D9D8CE"),
    "Stone.Waterline":surface("aggregate",748,.91,"7E775C"),
    "Stone.Tuff":surface("aggregate",397,1.16,"857F79"),
    "Stone.Chalk":surface("aggregate",229,.7,"F8F3E8"),
    "Earth.Alluvium":surface("aggregate",451,1.12,"9C7256"),
    "Earth.Humus":surface("aggregate",394,1.18,"6E5F4F"),
    "Stone.Shale":surface("aggregate",318,1.07,"555861"),
})

for name,swatch,pitch,relief,gloss in (
        ("Russet","C19B6A",118,1.1,1),("RussetEye","886143",77,1,1),
        ("Peach","F1937F",77,.57,.96),("Tomato","D64535",84,.53,.67),
        ("Orange","F89336",73,1.08,.89),("Golden","FEC44D",65,.69,.89),
        ("Green","7F963C",59,.75,.92),("Pale","F5D7A9",88,.64,.81),
        ("Violet","6F4863",69,.42,.69),("Bark","7A5A47",70,1.21,1)):
    FINISHES["Skin."+name]=surface("peel",pitch,relief,swatch,0,gloss)

FINISHES["Stone.Gypsum"]=Finish("CFCDC6",0,1,"slip","aggregate-n",.5,122,"aggregate-mr")

