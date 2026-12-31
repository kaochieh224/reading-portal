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


# Petals carry a pigment gradient in the vertex colours. The vein and grain
# relief comes from the same sheet as the rose.
FINISHES.update({
    "Flora.Cream": Finish("F1DFCA",0,1,"","velvet-n",.44,41,"velvet-mr"),
    "Flora.Throat": Finish("A04262",0,1,"","velvet-n",.51,31,"velvet-mr"),
    "Flora.Fruit": surface("peel",23,.37,"352834",0,.46),
    "Flora.Bast": surface("timber",41,.89,"B7AA80"),
    "Flora.Wilt": surface("pinnate",31,.56,"C2B883"),
    "Pigment.Dry":surface("aggregate",82,.6,"823550",0,.7),
    "Pigment.Print":surface("slip",61,.6,"5A233B",0,.68),
    "Alloy.Pipe":Finish("BEBAB3",.9,.64,"","steel-n",.19,287,"steel-mr"),
    "Alloy.Zinc":surface("steel",258,.68,"B2B4B9",.81),
    "Timber.Birch":surface("timber",326,.64,"DDCDB7"),
    "Timber.Ply":surface("timber",289,.65,"996E54")
})

FINISHES["Flora.Spotted"]=surface("orchid",0,.71)

FINISHES.update({
    "Felt.Tennis": Finish("9FA34D",0,1,"","twill-n",1.14,19,"twill-mr"),
    "Felt.Soil": Finish("847C49",0,1,"","grain-n",.91,24,"grain-mr"),
    "Hide.Raw": surface("peel",69,.78,"E7DCCA"),
    "Hide.RawSeam":surface("peel",53,.76,"B4A18C"),
    "Twine.Crimson":surface("twill",11,.72,"A2322D"),
    "Alloy.Trumpet":surface("steel",146,.44,"DCAF75",.91,.63),
    "Pigment.Green":surface("peel",32,.32,"56683F",0,.76),
    "Timber.Nut":surface("lathe",39,.63,"BFAC8F"),
    "Timber.Husk":surface("aggregate",45,1.04,"A7815F"),
})

FINISHES.update({
    "Cloth.Felted":surface("felt",59,.89,"D9DD75"),
    "Cloth.FeltWorn":surface("felt",78,.82,"B1AF74"),
    "Cloth.Soft":surface("felt",138,.72,"BDB6B0"),
    "Cloth.Fleece":surface("felt",122,.86,"DBCCB9"),
    "Cloth.Fuzz":surface("felt",94,1.08,"545456")
})

FINISHES.update({
    "Skin.Chestnut":surface("peel",37,.48,"A86C42",0,.63),
    "Clay.Iron":surface("aggregate",111,.87,"794C39"),
    "Clay.Unglazed":surface("aggregate",112,.95,"C48E69"),
    "Organic.Rice":surface("peel",75,.74,"E7E0BE",0,.8),
    "Organic.Fried":surface("aggregate",84,1.17,"DF863D",0,.76),
    "Organic.Crust":surface("aggregate",78,1.2,"BA632D",0,.85),
    "Organic.Corn":surface("peel",43,.6,"E9AF44",0,.8),
    "Organic.Seed":surface("peel",51,.6,"F4C98F",0,.83),
    "Organic.Broth":surface("peel",85,.59,"95482C",0,.4),
    "Organic.Aubergine":surface("peel",54,.63,"553847",0,.55),
    "Organic.Courgette":surface("peel",43,.7,"617749",0,.65),
    "Organic.Flesh":surface("peel",44,.53,"C3BC7E",0,.68)
})

FINISHES["Organic.Steamed"]=surface("rice",87,.83)

FINISHES.update({
    "Mineral.Sugar":surface("crystals",15,.96),
    "Mineral.Salt":surface("crystals",38,.75,"EEEAE5"),
    "Mineral.Frost":surface("crystals",126,.8,"CDDBE0"),
    "Glass.Signal": Finish("327953",.17,.36,"","lacquer-n",.075,172,"slip-mr"),
})

# Textiles and the surfaces that sit next to them in the touring cases.
FINISHES.update({
    "Cloth.Pointe":Finish("BC867E",.085,.61,"twill","twill-n",.51,40,"twill-mr"),
    "Cloth.Satin":Finish("E2AFA1",.14,.55,"twill","twill-n",.36,55,"twill-mr"),
    "Cloth.Binding":surface("twill",37,.57,"BF9F87",0,.69),
    "Cloth.Strap":surface("twill",81,.91,"753337"),
    "Cloth.Kapok":surface("felt",47,.74,"D9CCB4"),
    "Cloth.Night":surface("twill",97,.83,"3E4456"),
    "Cloth.Melon":surface("twill",92,.63,"B57D64"),
    "Cloth.Straw":surface("twill",124,.91,"CFB485"),
    "Metal.Dull":surface("steel",243,.58,"BDB6A2",.81,.74),
    "Metal.Stained":surface("oxide",174,.81,"BFB6A3",.77),
    "Metal.Grey":surface("steel",298,.61,"5F6769",.7),
    "Paint.SageMilk":surface("lacquer",195,.74,"96A68D",.53),
    "Paint.Sienna":surface("lacquer",228,.69,"844B33",.59),
    "Paint.Cream":surface("lacquer",284,.66,"CCC2A3",.42),
    "Paint.Havana":surface("lacquer",227,.73,"583F33",.51),
    "Timber.Handle":surface("timber",245,.62,"B6956F"),
    "Timber.Fingerboard":surface("timber",348,.47,"433335"),
    "Timber.Maple":surface("timber",431,.7,"C89E78"),
    "Rubber.Case":surface("grain",122,.71,"716B64"),
})
FINISHES["Cloth.Grille"]=surface("mesh",124,.74,"B6A791",.17,.87)

FINISHES.update({
    "Bark.Oak":surface("bark",758,.94,"BBB5A8"),
    "Bark.Sapling":surface("bark",458,.73,"C4BBA6"),
    "Bark.Twig":surface("bark",117,.64,"CEBCA0")
})

FINISHES["Paper.Press"]=surface("press",0,.47)
FINISHES["Flora.CoarseFibre"]=surface("bark",38,.93,"DDCDA1")
FINISHES["Skin.Grilled"]=surface("peel",91,.64,"C38763",0,.67)
FINISHES["Skin.Caramel"]=surface("peel",88,.69,"A15D36",0,.62)

FINISHES["Mineral.Opal"]=surface("opal",0,.77,"FFFFFF",.53)
FINISHES["Timber.Violin"]=surface("timber",473,.61,"AD926E")
EMITTERS = {"Light.NeonRose":[.78,.088,.051],"Light.NeonMilk":[.46,.41,.28]}
FINISHES["Light.NeonRose"]=Finish("B64637",.04,.28)
FINISHES["Light.NeonMilk"]=Finish("CFBD95",.06,.31)
FINISHES["Hide.Porter"]=surface("hide",238,.77,"8E7159")

FINISHES["Organic.Roast"]=surface("roast",137,.94)
FINISHES["Cloth.Warp"]=surface("twill",79,.94,"877453")
FINISHES["Cloth.Jute"]=surface("twill",108,.88,"AC906D")
EMITTERS["Light.Flame"]=[.93,.22,.023]
FINISHES["Light.Flame"]=Finish("E49A36",0,.55)
FINISHES["Soap.Rose"]=surface("peel",36,.43,"D89789",0,.62)
FINISHES["Soap.Bloom"]=surface("peel",46,.55,"EABFAC",0,.73)
FINISHES["Stone.Classroom"]=surface("slip",585,.41,"3F534B",0,.79)
FINISHES["Skin.Cetacean"]=surface("peel",761,.64,"69727C",0,.96)
FINISHES["Skin.Fleck"]=surface("peel",644,.59,"A9A89E",0,.88)
FINISHES["Pigment.Cobalt"]=surface("slip",38,.45,"21478D",0,.46)

