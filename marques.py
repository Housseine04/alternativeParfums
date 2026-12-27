"""Marque de chaque référence. « ? » : marque probable, déduite du nom sans certitude."""
ALIAS = {
    "Yves Saint Laurent": "ysl", "Jean Paul Gaultier": "jpg", "Dolce & Gabbana": "d&g dg dolce et gabbana",
    "Maison Francis Kurkdjian": "mfk", "Calvin Klein": "ck", "Louis Vuitton": "lv vuitton",
    "Parfums de Marly": "pdm", "Tom Ford": "tf", "Rabanne": "paco rabanne", "Mugler": "thierry mugler",
    "Dior": "christian dior", "Armani": "giorgio emporio", "Hugo Boss": "boss", "Kilian": "by kilian",
    "Viktor & Rolf": "viktor et rolf", "Zadig & Voltaire": "zadig et voltaire", "DKNY": "donna karan",
}
_TABLE = """
Loewe: 2 12 21 89 105 121 128? 147? 231 232 2013
Carolina Herrera: 3 4 5 11 55 70 79 102 164 187 242 246 1057 1063 1081 1104 2003
Dolce & Gabbana: 6 38 50 53 87 88 158 220? 243 1018 1089 2023
Rabanne: 7 10 16 69 72 81 174 204 216 230 233 742 1014 1036 1072 1095 2004 2012 2016 2021
Dior: 8 48 54 63 113 133 143 148 155 184 222 229 413? 420 506 550 551 552 554 705 709 756 757 761 1015 1033 1096 2010
Armani: 9? 25 27 33 71 99 127? 134 136 159 209 234 1000 1013 1044 1113 2022
Rochas: 13 94
Diesel: 14 15 227 1077
Chanel: 17 18 73 85 106 126 142 199 200 203 1070 1073
Gucci: 19 66 138 154 171 714 1006 1039 1080
Hugo Boss: 20 22 23 24 151 188 190 217 223 1041 2018 2030
Jean Paul Gaultier: 28 198 226 248 617 741 1038 1087 1111 2002 2005 2027
Issey Miyake: 29 109 1056 2009? 2029
Calvin Klein: 30 37 58 114 207 1040 2006
Adolfo Dominguez: 31 49 1011?
Yves Saint Laurent: 32? 34 45 84 103 104 115 167 189 212 236 753 766 1031 2015
Mugler: 36 65 91 153? 238 1001? 1048 1058 1090
Hermès: 39 173 414 421 519 563 584 704 1054 1100
Nikos: 43
Lacoste: 46? 2001
Nina Ricci: 51 195 1059 1060 1099
DKNY: 52
Cacharel: 56 101 111 156 1009 1061 1105
Chloé: 57 117 1010 1030
Kenzo: 62 90 1005?
Lancôme: 67 82 93 130 139 140 182 1029 1098 1101
Lolita Lempicka: 74
Narciso Rodriguez: 76 144? 168 621 1019 1027 1086 1115
Guerlain: 80 609 612 615 760 762 763 764 765 1003
Bvlgari: 83 125 177 215 239?
Clinique: 95 112
Roberto Cavalli: 108 145? 208
Prada: 116 123 249? 618 619 744 1075 1084
Estée Lauder: 118
Elie Saab: 120? 1028
Escada: 124 176 183 194 197 1025 1042
Givenchy: 129 161 181 219 244? 247? 1020 1045
Ralph Lauren: 131 202 210 2007
Versace: 146 172 224 620 715 1085
Burberry: 160 169 1074 1088 2008
Sisley: 165 611
Viktor & Rolf: 166 214 1022
Acqua di Parma: 178
Marc Jacobs: 180 186 1047
Cartier: 185 193 218
Tom Ford: 196 531 532 549 553 558 711 728 737 740 748 754 755 759 1002 1016 1023 1032 1037 1062
Abercrombie & Fitch: 205
Davidoff: 206
Valentino: 221 1046 1083
Azzaro: 225 240 1026
Creed: 228 245 555 729 1008 7001
Zadig & Voltaire: 235 1004 1102
Montblanc: 237 2011
Jesus Del Pozo: 241
Parfums de Marly: 416 417 418 525 526 548 564 565 566 727
Chopard: 419
Profumum Roma: 507
Mancera: 415? 520 521 522 523 524 557
Montale: 527 528 529 560 562 567 730
Byredo: 533 706
Kilian: 534 535 536 537 538 539 540 541 542 543 544 545 546 719? 733 747
Roja Parfums: 556
Louis Vuitton: 559 578 721 1034 1055 1076 7000
Maison Francis Kurkdjian: 561 726 734 758 1035
Orto Parisi: 570 7010
Boadicea the Victorious: 576 586
Balenciaga: 579
Giardini di Toscana: 590 8010
Jo Malone: 701 1007
Xerjoff: 702 703 712 713 752 7006
Nishane: 707
The Spirit of Dubai: 708?
Lorenzo Villoresi: 710
Diptyque: 716 1065 1069
Penhaligon's: 717 731 732 746 749
Nicolaï: 718 720
Nasomatto: 722 1021
Essential Parfums: 723
Vertus: 725
Victoria's Secret: 735 750
Sospiro: 736
Unique'e Luxury: 738 751
Le Labo: 739 1064 1066 1067 1068
Amouage: 743
Juicy Couture: 1012
Miu Miu: 1024
Shiseido: 1053
Kayali: 8001 8002 8004 8013
Jimmy Choo: 8003
"""
MARQUES = {}
for line in _TABLE.strip().splitlines():
    brand, refs = line.split(": ")
    for r in refs.split():
        if r.rstrip("?") in MARQUES:
            raise SystemExit(f"référence {r} en double")
        MARQUES[r.rstrip("?")] = (brand, r.endswith("?"))
