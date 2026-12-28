"""Schițe SVG pentru activități (64x64)."""

ICONS = {
 "pin": "<path d=\"M32 58s-16-18-16-30a16 16 0 0 1 32 0c0 12-16 30-16 30z\" fill=\"#cf2a2e\"/><circle cx=\"32\" cy=\"28\" r=\"6\" fill=\"#fff\"/>",
 "plane": "<path d=\"M6 56h52\"/><g fill=\"#cf2a2e\" stroke=\"none\"><path d=\"M10 39l6-1 30-9c4-1 8-1 9 1s-1 3-5 4l-32 9h-6z\"/><path d=\"M27 34l-5-15h5l14 12z\"/><path d=\"M10 39l-3-10h4l6 8z\"/><path d=\"M28 39l-2 9h4l8-11z\" opacity=\".75\"/></g>",
 "train": "<rect x=\"18\" y=\"8\" width=\"28\" height=\"40\" rx=\"7\"/><rect x=\"23\" y=\"14\" width=\"18\" height=\"11\" rx=\"2\" fill=\"#b9dbe6\"/><path d=\"M18 31h28\"/><circle cx=\"25\" cy=\"39\" r=\"2.5\" fill=\"#cf2a2e\" stroke=\"none\"/><circle cx=\"39\" cy=\"39\" r=\"2.5\" fill=\"#cf2a2e\" stroke=\"none\"/><path d=\"M22 48l-6 8M42 48l6 8M12 56h40\"/>",
 "locker": "<rect x=\"12\" y=\"8\" width=\"40\" height=\"48\" rx=\"2\"/><path d=\"M32 8v48M12 24h40M12 40h40\"/><path d=\"M27 14v5M47 14v5M27 30v5M47 30v5M27 46v5\"/><rect x=\"38\" y=\"45\" width=\"10\" height=\"7\" fill=\"#cf2a2e\" stroke=\"none\"/>",
 "gate": "<path d=\"M4 20q28-12 56 0l-4 3H8z\" fill=\"#cf2a2e\"/><path d=\"M9 31q23-8 46 0\"/><path d=\"M17 23v33M47 23v33M17 38h30\"/><rect x=\"27\" y=\"25\" width=\"10\" height=\"7\" fill=\"#cf2a2e\" stroke=\"none\"/><path d=\"M24 38v3M40 38v3\"/><ellipse cx=\"24\" cy=\"45\" rx=\"3.5\" ry=\"4.5\" fill=\"#cf2a2e\" stroke=\"none\"/><ellipse cx=\"40\" cy=\"45\" rx=\"3.5\" ry=\"4.5\" fill=\"#cf2a2e\" stroke=\"none\"/><path d=\"M8 56h48\"/>",
 "bag": "<rect x=\"14\" y=\"20\" width=\"36\" height=\"30\" rx=\"4\"/><path d=\"M26 20v-7h12v7M24 20v30M40 20v30\"/><circle cx=\"20\" cy=\"54\" r=\"2.5\"/><circle cx=\"44\" cy=\"54\" r=\"2.5\"/>",
 "house": "<path d=\"M10 56V22h44v34\"/><path d=\"M8 22h48M8 17h48v5\"/><rect x=\"15\" y=\"27\" width=\"9\" height=\"11\" fill=\"#b9dbe6\"/><rect x=\"40\" y=\"27\" width=\"9\" height=\"11\" fill=\"#b9dbe6\"/><rect x=\"27\" y=\"40\" width=\"10\" height=\"16\" fill=\"#cf2a2e\"/><path d=\"M10 44h12M42 44h12M10 50h12M42 50h12M16 44v6M48 44v6\" stroke-width=\"1.2\"/>",
 "lantern": "<path d=\"M4 12q28 14 56 0\"/><path d=\"M14 16v4M32 19v4M50 16v4\"/><ellipse cx=\"14\" cy=\"28\" rx=\"6\" ry=\"8\" fill=\"#cf2a2e\"/><ellipse cx=\"32\" cy=\"31\" rx=\"6\" ry=\"8\" fill=\"#cf2a2e\"/><ellipse cx=\"50\" cy=\"28\" rx=\"6\" ry=\"8\" fill=\"#cf2a2e\"/><path d=\"M14 36v5M32 39v5M50 36v5M10 28h8M28 31h8M46 28h8\" stroke-width=\"1.2\"/><path d=\"M8 56h48\"/>",
 "wheel": "<circle cx=\"32\" cy=\"27\" r=\"19\"/><path d=\"M32 8v38M13 27h38M18.5 13.5l27 27M45.5 13.5l-27 27\" stroke-width=\"1.2\"/><path d=\"M32 27l-12 29M32 27l12 29M12 56h40\"/><g fill=\"#cf2a2e\" stroke=\"none\"><circle cx=\"32\" cy=\"8\" r=\"3\"/><circle cx=\"51\" cy=\"27\" r=\"3\"/><circle cx=\"13\" cy=\"27\" r=\"3\"/><circle cx=\"45.5\" cy=\"13.5\" r=\"3\"/><circle cx=\"18.5\" cy=\"13.5\" r=\"3\"/><circle cx=\"45.5\" cy=\"40.5\" r=\"3\"/><circle cx=\"18.5\" cy=\"40.5\" r=\"3\"/></g>",
 "museum": "<path d=\"M14 18h36v-6H14z\" fill=\"#b9dbe6\"/><path d=\"M8 18h48v6H8z\"/><path d=\"M12 24v26M20 24v26M28 24v26M36 24v26M44 24v26M52 24v26\"/><path d=\"M8 50h48M5 55h54\"/>",
 "villa": "<rect x=\"8\" y=\"20\" width=\"48\" height=\"36\"/><path d=\"M6 20h52M8 15h48M8 38h48\"/><path d=\"M11 15v5M17 15v5M23 15v5M29 15v5M35 15v5M41 15v5M47 15v5M53 15v5\" stroke-width=\"1\"/><path d=\"M25 22v14M30 22v14M34 22v14M39 22v14\" stroke=\"#cf2a2e\"/><rect x=\"12\" y=\"25\" width=\"6\" height=\"9\" fill=\"#b9dbe6\"/><rect x=\"46\" y=\"25\" width=\"6\" height=\"9\" fill=\"#b9dbe6\"/><rect x=\"12\" y=\"43\" width=\"6\" height=\"9\" fill=\"#b9dbe6\"/><rect x=\"46\" y=\"43\" width=\"6\" height=\"9\" fill=\"#b9dbe6\"/><rect x=\"28\" y=\"43\" width=\"8\" height=\"13\" fill=\"#cf2a2e\"/>",
 "park": "<path d=\"M2 58q30-40 60 0z\" fill=\"#b9dbe6\" fill-opacity=\".45\"/><rect x=\"26\" y=\"28\" width=\"12\" height=\"10\"/><path d=\"M26 28a6 6 0 0 1 12 0\" fill=\"#cf2a2e\"/><path d=\"M32 22v-4\"/><circle cx=\"14\" cy=\"36\" r=\"6\"/><path d=\"M14 42v4\"/><circle cx=\"50\" cy=\"36\" r=\"6\"/><path d=\"M50 42v4\"/>",
 "dome": "<path d=\"M14 22h36v14H14z\" fill=\"#b9dbe6\" stroke=\"none\"/><path d=\"M14 22q4.5-3 9 0t9 0 9 0 9 0\"/><path d=\"M2 30h12M50 30h12\"/><path d=\"M14 36q18 4 36 0\" stroke-width=\"1.2\"/><path d=\"M4 30v-6h8v6\" /><path d=\"M3 24q5-8 10 0z\" fill=\"#b9dbe6\"/><path d=\"M52 30v-6h8v6\"/><path d=\"M51 24q5-8 10 0z\" fill=\"#b9dbe6\"/><path d=\"M6 30v14M10 30v10M54 30v10M58 30v14\" stroke-width=\"1.4\"/><path d=\"M10 40h44a5 5 0 0 1 0 10H10a5 5 0 0 1 0-10z\"/><path d=\"M16 40v10M22 40v10M28 40v10M34 40v10M40 40v10M46 40v10\" stroke=\"#cf2a2e\" stroke-width=\"1.4\"/><path d=\"M6 44h4M54 44h4\" stroke-width=\"1.4\"/><path d=\"M2 58h60\" stroke-width=\"1\" stroke-dasharray=\"2 3\"/>",
 "sky": "<path d=\"M23 58l-5-40q14-8 28 0l-5 40z\"/><path d=\"M18 18q14-8 28 0l-1 9q-13-6-26 0z\" fill=\"#b9dbe6\"/><path d=\"M22 34h20M23 42h18M24 50h16\" stroke-width=\"1.2\"/><path d=\"M8 58h48\"/>",
 "palace": "<rect x=\"6\" y=\"26\" width=\"52\" height=\"28\"/><path d=\"M4 26h56M6 22h52v4\"/><path d=\"M24 22v-5h16v5\"/><path d=\"M32 17V7\"/><path d=\"M32 7h9v5h-9z\" fill=\"#cf2a2e\"/><path d=\"M27 34v20M31 34v20M35 34v20M39 34v20\"/><g fill=\"#b9dbe6\"><rect x=\"10\" y=\"31\" width=\"5\" height=\"7\"/><rect x=\"18\" y=\"31\" width=\"5\" height=\"7\"/><rect x=\"43\" y=\"31\" width=\"5\" height=\"7\"/><rect x=\"51\" y=\"31\" width=\"5\" height=\"7\"/><rect x=\"10\" y=\"43\" width=\"5\" height=\"7\"/><rect x=\"18\" y=\"43\" width=\"5\" height=\"7\"/><rect x=\"43\" y=\"43\" width=\"5\" height=\"7\"/><rect x=\"51\" y=\"43\" width=\"5\" height=\"7\"/></g><path d=\"M2 58h60\"/>",
 "lake": "<ellipse cx=\"32\" cy=\"46\" rx=\"28\" ry=\"10\" fill=\"#b9dbe6\"/><path d=\"M8 44q24-14 48 0\"/><path d=\"M14 40v5M22 36v6M32 34v7M42 36v6M50 40v5\" stroke-width=\"1.2\"/><circle cx=\"14\" cy=\"20\" r=\"7\"/><path d=\"M14 27v8\"/><circle cx=\"50\" cy=\"18\" r=\"8\"/><path d=\"M50 26v8\"/><path d=\"M28 52q3-3 6 0\" stroke=\"#cf2a2e\"/>",
 "column": "<path d=\"M30 44V15h4v29\"/><path d=\"M27 15h10\"/><circle cx=\"32\" cy=\"9\" r=\"2.6\" fill=\"#cf2a2e\" stroke=\"none\"/><path d=\"M32 11.5V15\"/><rect x=\"24\" y=\"44\" width=\"16\" height=\"9\"/><path d=\"M16 53h32M12 58h40\"/><path d=\"M8 53v-4l3-3h5l2 3v4M46 53v-4l3-3h5l2 3v4\" fill=\"#cf2a2e\"/>",
 "bigben": "<path d=\"M22 58V22h16v36\"/><path d=\"M22 22l10-15 10 15\"/><path d=\"M32 7V2\"/><circle cx=\"30\" cy=\"30\" r=\"5.5\" fill=\"#b9dbe6\"/><path d=\"M30 30v-3.5M30 30l2.5 1.5\" stroke=\"#cf2a2e\"/><path d=\"M26 40h8M26 48h8\" stroke-width=\"1.2\"/><path d=\"M38 40h22v18H38\"/><path d=\"M44 40v-4M50 40v-4M56 40v-4\"/><path d=\"M42 46v6M48 46v6M54 46v6\" stroke-width=\"1.2\"/><path d=\"M2 58h60\"/>",
 "towers": "<path d=\"M26 54V16h12v38\"/><path d=\"M26 16l6-6 6 6z\" fill=\"#cf2a2e\"/><path d=\"M32 10V5\"/><rect x=\"9\" y=\"30\" width=\"13\" height=\"24\"/><rect x=\"42\" y=\"24\" width=\"13\" height=\"30\"/><path d=\"M29 22v28M35 22v28M13 34v16M18 34v16M46 30v20M51 30v20\" stroke-width=\"1\"/><path d=\"M2 54h60v6H2z\" fill=\"#b9dbe6\"/>",
 "fireworks": "<g stroke=\"#cf2a2e\"><path d=\"M20 20l0-9M20 20l8-4M20 20l8 5M20 20l0 9M20 20l-8 5M20 20l-8-4M20 20l6-7M20 20l-6-7\"/></g><g stroke=\"#0f6f7c\"><path d=\"M44 14v-7M44 14l6-4M44 14l7 2M44 14l4 6M44 14l-4 6M44 14l-7 2M44 14l-6-4\"/></g><circle cx=\"50\" cy=\"44\" r=\"12\"/><path d=\"M50 32v24M38 44h24M41.5 35.5l17 17M58.5 35.5l-17 17\" stroke-width=\"1\"/><path d=\"M2 52h60v8H2z\" fill=\"#b9dbe6\"/><path d=\"M8 52v-8h8v8M20 52v-12h6v12\" stroke-width=\"1.4\"/>",
 "market": "<path d=\"M6 56V30h52v26\"/><path d=\"M4 30q28-24 56 0\" fill=\"#b9dbe6\"/><path d=\"M14 30q18-18 36 0M32 12v18M18 22l4 8M46 22l-4 8\" stroke-width=\"1.2\"/><path d=\"M14 56V40a4 4 0 0 1 8 0v16M28 56V40a4 4 0 0 1 8 0v16M42 56V40a4 4 0 0 1 8 0v16\"/><path d=\"M2 56h60\"/><path d=\"M10 36h44\" stroke=\"#cf2a2e\"/>",
 "bm": "<path d=\"M6 24L32 10l26 14z\" fill=\"#b9dbe6\"/><path d=\"M6 24h52v4H6z\"/><path d=\"M11 28v22M19 28v22M27 28v22M37 28v22M45 28v22M53 28v22\"/><path d=\"M6 50h52M3 55h58\"/><circle cx=\"32\" cy=\"19\" r=\"2.5\" fill=\"#cf2a2e\" stroke=\"none\"/>",
 "regent": "<path d=\"M2 56q30-14 60 0\"/><path d=\"M4 50V22q28-10 56 0v28\"/><path d=\"M4 32q28-10 56 0M4 42q28-10 56 0\" stroke-width=\"1.2\"/><path d=\"M12 22v28M24 18v28M40 18v28M52 22v28\" stroke-width=\"1.2\"/><g fill=\"#cf2a2e\" stroke=\"none\"><circle cx=\"18\" cy=\"10\" r=\"2\"/><circle cx=\"32\" cy=\"7\" r=\"2.5\"/><circle cx=\"46\" cy=\"10\" r=\"2\"/></g><path d=\"M4 12q28-10 56 0\" stroke=\"#cf2a2e\" stroke-width=\"1.2\"/>",
 "camera": "<rect x=\"8\" y=\"20\" width=\"48\" height=\"32\" rx=\"5\"/><path d=\"M22 20l4-7h12l4 7\"/><circle cx=\"32\" cy=\"36\" r=\"10\" fill=\"#b9dbe6\"/><circle cx=\"32\" cy=\"36\" r=\"4\" fill=\"#cf2a2e\" stroke=\"none\"/><rect x=\"45\" y=\"25\" width=\"6\" height=\"4\" fill=\"#cf2a2e\" stroke=\"none\"/>",
 "clock": "<circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"#b9dbe6\"/><circle cx=\"32\" cy=\"32\" r=\"22\"/><path d=\"M32 16v16l10 6\" stroke=\"#cf2a2e\" stroke-width=\"3\"/><path d=\"M32 12v3M32 49v3M12 32h3M49 32h3\"/>"
}

ICON_NAMES = {
 "pin": "Loc (generic)",
 "plane": "Avion",
 "train": "Tren / metrou",
 "locker": "Lockere",
 "gate": "Chinatown",
 "bag": "Bagaje",
 "house": "Cazare",
 "lantern": "Felinare",
 "wheel": "Roată / Winter Wonderland",
 "museum": "Muzeu (colonadă)",
 "villa": "Queen's House",
 "park": "Parc",
 "dome": "Tunel",
 "sky": "Sky Garden",
 "palace": "Palat",
 "lake": "Lac / parc",
 "column": "Coloană / piață",
 "bigben": "Big Ben",
 "towers": "Zgârie-nori",
 "fireworks": "Artificii",
 "market": "Piață acoperită",
 "bm": "British Museum",
 "regent": "Stradă cu lumini",
 "camera": "Foto",
 "clock": "Ceasuri"
}


def svg(name, size=56):
    inner = ICONS.get(name) or ICONS["pin"]
    return (f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" fill="none" stroke="#15171c" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')