FINISHES["Cloth.Ranch"]=surface("flannel",119,.83,"E8DFD3")
FINISHES["Skin.Down"]=Finish("F2C093",0,1,"peel","velvet-n",.43,81,"velvet-mr")
FINISHES["Paint.Claret"]=surface("lacquer",1331,.61,"633132",.48)
FINISHES["Glass.Tinted"]=Finish("424D50",.39,.61,"","slip-n",.13,610,"slip-mr")
FINISHES["Film.Refuse"]=Finish("2B2C2D",.015,.93,"","lacquer-n",.68,228,"slip-mr")
FINISHES["Liquid.Malt"]=Finish("CB7E3E",0,.112)
OPTICAL["Liquid.Malt"]={
    "KHR_materials_ior":{"ior":1.36},
    "KHR_materials_transmission":{"transmissionFactor":.85},
    "KHR_materials_volume":{"thicknessFactor":.031,"attenuationDistance":.038,
        "attenuationColor":[.94,.47,.16]}
}
FINISHES["Ice.Clear"]=Finish("DFE9E9",0,.21,"","peel-n",.17,61)
OPTICAL["Ice.Clear"]={
    "KHR_materials_ior":{"ior":1.31},
    "KHR_materials_transmission":{"transmissionFactor":.78},
    "KHR_materials_volume":{"thicknessFactor":.024,"attenuationDistance":.062,
        "attenuationColor":[.75,.90,.91]}
}
FINISHES["Vinyl.Groove"]=Finish("202024",.24,.38,"","slip-n",.07,280,"slip-mr")

FINISHES["Film.Instant"]=surface("instant",0,.68)

FINISHES["Shell.Banded"]=surface("nacre",0,.74)
FINISHES["Shell.Lip"]=Finish("DCC9A7",.09,.45,"","slip-n",.13,20,"slip-mr")
FINISHES["Plume.Heron"]=Finish("A1ABB6",0,.87,"","velvet-n",.56,78,"velvet-mr")

# Sun-bleached latex, transparent at thin points but a diffuse silhouette at this scale.
for suffix, color in {"Claret":"933F4B", "Pear":"927B39", "Sage":"617566",
                      "Indigo":"435677", "Haze":"927994", "Poppy":"B36141"}.items():
    FINISHES["Latex."+suffix]=Finish(color,.07,.39,"","slip-n",.061,227,"slip-mr")

FINISHES["Cloth.Sacking"]=surface("twill",239,.89,"E3E1D8",0,.76)

FINISHES["Liquid.Clot"]=Finish("671E24",.032,.202,"","peel-n",.028,47)


EMITTERS["Light.Ion"]=[.038,.385,.64]
FINISHES["Light.Ion"]=Finish("326D8C",.11,.27)


FINISHES["Paper.Wallpaper"]=surface("wallpaper",504,.71)

FINISHES["Paper.InkStrip"]=surface("stripart",0,.57)

FINISHES["Cloth.Jersey"]=surface("mesh",37,.63,"D6C9B8",0,.94)


FINISHES["Organic.Salami"]=surface("salame",83,.74)

FINISHES["Glass.Foiled"]=surface("lacquer",107,.23,"AC562C",.59,.56)


# Dark couverture catches a broad sheen where fingers have smoothed its bloom.
FINISHES.update({
    "Organic.Cocoa":surface("peel",19,.17,"542D20",0,.62),
    "Organic.Sponge":surface("aggregate",26,1.22,"F4B765",0,.94),
    "Organic.Milk":Finish("FFFCF4",0,.24),
})

FINISHES["Crystal.Pressed"]=Finish("FBFBF8",0,.081)
OPTICAL["Crystal.Pressed"]={
    "KHR_materials_ior":{"ior":1.49},
    "KHR_materials_transmission":{"transmissionFactor":.99},
    "KHR_materials_volume":{"thicknessFactor":.0025,"attenuationDistance":.26,
          "attenuationColor":[.94,.98,.96]}
}

FINISHES["Cloth.Muslin"]=surface("twill",139,.74,"FFFDF7",0,.94)

FINISHES["Alloy.Wedding"]=Finish("BD9044",.94,.59,"","steel-n",.13,37,"steel-mr")


FINISHES["Fibre.Hog"]=surface("bristle",58,.72)

FINISHES["Resin.Urethane"]=surface("peel",64,.24,"C4AD7E",0,.67)


# Saffron fabric on the lake and the sun-scuffed hollow blocks below.
FINISHES.update({
    "Cloth.Saffron":surface("twill",268,.97,"CA6420",0,.86),
    "Resin.Float":surface("peel",416,.17,"C7C5B3",0,.73),
})

# New finishes are opt-in. Keep the reviewed nickel, lacquer and flame intact.
FINISHES.update({
    "Aluminium.Hairline":Finish("D8D9D9",.89,1,"satinmill",pitch=55,response="satinmill-mr"),
    "Aluminium.Edge":Finish("FAF8EF",.93,.78,"satinmill",pitch=33,response="satinmill-mr"),
    "Aluminium.Dark":Finish("62676B",.83,1,"satinmill",pitch=68,response="satinmill-mr"),
    "Aluminium.Touch":Finish("858D95",.76,1,"handling",pitch=210,response="handling-mr"),
    "Steel.Spalled":surface("sheetiron",219,.77,metal=1),
    "Steel.Ferrous":surface("sheetiron",98,.65,"CFA894",metal=1),
    "Resin.Audiology":Finish("999C96",.03,.97,"satinmill","slip-n",.11,9,"satinmill-mr"),
    "Resin.Graphite":Finish("353638",.035,.96,"slip","slip-n",.13,18,"satinmill-mr"),
    "Satin.Ballet":Finish("DEA698",.15,.49,"twill","twill-n",.23,19,"twill-mr"),
    "Satin.Binding":Finish("F3C9B3",.12,.55,"twill","twill-n",.26,21,"twill-mr"),
    "Stone.Plaster":Finish("D5D2C8",0,1,"slip","aggregate-n",.39,113,"aggregate-mr"),
    "Organic.Flour":Finish("FFE7B4",0,1,"slip","aggregate-n",.49,41,"aggregate-mr"),
    "Water.Silt":Finish("604F37",.31,.23,"lacquer","lacquer-n",.31,125,"slip-mr"),
    "Leaf.Cress":surface("pinnate",28,.39,"BADA9E"),
    "Light.Wick":Finish("FFFFFF",0,1,"wick"),
})
EMITTERS["Light.Wick"]=[1,1,1]
OPTICAL["Light.Wick"]={"KHR_materials_emissive_strength":{"emissiveStrength":2.15}}
EMISSIVE_MAPS={"Light.Wick":"wick"}
BLENDED={"Light.Wick"}


FINISHES.update({
    "Enamel.Verdant":Finish("24705B",.44,.67,"slip","slip-n",.19,26,"satinmill-mr"),
    "Silk.Pine":surface("twill",24,.58,"397957",0,.83),
    "Feather.Russet":Finish("DAAC77",0,.95,"hackle","bristle-n",.24,113,"bristle-mr"),
    "Feather.Umber":Finish("7D5943",0,.95,"hackle","bristle-n",.19,113,"bristle-mr"),
})

