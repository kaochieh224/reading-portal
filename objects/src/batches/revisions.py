"""Approved assembly overrides retain the original theme and catalogue order."""

ROUNDS = {
    "01": "6c08bca8 71366e28 6430c285 26c2d265 c44df672 24e575c4 08df3338 fbd4cae3 1dcdd033 b4d4dec9 b74fa35e eb21c183 a4ca7eff f0dc2543 b7279bd3 94ea8190 a8ec4f22".split(),
    "02": "f1052444 ee077406 81e77b75 ee6a022d 1bdf8f08 e2ab7212 7ed6e168 86701f98 854980e4 2dba8aa6 72dd47d8 de57d467 c83e3706 b3cd381b dbd6700a 644c8c5d ea7fc5f6 7f3ade04 144e6c01 944d93f4".split(),
    "03": "a25e670f 58475dc0 e013761b b8eb293d 995cb44b 5af265ab 10940689 246b3595 3aa77ba6 8a432b1b 0fa30027 70eb945f 6f2e6fc3 bd1696fe fbd4e9b7 3722c162 c56d1976 15ae470f 741fab95 eb77f025".split(),
    "04": "6ca3c209 5fc89261 3f45e201 abfcdfbb 4305bb2f 83bcd077 b1c54378 6018c751 96074e19 bd482392 243414ee 853f1e20 04a0b2c6 27a809f5 4493404e 1eae6b1a c01ab4fb 7744f71c b168ceb6 995c4de3".split(),
    "05": "e74c67cf 45cae577 edd26142 bb5c11ba 84448f02 cb8b6fb4 b0a3ea2a 9aa5adc0 8859f97c d306f5eb 49fe40ad 154353ac 30ce4180 021fc6d0 4b40c795 9857e3f0 ae5fad8b ea5055a0 feb20e89 79cb7266".split(),
    "06": "6cf50bf0 eff55161 f2980701 a27ef7c6 b125de17 d4989c29 537b72b3 d1b41cd7 02f465a7 a3bcf810 a6d3e680 f1a02fa9 62739521 a192ae30 efb875b7 676a0f14 71f9efac db397b0e 564e62bf 1f77c355 2c97fb80 d79e9c7c".split(),
}
RELEASED = 1
ROUND = {key: code for code, keys in ROUNDS.items() if int(code) <= RELEASED for key in keys}
