"""Fixed review order by theme. IDs refer to the public catalogue."""

BATCHES = {
    "01": ("未來科技", """
        dc580713 800b0110 1bdf8f08 9a62074a ee6a022d ab7fa529 86701f98 72dd47d8
        de57d467 a221a1cb 944d93f4 995cb44b 3aa77ba6 6f2e6fc3 30a16e09 de44c1c9
        741fab95 f90e7384 b1c54378 7991345f a1e4e6cd 246b3595 021fc6d0 c4488538
        f1a02fa9 1ef006f9 8a6ac7c5
    """.split()),
    "02": ("電影敘事", """
        7734371a 595f53f3 81e77b75 2dba8aa6 237481c8 c68c7d9c ea7fc5f6 cf616d3f
        eb77f025 7ed332a4 6796d14e 4493404e f0cdd795 84448f02 bf4f84f6 7a6bb545
        7b06f74c 9525e6ab 78dd8f93 a623b910 5cd66b6e 0a73cf7d 8e5016a8
    """.split()),
    "03": ("媒體與觀看", """
        5b5942f8 c6957c12 02fe4cea e3dca744 d52082fa 6c08bca8 20458d79 3ba273ff
        96074e19 e79096d6 2f8d0626 edd26142 f359b4af d306f5eb aec325d7 30ce4180
        4755efce 7118ada4 55bfb838 a6d3e680 efb875b7 1f77c355 59eeb839
    """.split()),
    "04": ("藝術與設計", """
        1ffcd760 f97d5467 d3f4db15 18d52334 3090e6a7 591f6063 11340729 09f48ce4
        329ff177 abfcdfbb a4f6de4d 2ee69345 05b64b13 e35612b9 323608fb cf8d9f8c
        4844a62c d954f140 d5a4cc01 b1243102 cb8b6fb4 577a4384 668c4318 154353ac
        a67c147e 6f3a8b6e c7b8e117 5e29a38d 59f375b1 c7bc7cf7 a3bcf810 7fab0b7a
        0911408c 903c3092
    """.split()),
    "05": ("感官與旅途", """
        acb1a94b 6430c285 35975861 a25e670f af4de348 f9757e9d c51450c0 3c0ed546
        995c4de3 c7b3c1f3 bf045115 1ad3edda dc6151fb cede8870 4b86474d 9ce49aee
        6cf50bf0 ac21d09c 537b72b3 26c2d265 61020293 c23fc366 71366e28 db397b0e
        3abae05b 9b58cba6
    """.split()),
    "06": ("權力與階級", """
        ee077406 0e6fd49d eef992a8 e013761b 255ec9aa bd1696fe fbd4e9b7 e32ce12d
        3570f1f3 ecd9b823 20d4f7ec 04a0b2c6 53838d81 45cae577 14ca8722 3fdc6e7d
        6f85521f 9857e3f0 feb20e89 eff55161 b19d706e 27810c93 7a51b59b 6e9888ed
        71f9efac f7409944
    """.split()),
    "07": ("文明與國族", """
        70f3a42d d94529fd b0868636 c83e3706 b40ed798 9f402d88 24e575c4 58475dc0
        cd788045 c56d1976 21cf504f c7926310 fafaa5e0 c44df672 f385d2c5 68447d39
        d4989c29 8b077aba d1b41cd7 02f465a7 a192ae30 a06d6c4e 9b5c353c
    """.split()),
    "08": ("自我與信仰", """
        6549a5eb 94d2e802 ce0e4c3c 8d274df0 08df3338 10940689 38c9ef3d 15ae470f
        adda9760 2b28f513 5fc89261 0c8959f4 8acc3dc0 7744f71c 6e434324 b74fa35e
        a914f015 29be2081 f157028c eb2c8093 ea5055a0 a8b528d2 cc061d61 55615a49
        bb1cb7ed b4d4dec9
    """.split()),
    "09": ("性別與身體", """
        c426b2d5 5d5f249c b3cd381b dc6903d4 dbd6700a 144e6c01 c4ceac3c 0aa1fccb
        27a809f5 538df7bf c01ab4fb 71c76046 e52b7d93 b672a156 eb21c183 11392a42
        ea931e05 40b6725d 62646294 b905dbcc eb06bd0d 5efdf9c5 64aa4821
    """.split()),
    "10": ("愛與親密關係", """
        aaeeface e2ab7212 1d0e9702 27e91c5c 4bd8f4b5 a6bb224f e67426fc 3433b8cc
        644c8c5d 5af265ab 8a432b1b 3722c162 016f036c ce4c4dba d0319107 7e99b4e9
        6632ec30 53c84e40 75c98051 5d5bcb3d 6b35b65c 1e0fa5bd 91ce8f54 5444d57c
        70f78da6 727995c0 4ed3ec33
    """.split()),
    "11": ("記憶與告別", """
        59b23140 333ddcb8 98662fce 9aa4be16 2e6729aa c9b9ef7f 045c062c db158886
        11fd28ec 409952a5 96996277 243414ee 853f1e20 cfc642ab b168ceb6 1dcdd033
        8859f97c d00ff4a0 c3aecb90 ff587d2d fbd4cae3 7e128253 79cb7266 dc98abf4
        a27ef7c6 5914c78c fa4f8e06 564e62bf 1e24d9a5 2c97fb80
    """.split()),
    "12": ("犯罪與抉擇", """
        f1052444 eae590e6 65996132 e2760d17 7f3ade04 55615f0f bcdd5c16 b6bd6df4
        c63e9d3f 7e47b232 e74c67cf 5fdc5897 dc3259a6 9aa5adc0 9a68d92e a4ca7eff
        52e6bbd0 9b64e2e7 57589297 3c6a80ca a432ce75 ac07921f b125de17 1a6e1286
        62739521 cbc8a377 b9e71235 af5041af d79e9c7c
    """.split()),
    "13": ("童話與成長上", """
        f0dc2543 7ed6e168 07b05eb5 5e11410c a4e69a2e 055e86ae 06961bc2 0fa30027
        70eb945f 3c2b10c8 7ec9cf80 6ca3c209 3f45e201 c51ab9a3 944aac31 f962dfac
        4305bb2f 027b775c 83bcd077 e60e12ee a4668884 bd482392
    """.split()),
    "14": ("童話與成長下", """
        c19044e4 74e3c273 b7279bd3 49462a83 cbebcc45 6542771d 92a3bc17 0c71555f
        b0a3ea2a 5ace6fed 49fe40ad 85e03756 4b40c795 3570e7c6 24c33842 e3706523
        e069856a ec2bfcc9 ab59ace9 04821daf f01c93b6 7c6b7c0c
    """.split()),
    "15": ("戰爭與荒野", """
        854980e4 b30d3b9f b8eb293d f06a8507 1601a326 e4ad94fb 08f32b06 d9d3001a
        6018c751 1eae6b1a 863af089 9da84ace bb5c11ba 38026b9d 4656d6ef cbffc5f0
        ae5fad8b 94ea8190 f2980701 27e8c015 a8ec4f22 676a0f14 bcc2eaa8 e85872ac
    """.split()),
    "16": ("紀錄片", """
        02b87213 e11d46ac 64a653e2 86f772ed d6445699 dc67bfb2 13c98275 ea84d316
        a7858bf3 54763bf2 4b3746cb 09edc24f 3fc4982a 24f0e796 0d54331c 5a3bfbbc
        e52e8673 c4665e79
    """.split()),
}

GROUP = {key: code for code, (_, ids) in BATCHES.items() for key in ids}