# Worn finishes shared by the second set of film props.
FINISHES.update({
    "Resin.Horn":Finish("352C2A",.06,.82,"slip","pullup-n",.12,28,"satinmill-mr"),
    "Enamel.Taillight":surface("lacquer",184,.45,"C52A25",.38,.86),
    "Enamel.Cinder":Finish("292B2A",.32,.9,"slip","lacquer-n",.19,72,"satinmill-mr"),
    "Polymer.Field":Finish("827064",.1,.88,"slip","slip-n",.56,107,"slip-mr"),
    "Polymer.Stone":Finish("5C544C",.09,.86,"slip","slip-n",.37,75,"slip-mr"),
    "Nickel.Smoked":Finish("B4AB9B",.87,.89,"satinmill","slip-n",.17,107,"satinmill-mr"),
    "Nickel.Cold":Finish("DBE3E5",.92,.87,"satinmill","slip-n",.15,59,"satinmill-mr"),
    "Hide.Slate":Finish("464747",0,.88,"pullup","pullup-n",.66,92,"pullup-mr"),
    "Hide.Smoke":Finish("626365",0,.84,"pullup","pullup-n",.43,81,"pullup-mr"),
    "Cloth.Denim":surface("twill",119,.77,"526D8E",0,.87),
    "Light.Azure":Finish("1E60A4",.05,.25),
    "Light.Pixel":Finish("65B6FA",.09,.19),
    "Light.Celadon":Finish("84CDB9",.12,.48,"slip","slip-n",.25,770,"slip-mr"),
    "Enamel.Turquoise":Finish("1F968A",.24,.74,"slip","slip-n",.18,41,"satinmill-mr"),
})
EMITTERS.update({"Light.Azure":[.009,.086,.48], "Light.Pixel":[.08,.57,1.],
                 "Light.Celadon":[.14,.77,.43]})

# Clear gel shells and the glass-fronted illuminators in the revised set.
@dataclass(frozen=True)
class Sheer(Finish):
    opacity: float = 1.

    @property
    def linear(self):
        return super().linear[:3]+[self.opacity]


FINISHES.update({
    "Glass.Cornea":Finish("FDFDFC",0,.074),
    "Glass.Obsidian":Finish("242330",.78,.095),
    "Light.Retina":Finish("EEBEAF",.08,.24,"retina"),
    "Light.Pilot":Finish("FFCA44",.03,.15),
    "Light.Carmine":Finish("D32219",.16,.28),
    "Light.Capsule":Finish("1339B6",.09,.23),
    "Gel.Ruby":Sheer("CA1722",.09,.14,opacity=.48),
    "Gel.Cobalt":Sheer("1549CB",.11,.17,opacity=.51),
    "Air.Mist":Sheer("DADFDB",0,.98,"slip",pitch=176000,opacity=.067),
    "Skin.Umber":Finish("875943",0,.98,"slip","slip-n",.54,36,"velvet-mr"),
    "Skin.Palm":Finish("C88E71",0,.98,"slip","slip-n",.46,48,"velvet-mr"),
    "Skin.Nail":Finish("AF7760",0,.48),
    "Lacquer.Rose":Finish("BB2A2D",0,.86,"slip","timber-n",.71,258,"lacquer-mr"),
})
OPTICAL["Glass.Cornea"]={"KHR_materials_ior":{"ior":1.51},
    "KHR_materials_transmission":{"transmissionFactor":.982},
    "KHR_materials_volume":{"thicknessFactor":.0026,"attenuationDistance":.22,
        "attenuationColor":[.96,.99,1.]}}
BLENDED.update(("Gel.Ruby","Gel.Cobalt","Air.Mist"))
EMITTERS.update({"Light.Retina":[1.,1.,1.],"Light.Pilot":[1.,.56,.021],
    "Light.Carmine":[.83,.009,.005],"Light.Capsule":[.005,.052,.91]})
EMISSIVE_MAPS["Light.Retina"]="retina"
for key,strength in [("Light.Retina",2.4),("Light.Pilot",4.7)]:
    OPTICAL[key]={"KHR_materials_emissive_strength":{"emissiveStrength":strength}}


FINISHES.update({
    "Timber.Bath":Finish("E8DCC2",0,.91,"slip","timber-n",.33,431,"twill-mr"),
    "Timber.Rebate":Finish("C9B897",0,.89,"slip","timber-n",.38,357,"twill-mr"),
    "Timber.Pine":Finish("CEA370",0,.93,"timber","timber-n",.71,312,"timber-mr"),
})

FINISHES["Print.Sled"]=Finish("FFFFFF",0,.93,"petal","timber-n",.48,419,"lacquer-mr")

FINISHES.update({
    "Nap.Caramel":surface("mohair",43,1.14,"B47846",0,.94),
    "Nap.Muzzle":surface("mohair",33,.94,"F1CF96",0,.96),
    "Nap.Ear":surface("mohair",41,.76,"916045",0,.93),
    "Nap.Dense":surface("mohair",37,.9,"E0AA6B",0,1),
    "Nap.Toe":surface("felt",56,.91,"BA8964",0,.98),
    "Nap.Russet":surface("mohair",57,.89,"E07638",0,.94),
    "Nap.White":surface("mohair",46,.72,"FFFDF8",0,.97),
    "Nap.Ink":surface("mohair",44,.93,"29272A",0,.92),
})

FINISHES["Leaf.Shoot"]=Finish("94DC58",0,.76,"slip","slip-n",.37,55,"slip-mr")

FINISHES.update({
    "Water.Lagoon":Sheer("4D9FAC",.53,.24,"slip","slip-n",.34,2648,"slip-mr",.72),
    "Water.Shingle":Finish("336071",.3,.4,"aggregate","aggregate-n",.18,3112,"slip-mr"),
    "Water.Crest":Finish("9BC9CE",.51,.2,"slip",pitch=1556),
    "Water.Pool":Finish("748E99",.7,.16,"slip","slip-n",.25,716,"slip-mr"),
    "Light.Shade":Finish("FFD691",.02,.18),
    "Light.Wave":Finish("D6AF73",.39,.15),
    "Paper.Umbrella":Finish("CD332D",0,.86,"slip","twill-n",.15,577,"twill-mr")
})
BLENDED.add("Water.Lagoon")
EMITTERS.update({"Light.Shade":[1.,.547,.112],"Light.Wave":[.25,.123,.031]})
OPTICAL["Light.Shade"]={"KHR_materials_emissive_strength":{"emissiveStrength":3.2}}


FINISHES.update({
    "Silk.Camellia":Finish("F7FFFE",.03,.81,"camellia","twill-n",.27,473,"velvet-mr"),
    "Silk.Piping":Finish("22534C",0,.74,"twill","twill-n",.24,103,"velvet-mr"),
    "Silk.Knot":Finish("A83138",.04,.62,"twill","twill-n",.3,118,"velvet-mr"),
})

for name,rgb in zip(("Violet","Iris","Marine","Jade","Lemon","Orange","Red"),
                    ("733EA5","4A57CD","289BD3","3FAB68","FBC945","EC7635","DA3937")):
    FINISHES["Satin."+name]=Finish(rgb,.034,.74,"slip","twill-n",.21,232,"velvet-mr")


FINISHES.update({
    "Rock.Shell":Finish("585E63",.084,.95,"aggregate","bark-n",.49,34562,"aggregate-mr"),
    "Rock.Lip":Finish("686D69",.17,.91,"aggregate","aggregate-n",.85,22750,"slip-mr"),
    "Sward.Hill":Finish("75AD53",0,.98,"slip","aggregate-n",.84,24380,"aggregate-mr"),
    "Earth.Bluff":Finish("737267",0,.91,"aggregate","aggregate-n",.95,12100,"aggregate-mr"),
})

FINISHES.update({
    "Hide.Pearl":Finish("F2E9D6",0,.91,"slip","pullup-n",.38,148,"pullup-mr"),
    "Hide.Scuffed":Finish("B3A791",0,.92,"aggregate","pullup-n",.52,83,"twill-mr"),
    "Wheel.Clay":Finish("A23E2B",.01,.91,"slip","rubber-n",.28,87,"rubber-mr"),
    "Enamel.Sand":Finish("BD9B67",.43,.87,"aggregate","lacquer-n",.46,2571,"lacquer-mr"),
    "Metal.Dust":Finish("776756",.54,.95,"aggregate","slip-n",.37,1270,"satinmill-mr"),
    "Glass.Scout":Finish("405462",.61,.14,"slip","slip-n",.065,1811,"slip-mr"),
    "Canvas.Wing":Finish("B2AE93",.21,.98,"aggregate","twill-n",.21,1431,"slip-mr"),
    "Paint.Field":Finish("646345",.25,.94,"aggregate","lacquer-n",.31,2875,"lacquer-mr"),
    "Paint.Earth":Finish("876343",.28,.95,"aggregate","lacquer-n",.34,2476,"lacquer-mr"),
    "Paint.Soot":Finish("39342F",.27,.91,"aggregate","slip-n",.19,733,"satinmill-mr"),
})

FINISHES.update({
    "Crust.Charcoal":Finish("383333",0,.97,"aggregate","aggregate-n",1.23,69,"aggregate-mr"),
    "Seed.Black":Finish("373339",.03,.86,"slip","slip-n",.5,6,"slip-mr"),
    "Light.Ivory":Finish("FFF8E8",0,.61),
    "Glass.Halo":Sheer("FEF8F2",.09,.35,opacity=.12),
    "Steel.Arena":Finish("9A9FA6",.85,.88,"satinmill","aggregate-n",.34,156,"satinmill-mr"),
    "Steel.Scale":Finish("70706D",.78,.85,"sheetiron","sheetiron-n",.53,546,"satinmill-mr"),
})
EMITTERS["Light.Ivory"]=[.99,.96,.91]
OPTICAL["Light.Ivory"]={"KHR_materials_emissive_strength":{"emissiveStrength":2.8}}
BLENDED.add("Glass.Halo")


FINISHES.update({
    "Ceramic.Orbital":Finish("F0F0DF",.084,.85,"slip","slip-n",.32,226,"satinmill-mr"),
    "Ceramic.Hatch":Finish("C4C9BF",.23,.87,"handling","slip-n",.21,228,"handling-mr"),
    "Glass.Shield":Sheer("8195A1",.46,.115,"handling",pitch=357,opacity=.34),
    "Glass.Horizon":Sheer("4484AF",.34,.16,"slip",pitch=170,opacity=.71),
    "Glass.Sky":Sheer("A9D5EB",.25,.24,"slip",pitch=211,opacity=.81),
    "Paint.Jade":Finish("5FBCAF",.32,.8,"slip","slip-n",.24,941,"satinmill-mr"),
    "Paint.Dove":Finish("E2E2C9",.21,.82,"slip","lacquer-n",.13,855,"satinmill-mr"),
    "Paint.Cab":Finish("EAB13F",.32,.83,"slip","lacquer-n",.36,733,"lacquer-mr"),
})
BLENDED.update(("Glass.Shield","Glass.Horizon","Glass.Sky"))
EMITTERS["Glass.Horizon"]=[.017,.04,.11]
EMITTERS["Glass.Sky"]=[.047,.16,.27]


FINISHES.update({
    "Print.Nocturne":Finish("FFF8EE",.02,.96,"nocturne","twill-n",.29,432,"lacquer-mr"),
    "Metal.Pewter":Finish("9E9484",.81,.89,"satinmill","slip-n",.42,123,"satinmill-mr"),
})

FINISHES.update({
    "Timber.Unsealed":Finish("E2B67D",.01,.97,"slip","timber-n",.66,114,"timber-mr"),
    "Paint.Marker":Finish("FDD43A",.02,.89,"slip","lacquer-n",.28,244,"lacquer-mr"),
})

FINISHES.update({
    "Bone.Beach":Finish("F3EDDA",.022,.99,"slip","slip-n",.83,1761,"aggregate-mr"),
    "Earth.Tide":Finish("72695B",.15,.66,"aggregate","aggregate-n",.81,1598,"slip-mr"),
    "Sward.Meadow":Finish("85904D",0,.98,"aggregate","aggregate-n",1.11,616,"aggregate-mr"),
    "Bark.Peeled":Finish("D2B798",0,.96,"slip","bark-n",.77,333,"bark-mr"),
    "Paint.MidnightCab":Finish("D4A151",.16,.95,"slip","lacquer-n",.38,1840,"lacquer-mr"),
    "Light.Fluorescent":Finish("C2DEEE",.01,.63),
    "Tile.Dusk":Finish("567A99",.21,.94,"aggregate","slip-n",.44,1620,"satinmill-mr"),
    "Paint.Golden":Finish("C79230",.56,.54,"slip","slip-n",.12,104,"satinmill-mr"),
})
EMITTERS["Light.Fluorescent"]=[.36,.64,1]
OPTICAL["Light.Fluorescent"]={"KHR_materials_emissive_strength":{"emissiveStrength":3.1}}


FINISHES["Frost.Drift"]=Finish("E1E6E6",.02,.95,"slip","crystals-n",.86,23,"crystals-mr")
FINISHES["Dye.Lapis"]=Finish("34629B",.08,.83,"slip","slip-n",.24,49,"satinmill-mr")


# Weathering at the scale of full-size props. Existing opt-in finishes stay unchanged.
FINISHES.update({
    "Aluminium.Spar":Finish("B8B7B1",.84,.92,"satinmill","slip-n",.08,218,"satinmill-mr"),
    "Aluminium.Ramp":Finish("989DA2",.81,.85,"handling","slip-n",.12,622,"satinmill-mr"),
    "Pigment.Signal":Finish("E0AB3F",.18,.88,"slip","lacquer-n",.3,330,"lacquer-mr"),
    "Membrane.Hide":Finish("CAB292",.09,.7,"hide","hide-n",1.3,280,"slip-mr"),
    "Membrane.Mouth":Finish("C88A78",.014,.43,"slip","aggregate-n",.78,170,"satinmill-mr"),
    "Membrane.Fibre":Finish("C7AF92",.16,.54,"aggregate","slip-n",.42,106,"slip-mr"),
    "Membrane.Floor":Finish("554C41",.19,.61,"pullup","aggregate-n",1.18,290,"pullup-mr"),
    "Membrane.Pool":Finish("544034",.21,.25,"slip","slip-n",.15,268,"satinmill-mr"),
    "Paint.Cloud":Finish("DEDFD0",.28,.87,"handling","slip-n",.17,419,"handling-mr"),
    "Paint.Gull":Finish("F5F6ED",.16,.85,"slip","lacquer-n",.24,1388,"satinmill-mr"),
    "Light.Brick":Finish("D42319",.02,.59,"slip","slip-n",.13,21,"satinmill-mr"),
    "Light.Chart":Finish("FFE049",.01,.61),
    "Enamel.Jet":Finish("CA3730",.18,.68,"slip","lacquer-n",.36,187,"satinmill-mr"),
})
EMITTERS["Light.Brick"]=[.176,.004,.001]
EMITTERS["Light.Chart"]=[.75,.39,.011]


FINISHES["Resin.Block"]=Finish("8C9097",.05,.78,"slip","slip-n",.27,31,"satinmill-mr")


FINISHES.update({
    "Wool.Chestnut":Finish("96654C",0,1,"knit","knit-n",.92,73,"knit-mr"),
    "Wool.Bark":Finish("75503C",0,1,"knit","knit-n",.95,72,"knit-mr"),
    "Wool.Rose":Finish("ED559B",0,1,"knit","knit-n",.85,51,"knit-mr"),
    "Canvas.Patch":Finish("C82F2C",.03,.99,"slip","twill-n",.81,177,"twill-mr"),
    "Canvas.Rib":Finish("762623",.013,.99,"pullup","twill-n",.55,134,"twill-mr"),
    "Hide.Bat":Finish("383739",.07,.83,"hide","hide-n",.73,232,"pullup-mr"),
    "Spar.Horn":Finish("433F3B",.19,.72,"bark","slip-n",.68,287,"bark-mr"),
    "Pigment.Bone":Finish("F7E8C7",.01,.99,"slip","twill-n",.7,180,"twill-mr"),
})


FINISHES.update({
    "Shell.Elytron":Finish("93623C",.53,.66,"pullup","slip-n",.42,236,"satinmill-mr"),
    "Shell.Pronotum":Finish("574C3F",.43,.5,"slip","hide-n",.57,124,"satinmill-mr"),
    "Shell.Olive":Finish("697261",.4,.71,"pullup","slip-n",.56,151,"satinmill-mr"),
    "Mask.Gesso":Finish("F0DFB9",.03,.89,"peel","slip-n",.65,171,"peel-mr"),
    "Mask.Undercoat":Finish("935240",.08,.93,"pullup","slip-n",.33,179,"pullup-mr"),
    "Alloy.Primer":Finish("7C796C",.58,.84,"sheetiron","sheetiron-n",.28,527,"satinmill-mr"),
})


FINISHES.update({
    "Felt.Traveller":Finish("383336",0,1,"mohair","felt-n",.48,82,"mohair-mr"),
    "Feather.Saffron":Finish("F4C138",.018,.93,"slip","mohair-n",.43,92,"twill-mr"),
    "Felt.Cabernet":Finish("6F2333",0,.96,"mohair","felt-n",.34,85,"mohair-mr"),
    "Hide.Calf":Finish("995835",0,.95,"pullup","hide-n",.51,94,"pullup-mr"),
    "Binding.Night":Finish("334164",.13,.78,"pullup","hide-n",.44,192,"pullup-mr"),
    "Light.BlueLeaf":Finish("9EDEFA",0,.83,"washi","washi-n",.17,152,"washi-mr"),
})
EMITTERS["Light.BlueLeaf"]=[.092,.423,.96]


FINISHES["Wool.Berry"]=Finish("BE3672",0,1,"knit","knit-n",.76,38,"knit-mr")


FINISHES.update({
    "Trim.Checker":Finish("F6F4EE",.08,.91,"checker","slip-n",.16,104,"satinmill-mr"),
    "Timber.Coach":Finish("8C4330",.14,.89,"slip","timber-n",.54,741,"timber-mr"),
    "Timber.Wheel":Finish("B78652",.15,.94,"slip","timber-n",.47,423,"timber-mr"),
    "Felt.Velvet":Finish("832D35",0,.95,"mohair","mohair-n",.86,189,"mohair-mr"),
})


FINISHES.update({
    "Wool.Dinner":Finish("303136",.01,.99,"slip","twill-n",.63,136,"twill-mr"),
    "Silk.Lapel":Finish("383942",.16,.66,"slip","twill-n",.34,122,"satinmill-mr"),
    "Cotton.Collar":Finish("F1E8D8",0,.98,"slip","twill-n",.42,89,"twill-mr"),
    "Bouquet.Garnet":Finish("C22735",.008,.93,"slip","washi-n",.63,49,"washi-mr"),
    "Bouquet.Shade":Finish("7B1325",.014,1,"slip","washi-n",.59,58,"washi-mr"),
    "Tweed.Malt":Finish("BDA070",0,.98,"mohair","twill-n",1.2,111,"mohair-mr"),
    "Tweed.Caramel":Finish("97734E",0,.95,"mohair","twill-n",.77,102,"mohair-mr"),
    "Paper.Pastel":Finish("F7BECC",.009,.99,"washi","washi-n",.39,121,"washi-mr"),
    "Silk.Ice":Finish("81B0D1",.14,.8,"slip","twill-n",.64,62,"twill-mr"),
})

FINISHES["Print.Sugar"]=Finish("FFFAF3",.019,.96,"sugarwork","washi-n",.34,212,"washi-mr")

FINISHES.update({
    "Rain.Bottle":Finish("255446",.08,.67,"slip","twill-n",.65,249,"satinmill-mr"),
    "Rain.Hem":Finish("162F2A",.09,.79,"handling","twill-n",.54,131,"satinmill-mr"),
    "Thorn.Clot":Finish("642921",.06,.79,"slip","bark-n",.76,66,"bark-mr"),
})

FINISHES.update({
    "Siding.Lagoon":Finish("77B8AE",.02,.97,"slip","timber-n",.32,1694,"timber-mr"),
    "Siding.Mango":Finish("E6AA55",.024,.94,"slip","timber-n",.62,1260,"timber-mr"),
    "Shingle.Rain":Finish("51434C",.12,.82,"aggregate","slip-n",.56,1748,"aggregate-mr"),
})
for suffix,color in {"Blue":"5288C2","Coral":"DF5043","Lemon":"E4B948","Lime":"82BC79",
                     "Berry":"CE4578","Ice":"5EB6BC","Lilac":"9770B2"}.items():
    FINISHES["Helium."+suffix]=Finish(color,.071,.49,"slip","slip-n",.096,1809,"satinmill-mr")

FINISHES.update({
    "Brick.Kiln":Finish("E9E4E0",.024,.95,"kiln","aggregate-n",.61,901,"aggregate-mr"),
    "Scale.Foil":Finish("FFF3D9",.51,.57,"fins","slip-n",.74,347,"satinmill-mr"),
    "Cloth.Village":Finish("F9F4E4",0,.97,"village","twill-n",.78,101,"twill-mr"),
    "Light.Room":Finish("FFDC84",.03,.85),
    "Hair.Flax":Finish("D4A564",.19,.69,"timber","mohair-n",.59,376,"satinmill-mr"),
})
EMITTERS["Light.Room"]=[1,.552,.16]

FINISHES.update({
    "Timber.Gate":Finish("68523F",.02,.89,"timber","timber-n",.93,2373,"timber-mr"),
    "Timber.Soak":Finish("4E3F34",.06,.86,"timber","timber-n",.72,1980,"satinmill-mr"),
    "Tile.Rain":Finish("464A50",.19,.67,"aggregate","slip-n",.49,891,"satinmill-mr"),
    "Water.Spout":Sheer("A7CBD8",.48,.23,"slip","slip-n",.63,401,"satinmill-mr",.47),
})
BLENDED.add("Water.Spout")

FINISHES.update({
    "Light.Arc":Finish("A9EAFF",.03,.34),
    "Cane.Straw":Finish("D4A568",.022,.988,"slip","timber-n",.76,235,"timber-mr"),
    "Cloth.Vest":Finish("393136",.01,.99,"twill","twill-n",.92,168,"twill-mr"),
    "Canvas.Foxed":Finish("C9B894",.01,.96,"washi-stained","twill-n",.94,216,"washi-mr"),
})
EMITTERS["Light.Arc"]=[.063,.59,1]
OPTICAL["Light.Arc"]={"KHR_materials_emissive_strength":{"emissiveStrength":2.61}}

FINISHES.update({
    "Canvas.Tan":Finish("A49774",.02,.95,"slip","twill-n",.77,117,"twill-mr"),
    "Resin.Olive":Finish("888365",.07,.86,"handling","slip-n",.37,138,"satinmill-mr"),
    "Light.Amplifier":Finish("57BD7C",.19,.35,"slip","slip-n",.071,81,"satinmill-mr"),
    "Paint.Trail":Finish("5CAB4B",.18,.8,"handling","lacquer-n",.29,452,"lacquer-mr"),
    "Paint.Fairing":Finish("DB342B",.28,.73,"slip","lacquer-n",.39,816,"lacquer-mr"),
})
EMITTERS["Light.Amplifier"]=[.042,.38,.124]

FINISHES.update({
    "Hide.Folio":Finish("AE5442",.013,.87,"pullup","hide-n",.56,49,"pullup-mr"),
    "Light.Parchment":Finish("EFDDBD",.037,.77,"slip","slip-n",.1,91,"satinmill-mr"),
    "Flora.Ghost":Finish("FFFFFA",.004,1,"slip","orchid-n",.32,46,"orchid-mr"),
    "Flora.AirRoot":Finish("87966C",.015,.95,"slip","bark-n",.77,49,"bark-mr"),
})
EMITTERS["Light.Parchment"]=[.32,.213,.117]

FINISHES.update({
    "Tile.Petrol":Finish("387A77",.23,.7,"slip","lacquer-n",.73,1556,"satinmill-mr"),
    "Paint.Opera":Finish("BC4B38",.15,.91,"slip","timber-n",.47,1095,"timber-mr"),
    "Timber.Rail":Finish("AE7947",.097,.94,"slip","timber-n",.76,2196,"timber-mr"),
    "Light.Melon":Finish("F93727",.02,.94,"washi","washi-n",.56,693,"washi-mr"),
    "Fabric.Lime":Finish("ADF233",.017,.94,"slip","twill-n",.89,107,"twill-mr"),
    "Fabric.Fern":Finish("6DAF21",.024,.87,"slip","twill-n",.72,168,"twill-mr"),
})
EMITTERS["Light.Melon"]=[1,.092,.024]

FINISHES.update({
    "Plaster.Orbit":Finish("F5E7CE",.052,.99,"slip","aggregate-n",.46,226,"aggregate-mr"),
    "Plaster.Rim":Finish("C6AE8D",.041,.93,"slip","aggregate-n",.89,177,"aggregate-mr"),
    "Glaze.Whey":Finish("E0D2AF",.09,.46,"slip","slip-n",.33,145,"satinmill-mr"),
})

FINISHES.update({
    "Wool.Bordeaux":Finish("942F46",.017,.96,"slip","twill-n",.68,118,"twill-mr"),
    "Wool.Garnet":Finish("7A263C",.008,.98,"slip","twill-n",.74,101,"twill-mr"),
    "Silk.Tie":Finish("28354D",.12,.72,"slip","twill-n",.28,75,"satinmill-mr"),
    "Alloy.Cinder":Finish("403E36",.41,.93,"handling","slip-n",.5,1187,"handling-mr"),
    "Airframe.Olive":Finish("515443",.25,.91,"slip","lacquer-n",.47,1237,"lacquer-mr"),
    "Earth.Rubble":Finish("8A7357",.016,.94,"aggregate","aggregate-n",.99,1716,"aggregate-mr"),
    "Gold.Ring":Finish("DBAB59",.77,.87,"satinmill","slip-n",.31,76,"satinmill-mr"),
})

FINISHES.update({
    "Veneer.Nut":Finish("966342",.009,.83,"timber","timber-n",.51,386,"timber-mr"),
    "Hide.Lounge":Finish("363333",.007,.87,"slip","hide-n",.85,161,"satinmill-mr"),
    "Hide.Piping":Finish("51433C",.007,.72,"pullup","hide-n",.59,91,"satinmill-mr"),
    "Fur.Fox":Finish("DC6D32",0,.97,"mohair","mohair-n",1.3,89,"mohair-mr"),
    "Fur.Sienna":Finish("AE5124",0,.99,"mohair","mohair-n",1.1,74,"mohair-mr"),
    "Fur.Milk":Finish("FFE7BF",.016,.99,"mohair","mohair-n",1.37,117,"mohair-mr"),
    "Silk.Lilac":Sheer("C1A7D2",.041,.96,"slip","twill-n",.5,115,"twill-mr",.71),
    "Silk.Selvedge":Finish("9570AA",.023,.95,"slip","twill-n",.57,84,"twill-mr"),
})
BLENDED.add("Silk.Lilac")

FINISHES.update({
    "Felt.Crimson":Finish("B03941",.011,.976,"slip","mohair-n",.83,161,"mohair-mr"),
    "Felt.Cuff":Finish("8D303A",.005,.957,"slip","twill-n",.7,68,"mohair-mr"),
    "Print.Islands":Finish("FDFBF3",.014,.72,"islandpass","slip-n",.082,86,"satinmill-mr"),
    "Resin.Cream":Finish("DAD8C8",.02,.75,"slip","slip-n",.13,43,"satinmill-mr"),
})


FINISHES.update({
    "Cast.Sand":Finish("B68A6E",.73,.95,"steel","steel-n",.79,121,"steel-mr"),
    "Fur.Russet":Finish("684630",.01,.99,"mohair","mohair-n",1.27,201,"mohair-mr"),
    "Fur.Coffee":Finish("453229",0,1,"mohair","mohair-n",1.4,236,"mohair-mr"),
    "Fur.Sable":Finish("957566",0,.99,"mohair","mohair-n",1.04,171,"mohair-mr"),
    "Enamel.Lane":Finish("41324E",.31,.54,"slip","slip-n",.23,137,"satinmill-mr"),
    "Carpet.Madder":Finish("F9DECC",0,.99,"madder","mohair-n",1.2,130,"mohair-mr"),
})


FINISHES.update({
    "Print.Soup":Finish("FDF6E2",.012,.921,"souppress","washi-n",.38,129,"washi-mr"),
    "Print.Screen":Finish("E4DBC2",.012,.95,"souppress","twill-n",.87,143,"twill-mr"),
})


FINISHES.update({
    "Tin.Rosette":Finish("E6D4BD",.33,.86,"rosette","slip-n",.36,181,"satinmill-mr"),
    "Ink.Rosette":Finish("F4E1AB",.012,.979,"rosette","washi-n",.42,71,"washi-mr"),
    "Tin.Marmalade":Finish("C75D2F",.43,.96,"slip","sheetiron-n",.31,144,"satinmill-mr"),
})


FINISHES.update({
    "Monitor.Iris":Finish("F7E8C8",.07,.47,"retinal","slip-n",.089,101,"satinmill-mr"),
    "Cotton.Plaid":Finish("F9F0E0",.009,.976,"creamcheck","flannel-n",.71,121,"flannel-mr"),
    "Nappa.Smoke":Finish("4B494B",.013,.91,"slip","hide-n",.48,114,"pullup-mr"),
    "Nappa.Seam":Finish("383539",.028,.94,"pullup","hide-n",.58,77,"satinmill-mr"),
})
EMITTERS["Monitor.Iris"]=[.031,.024,.012]


FINISHES.update({
    "Tin.Orchard":Finish("F7ECCB",.15,.8,"orchard","washi-n",.26,117,"washi-mr"),
})



FINISHES.update({
    "Ink.Fortunes":Finish("FFF4DE",0,.98,"fortunes","washi-n",.47,115,"washi-mr"),
    "Clock.Viridian":Finish("72FED1",.09,.69,"dial","dial-n",.22,3780,"dial-mr"),
})
EMITTERS["Clock.Viridian"]=[.032,.456,.159]



FINISHES.update({
    "Timber.Willow":Finish("FFFFF1",.008,.961,"timber","timber-n",.51,176,"timber-mr"),
    "Resin.Bay":Finish("E0F0FE",.106,.834,"","slip-n",.26,534,"satinmill-mr"),
    "Foam.Pewter":Finish("A3C0C6",.015,.91,"slip","hide-n",.32,251,"satinmill-mr"),
})



FINISHES.update({
    "Strap.Address":Finish("FFFFF1",.019,.922,"scribble","slip-n",.4,101,"satinmill-mr"),
    "Resin.Citron":Finish("E0E452",.018,.86,"slip","slip-n",.24,143,"satinmill-mr"),
    "Rubber.Reed":Finish("9BB338",.017,.94,"slip","slip-n",.23,86,"satinmill-mr"),
})



FINISHES.update({
    "Light.Accept":Finish("92EC50",.04,.49,"slip","slip-n",.09,7,"slip-mr"),
    "Steel.Lancet":Finish("C6C7C3",.914,.96,"satinmill","slip-n",.078,95,"satinmill-mr"),
})
EMITTERS["Light.Accept"]=[.247,.989,.029]



FINISHES.update({
    "China.Meadow":Finish("FFFDFA",.045,.53,"blueleaf","slip-n",.095,147,"satinmill-mr"),
    "China.Pearl":Finish("ECEFF3",.08,.54,"","slip-n",.135,86,"satinmill-mr"),
})



FINISHES.update({
    "Print.Dill":Finish("FFF3D1",.029,.937,"pickles","washi-n",.25,126,"washi-mr"),
    "Glass.Preserve":Sheer("E8F5E7",.23,.213,"slip","slip-n",.045,154,"slip-mr",.192),
    "Water.Brine":Sheer("DBD274",.031,.244,"slip","slip-n",.024,145,"slip-mr",.165),
    "Food.Dill":Finish("8EB949",.037,.66,"slip","aggregate-n",.731,57,"slip-mr"),
    "Food.Crinkle":Finish("458534",.023,.63,"slip","aggregate-n",.84,68,"slip-mr"),
    "Tin.Malty":Finish("D69E33",.45,.85,"slip","lacquer-n",.32,99,"satinmill-mr"),
})
BLENDED.update(("Glass.Preserve","Water.Brine"))



FINISHES["Paper.Fold"]=Finish("E8E3E1",.001,.976,"kozo","washi-n",.23,77,"washi-mr")



FINISHES["Slate.Seminar"]=Finish("F4F6FA",.001,.978,"chalktrees","slip-n",.27,2774,"slip-mr")



FINISHES.update({
    "Steel.Spun":Finish("DCDAD5",.955,.73,"satinmill","slip-n",.04,27,"satinmill-mr"),
    "Glass.Marble":Sheer("F4F9FC",.38,.084,"","",.02,57,"satinmill-mr",.227),
    "Glass.Veil":Sheer("FFFFF7",.068,.314,"memories","",.02,57,"satinmill-mr",.772),
})
BLENDED.update(("Glass.Marble","Glass.Veil"))
EMITTERS["Glass.Veil"]=[1.,1.,1.]
EMISSIVE_MAPS["Glass.Veil"]="memories"
OPTICAL["Glass.Veil"]={"KHR_materials_emissive_strength":{"emissiveStrength":1.46}}



FINISHES.update({
    "Gauze.Fuchsia":Finish("FFF4EE",0,.977,"autographs","mesh-n",.47,274,"mesh-mr"),
    "Gauze.Binding":Finish("EE548A",0,.981,"slip","twill-n",.87,97,"twill-mr"),
})



FINISHES.update({
    "Sport.Mesh":Finish("F5F6F3",.008,.964,"airmesh","mesh-n",.51,66,"mesh-mr"),
    "Sport.EVA":Finish("F8F5EC",.007,.975,"slip","felt-n",.27,87,"felt-mr"),
    "Sport.Silver":Finish("B7C1CB",.239,.839,"slip","hide-n",.31,131,"slip-mr"),
    "Sport.Blue":Finish("265587",.081,.897,"slip","hide-n",.42,104,"slip-mr"),
    "Felt.Oat":Finish("E3D4B4",.009,.98,"slip","felt-n",.88,163,"felt-mr"),
})



FINISHES["Film.Vacancy"]=Finish("FFF5E5",.014,.95,"vacancy","instant-n",.24,77,"instant-mr")



FINISHES.update({
    "Earth.Adobe":Finish("DFAD63",.005,.966,"slip","aggregate-n",1.08,941,"aggregate-mr"),
    "Earth.Toe":Finish("BF8B50",.013,.96,"slip","aggregate-n",1,398,"aggregate-mr"),
    "Resin.Azurite":Finish("1958C7",.045,.926,"slip","slip-n",.32,82,"felt-mr"),
    "Resin.Ultramarine":Finish("174188",.055,.8,"slip","slip-n",.18,74,"satinmill-mr"),
    "Alloy.Lapis":Finish("2651B0",.56,.85,"satinmill","slip-n",.16,41,"satinmill-mr"),
})



# Round 09. Suiting, sound equipment and satin steel share existing grain maps.
FINISHES.update({
    "Luggage.Midnight": Finish("353A42",0,.98,"twill","twill-n",.86,133,"twill-mr"),
    "Wire.Voile": Finish("474243",.21,.89,"mesh","mesh-n",.51,100,"mesh-mr"),
    "Steel.Vault": Finish("E4E2DC",.93,.74,"satinmill","slip-n",.097,246,"satinmill-mr"),
    "Stone.Quartz": Finish("998E7D",.02,.92,"aggregate","aggregate-n",1.09,81,"aggregate-mr"),
})


FINISHES.update({
    "Light.Lining":Finish("FFDC98",.09,.75,"insideglow","twill-n",.21,464,"twill-mr"),
    "Light.Satin":Finish("9B7651",.03,.91,"insideglow","twill-n",.44,464,"twill-mr"),
    "Glass.Honey":Sheer("FFBD60",.1,.254,"slip","slip-n",.23,376,"slip-mr",.183),
})
BLENDED.add("Glass.Honey")
for _shade,_strength in (("Light.Lining",3.4),("Light.Satin",.78)):
    EMITTERS[_shade]=[1.,1.,1.]
    EMISSIVE_MAPS[_shade]="insideglow"
    OPTICAL[_shade]={"KHR_materials_emissive_strength":{"emissiveStrength":_strength}}


FINISHES.update({
    "Print.Delicate":Finish("FFE7D3",0,.916,"delicate","washi-n",.36,174,"washi-mr"),
    "Board.Flute":Finish("B18F64",0,.961,"kozo","washi-n",.47,278,"washi-mr"),
    "Paper.Gum":Finish("AD783E",.04,.76,"slip","slip-n",.22,176,"slip-mr"),
})

FINISHES.update({
    "Paper.Diction":Finish("FFFCED",.002,.916,"shortscript","washi-n",.34,226,"washi-mr"),
    "Wire.Speech":Finish("B4BDC3",.77,.83,"satinmill","mesh-n",.91,58,"mesh-mr"),
})

FINISHES.update({
    "Glass.Compact":Finish("C6CCCC",.937,.354,"lacquer","lacquer-n",.059,149,"slip-mr"),
})

FINISHES.update({
    "Hide.Itinerary":Finish("FFF9E9",.048,.884,"journey","pullup-n",.56,249,"pullup-mr"),
    "Hide.Ochre":Finish("C5844E",.02,.971,"pullup","pullup-n",.46,181,"pullup-mr"),
    "Mortar.Lilac":Finish("CEA1DB",.008,.973,"slip","aggregate-n",.56,391,"aggregate-mr"),
    "Paint.Vacation":Finish("B389C5",.06,.902,"slip","lacquer-n",.271,384,"slip-mr"),
    "Paint.Custard":Finish("F2CC63",.061,.865,"slip","lacquer-n",.212,321,"slip-mr"),
})

FINISHES.update({
    "Copper.Diver":Finish("FFBD9E",.81,.957,"oxide","oxide-n",.52,231,"oxide-mr"),
    "Scale.Verdigris":Finish("66A693",.27,.941,"aggregate","aggregate-n",.82,89,"aggregate-mr"),
})

FINISHES.update({
    "Cloth.Armour":Finish("757C52",.001,.98,"twill","twill-n",.928,131,"twill-mr"),
    "Cloth.Ranger":Finish("545B3B",.002,.96,"twill","twill-n",.86,97,"twill-mr"),
    "Glass.Ballistic":Sheer("BFCFC8",.16,.245,"handling","slip-n",.029,541,"slip-mr",.167),
})
BLENDED.add("Glass.Ballistic")

FINISHES.update({
    "Earth.Regolith":Finish("B5643F",0,.97,"aggregate","aggregate-n",1.13,233,"aggregate-mr"),
    "Earth.Furrow":Finish("8B442A",0,.99,"aggregate","aggregate-n",1.19,177,"aggregate-mr"),
})

FINISHES.update({
    "Print.Rotor":Finish("FFFFFA",.48,.876,"faceplate","lacquer-n",.19,177,"satinmill-mr"),
})

FINISHES.update({
    "Tin.Kiszone":Finish("EEE1BF",.005,.96,"kiszone","washi-n",.39,267,"washi-mr"),
    "Reed.Tar":Finish("54382A",.101,.81,"timber","timber-n",.48,232,"slip-mr"),
    "Reed.Pitch":Finish("372920",.127,.865,"pullup","pullup-n",.59,232,"slip-mr"),
    "Reed.Shine":Finish("85593A",.089,.897,"timber","timber-n",.39,196,"slip-mr"),
})

FINISHES.update({
    "Liquid.Neon":Sheer("B5FA16",.029,.23,"slip","slip-n",.022,37,"slip-mr",.82),
    "Glass.Vial":Sheer("F0F9EB",.16,.12,"handling","slip-n",.03,94,"slip-mr",.147),
})
BLENDED.update(("Glass.Vial","Liquid.Neon"))
EMITTERS["Liquid.Neon"]=[.233,.46,.007]

FINISHES.update({
    "Paint.Studio":Finish("245696",.48,.86,"lacquer","lacquer-n",.48,243,"lacquer-mr"),
})

FINISHES.update({
    "Glass.Cyan":Sheer("4EABB7",.32,.158,"handling","slip-n",.038,152,"",.51),
    "Phosphor.Teal":Finish("185F68",.17,.27,"slip","slip-n",.12,97,""),
})

FINISHES.update({
    "Timber.Saw":Finish("B89E80",0,.99,"timber","timber-n",.46,216,"timber-mr"),
})

FINISHES.update({
    "Light.Geode":Finish("2047C1",.12,.42,"silt","silt-n",.47,32,"silt-mr"),
    "Glass.Assay":Sheer("91C0FC",.31,.117,"handling","slip-n",.037,184,"",.241),
})
EMITTERS["Light.Geode"]=[.011,.086,.85]

FINISHES.update({
    "Paint.Bebop":Finish("218E99",.45,.73,"slip","lacquer-n",.29,405,"satinmill-mr"),
    "Alloy.Cymbal":Finish("D9AD63",.87,.86,"satinmill","slip-n",.11,281,"satinmill-mr"),
})

BLENDED.update({"Glass.Cyan","Glass.Assay"})

FINISHES.update({
    "Resin.Vellum":Finish("D8D8CF",.05,.87,"slip","peel-n",.25,274,"slip-mr"),
})

FINISHES.update({
    "Resin.Badge":Finish("FDFEFF",.015,.55,"handling","slip-n",.042,143,""),
})

for dye,shade in (
    ("Violet","9768BF"),("Iris","636FC4"),("Marine","49B6D8"),("Jade","62BE88"),
    ("Lemon","FFD75A"),("Orange","FF9952"),("Red","F5544C")):
    key="Gauze."+dye
    FINISHES[key]=Sheer(shade,0,.98,"voile","voile-n",.64,227,"voile-mr",.684)
    BLENDED.add(key)

FINISHES.update({
    "Paper.Oiled":Sheer("FFF7EF",.014,.92,"oilpaper","oilpaper-n",.52,1157,"oilpaper-mr",.816),
    "Paper.Splice":Finish("B65A3E",.025,.94,"kozo","washi-n",.43,266,"washi-mr"),
})
BLENDED.add("Paper.Oiled")

FINISHES["Print.CoachStop"]=Finish("FFFAED",0,.99,"suburban","washi-n",.23,355,"washi-mr")

FINISHES.update({
    "Earth.Littoral":Finish("DFE6DC",0,.87,"shingle","shingle-n",.78,1492,"aggregate-mr"),
    "Water.Shallows":Sheer("A0CDDA",.44,.145,"","swell-n",.43,2018,"swell-mr",.302),
    "Water.Slice":Sheer("6FABB9",.15,.136,"","swell-n",.11,2661,"swell-mr",.395),
})
BLENDED.update({"Water.Shallows","Water.Slice"})

EMITTERS["Water.Shallows"]=[1.,.91,.76]
EMISSIVE_MAPS["Water.Shallows"]="backwash"
OPTICAL["Water.Shallows"]={"KHR_materials_emissive_strength":{"emissiveStrength":3.8}}
FINISHES["Timber.Classroom"]=Finish("FFF9F0",.022,.95,"inkfoot","inkfoot-n",.37,658,"inkfoot-mr")

FINISHES.update({
    "Iron.School":Finish("484948",.59,.93,"steel","steel-n",.47,104,"steel-mr"),
    "Timber.Desk":Finish("FFF9EF",.025,.92,"rahmen","timber-n",.174,368,"timber-mr"),
    "Timber.Mortise":Finish("DBBDA7",.025,.92,"rahmen","timber-n",.157,326,"timber-mr"),
})

# Weathered masonry, water and wet scale skin for the circular pond.
FINISHES.update({
    "Stone.Cistern":Finish("424941",.01,.92,"aggregate","aggregate-n",1.05,227,"aggregate-mr"),
    "Stone.Cap":Finish("E4E2E6",0,.98,"aggregate","aggregate-n",.94,321,"aggregate-mr"),
    "Stone.Moss":Finish("72786E",.03,.67,"silt","silt-n",.8,107,"silt-mr"),
    "Water.Cistern":Sheer("61706B",.49,.185,"","swell-n",.48,1528,"swell-mr",.475),
    "Water.Deep":Sheer("364444",.16,.33,"","swell-n",.049,1580,"swell-mr",.73),
    "Reptile.Olive":surface("scutes",74,.91,"D6DCBF",.017,.65),
    "Reptile.Keel":surface("scutes",55,.88,"B5BDA6",.039,.75),
    "Reptile.Shade":Finish("201F1B",0,.48),
    "Reptile.Jaw":Finish("C0C3AC",0,.53,"slip","scutes-n",.82,44,"scutes-mr"),
    "Reptile.Tooth":Finish("DAD3B8",0,.46),
    "Reptile.Iris":Finish("C7B570",.18,.18,"slip","slip-n",.037,21,""),
})
BLENDED.update({"Water.Cistern","Water.Deep"})

FINISHES["Reptile.Scute"]=Finish("545849",.028,.34)


FINISHES.update({
    "Hide.Tufted": Finish("74402F",.024,.85,"slip","hide-n",.59,111,"hide-mr"),
    "Bronze.Dial": Finish("BC9453",.87,.78,"lacquer","steel-n",.37,348,"steel-mr"),
    "Bronze.Patina": Finish("CED2B6",.84,.78,"oxide","steel-n",.61,247,"steel-mr"),
    "Bronze.Lip": Finish("B48A4B",.88,.36),
    "Bronze.Rib": Finish("87613B",.74,.52),
    "Glass.Swept": Sheer("82998F",.36,.114,"","",1.,0,"",.36),
    "Glass.Bullion": Sheer("BFA36C",.32,.12,"","",1.,0,"",.38),
    "Glass.Selvedge": Finish("A8BDB2",.51,.129),
    "Print.Escapement": Finish("FFFEF1",.02,.71,"escapement"),
})
BLENDED.update(("Glass.Swept","Glass.Bullion"))

