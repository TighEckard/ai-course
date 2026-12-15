"""Hats: ribbed beanie, chunky beanie, bucket hat."""
import svg as V

PATTERNS = [
    # ------------------------------------------------------------------ 1
    dict(
        slug="oatmilk-ribbed-beanie",
        name="Oatmilk Ribbed Beanie",
        seo_title="Oatmilk Ribbed Beanie: Free Easy Crochet Hat Pattern",
        meta="A free, beginner-friendly crochet beanie in half double crochet. Worked flat, seamed and gathered; "
             "written out row by row in 4 sizes from baby to adult large.",
        kicker="free crochet beanie pattern",
        level="beginner",
        iso_time="PT3H",
        cats=["hats", "beginner"],
        card_meta="worsted · 4 sizes",
        dek="a stretchy ribbed beanie worked flat in half double crochet through the back loops, then seamed and "
            "gathered at the top; four sizes, baby to adult large.",
        about=[
            "If you can chain and make a half double crochet, you can make this hat. There are no rounds to count "
            "and no increases: you crochet one rectangle, sew it into a tube and pull the top closed. Working into "
            "the back loops is what turns plain rows into the soft vertical ribs that stretch to fit.",
            "Because the rows run up the hat, sizing is easy to change. Add rows for a bigger head, or add stitches "
            "to the starting chain for a slouchier fit or a folded brim.",
        ],
        facts=[
            ("skill level", "beginner; chain, half double crochet and a little seaming"),
            ("finished size", "15 [17.5, 19, 20.5] in around, unstretched; 6.5 [7.5, 8.5, 9] in tall"),
            ("hook", "5.5mm (US I-9)"),
            ("yarn", "worsted weight (#4), about 120 [150, 185, 215] yd; soft acrylic, wool or a blend"),
            ("gauge", "14 hdc and 11 rows = 4 in (10 cm), working in the back loops"),
            ("you'll need", "tapestry needle, scissors, a pom-pom if you like one"),
        ],
        sizes=dict(
            cols=["size", "fits head", "hat around", "height", "chain", "rows", "yarn"],
            rows=[
                ["baby (6–12 months)", "16–18 in", "15 in", "6.5 in", "25", "41", "120 yd"],
                ["child", "19–20 in", "17.5 in", "7.5 in", "28", "48", "150 yd"],
                ["adult s/m", "21–22 in", "19 in", "8.5 in", "32", "52", "185 yd"],
                ["adult l", "22.5–24 in", "20.5 in", "9 in", "34", "56", "215 yd"],
            ],
            note="Numbers in the pattern are written baby [child, adult s/m, adult l]. Pick the size that is about "
                 "2 in smaller than the head; the ribbing stretches, and a snug hat stays on.",
        ),
        abbr=[("ch", "chain"), ("hdc", "half double crochet"), ("blo", "back loop only"),
              ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "The ch 1 at the start of each row is a turning chain and does not count as a stitch.",
            "Work every hdc into the back loop only, the loop furthest from you. That is what makes the ribs.",
            "Count your stitches every few rows. Losing the last stitch of a row is the most common slip, and it "
            "makes the hat lean.",
            "The two edges made by the ends of your rows become the brim and the crown. Use the tidier one for the brim.",
        ],
        sections=[
            dict(h="body", lines=[
                "Ch 25 [28, 32, 34].",
                "Row 1: Hdc in the 3rd ch from the hook and in each ch across. The 2 skipped chains do not count as "
                "a stitch. {23 [26, 30, 32] sts}",
                "Row 2: Ch 1, turn. Hdc in the back loop of each st across. {23 [26, 30, 32] sts}",
                "Rows 3–41 [48, 52, 56]: Repeat row 2.",
            ], tip="Before the last few rows, wrap the piece around the head it's for. The two short ends should "
                   "just meet with a little stretch. Add or take away rows in pairs until they do."),
            dict(h="seam", lines=[
                "Fold the piece in half so row 1 lines up with the last row, with the side you want on the outside "
                "facing in.",
                "Sl st the two edges together through both layers, working into the back loop of each st of the "
                "last row and the matching loop of the foundation chain. {23 [26, 30, 32] sl sts}",
                "Fasten off and turn the hat right side out.",
            ]),
            dict(h="crown", lines=[
                "Cut a 24 in length of yarn and thread it onto the tapestry needle.",
                "Weave the needle in and out along the top edge, catching the end of every other row, all the way "
                "around.",
                "Pull the yarn tight to close the top. Go around once more for strength, then pass the needle "
                "through the centre to the inside and knot it firmly.",
                "Weave in all the ends. Add a pom-pom to the crown if you like.",
            ], tip="If a small hole stays open at the top, stitch across it two or three times from the inside."),
        ],
        extras=[dict(id="make-it-yours", title="make it yours", paras=[
            "**Stripes.** Change colour every 2 rows for thin vertical stripes, or every 6 rows for bold ones. "
            "Carry the colour you're not using up the crown edge, where the gathering hides it.",
            "**Folded brim.** Add 7 stitches to the chain, about 2 in of extra height, and fold the brim up when the "
            "hat is done.",
            "**Slouchy.** Add 10 to 14 stitches to the chain for 3 to 4 in of extra height, and gather the crown "
            "the same way.",
        ])],
        faq=[
            ("Is this a good first crochet hat?",
             "Yes. It uses one stitch, half double crochet, worked in rows, so there are no rounds to join and no "
             "increases to count. If you keep the same number of stitches in every row, the hat comes out right."),
            ("What size should I make?",
             "Measure around the head just above the ears and choose the size whose 'hat around' number is about "
             "1.5 to 2.5 in smaller. Back loop ribbing stretches a lot, so a hat that looks small flat will fit."),
            ("Can I use a different yarn?",
             "Any worsted weight (#4) yarn works. Crochet a small swatch first: if you get more than 14 stitches "
             "in 4 in, go up a hook size; if you get fewer, go down one. You can also add or remove rows until it fits."),
            ("Why is my rectangle slanting?",
             "A stitch is being lost or added at the end of some rows. Count each row; the last stitch sits right "
             "under the turning chain of the row below and is easy to miss."),
            ("How long does it take?",
             "Most people finish an adult size in 2 to 4 hours. The baby size takes about an hour."),
        ],
        related=["marshmallow-chunky-beanie", "sunday-bucket-hat", "snowdrop-twist-ear-warmer"],
        supplies=["worsted weight yarn, about 185 yd for adult s/m"],
        tools=["5.5mm (US I-9) crochet hook", "tapestry needle", "scissors"],
        yield_="1 beanie",
        alt="Drawing of the Oatmilk Ribbed Beanie, a pink ribbed crochet hat, marked 9.5 in wide and 8.5 in tall",
        svg=lambda: V.beanie(w_label="9.5 in flat", h_label="8.5 in", caption="schematic · adult s/m"),
        cta_title="made one? show the club",
        cta_text="post your beanie in the cozy crochet club app, keep a row counter going for the next one and "
                 "save this pattern to your library; it's free.",
    ),
    # ------------------------------------------------------------------ 2
    dict(
        slug="marshmallow-chunky-beanie",
        name="Marshmallow Chunky Beanie",
        seo_title="Marshmallow Chunky Beanie: Free Crochet Hat Pattern",
        meta="Free chunky crochet beanie pattern in super bulky yarn. Worked top down in rounds with a knit-look "
             "body and a ribbed brim; 3 sizes, done in about an hour.",
        kicker="free chunky crochet hat pattern",
        level="easy",
        iso_time="PT1H30M",
        cats=["hats"],
        card_meta="super bulky · 3 sizes",
        dek="a quick, squishy beanie in super bulky yarn, worked from the top down in joined rounds, with a "
            "knit-look body, a ribbed brim and a big pom-pom.",
        about=[
            "This is the hat to make when you want something finished tonight. Super bulky yarn and a 9mm hook make "
            "every round fast, and the body is worked into the third loop of each half double crochet. That pushes "
            "the top loops forward into rows of little V's that look knitted.",
            "It's worked top down, so you can try it on as you go and stop when it reaches your ears. The brim is "
            "two rounds of front and back post stitches for a stretchy rib.",
        ],
        facts=[
            ("skill level", "easy; magic ring, increases, third loop, post stitches"),
            ("finished size", "18 [20, 22] in around; about 7.25 [8.25, 9.25] in tall, not counting the pom-pom"),
            ("hook", "9mm (US M/N-13)"),
            ("yarn", "super bulky (#6), about 75 [90, 115] yd, plus 15 yd for a yarn pom-pom"),
            ("gauge", "8 hdc and 6 rounds = 4 in (10 cm) in the knit-look body"),
            ("you'll need", "stitch marker, tapestry needle, a 3 to 4 in pom-pom"),
        ],
        sizes=dict(
            cols=["size", "fits head", "hat around", "height", "crown ends at", "body rounds"],
            rows=[
                ["child", "19–20 in", "18 in", "7.25 in", "36 sts", "4"],
                ["adult s/m", "21–22 in", "20 in", "8.25 in", "40 sts", "5"],
                ["adult l", "22.5–24 in", "22 in", "9.25 in", "44 sts", "6"],
            ],
            note="Numbers in the pattern are written child [adult s/m, adult l].",
        ),
        abbr=[("mr", "magic ring"), ("ch", "chain"), ("hdc", "half double crochet"),
              ("inc", "2 hdc in the same st"), ("fpdc", "front post double crochet"),
              ("bpdc", "back post double crochet"), ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "Rounds are joined with a sl st into the first hdc. The ch 1 at the start of a round does not count as "
            "a stitch; make the first hdc into the same stitch as the join.",
            "Put a marker in the first hdc of each round so the join is easy to find.",
            "The third loop is the horizontal bar below the top two loops, on the back of each hdc. Tip the top "
            "edge of the hat toward you to see it.",
            "Super bulky yarns vary a lot. If your crown comes out wider than the size table, go down a hook size.",
        ],
        sections=[
            dict(h="crown", intro="Work in joined rounds with the right side facing you the whole time.", lines=[
                "Rnd 1: Make a magic ring. Ch 1, 8 hdc in the ring, pull it closed and join with a sl st to the "
                "first hdc. {8 sts}",
                "Rnd 2: Ch 1, 2 hdc in each st around, join. {16 sts}",
                "Rnd 3: Ch 1, *hdc in next st, 2 hdc in next st* around, join. {24 sts}",
                "Rnd 4: Ch 1, *hdc in next 2 sts, 2 hdc in next st* around, join. {32 sts}",
                "Rnd 5, child: Ch 1, *hdc in next 7 sts, 2 hdc in next st* around, join. {36 sts}",
                "Rnd 5, adult s/m and l: Ch 1, *hdc in next 3 sts, 2 hdc in next st* around, join. {40 sts}",
                "Rnd 6, adult l only: Ch 1, *hdc in next 9 sts, 2 hdc in next st* around, join. {44 sts}",
            ], tip="Lay the crown flat to check it. It should measure about 5.75 [6.25, 7] in across."),
            dict(h="knit-look body", lines=[
                "**Body rnd:** Ch 1, hdc in the third loop of each st around, join. {36 [40, 44] sts}",
                "Repeat the body round 3 [4, 5] more times, for 4 [5, 6] body rounds in all.",
            ], tip="Try it on now. The last body round should sit about 1.75 in above where you want the brim to end; "
                   "add or skip a round if needed."),
            dict(h="ribbed brim", lines=[
                "**Brim rnd 1:** Ch 2 (does not count as a st), *fpdc around next st, bpdc around next st* around, "
                "join to the first fpdc. {36 [40, 44] sts}",
                "**Brim rnd 2:** Ch 2, *fpdc around the fpdc, bpdc around the bpdc* around, join. {36 [40, 44] sts}",
                "Fasten off and weave in the ends.",
            ], tip="If the brim feels loose, work these two rounds with an 8mm hook."),
            dict(h="pom-pom", lines=[
                "Push the pom-pom's ties through the centre of the crown and knot them on the inside.",
                "For a yarn pom-pom, wrap yarn about 60 times around a 4 in piece of card, tie it tightly around the "
                "middle, cut the loops and trim it round.",
            ]),
        ],
        faq=[
            ("What is the third loop?",
             "Every half double crochet has a horizontal bar on its back, below the two loops you usually work "
             "into. Work into that bar and the top loops roll to the front, making rows of V's that look like "
             "knitting. You'll also see it called the camel stitch."),
            ("Can I use bulky (#5) yarn instead?",
             "Yes, but you'll need more stitches. Keep increasing in the crown, 8 stitches per round, until the "
             "flat circle measures about 6.25 in across for an adult s/m, then work the body until the hat is "
             "8.25 in tall."),
            ("How do I avoid a gap or a seam line at the join?",
             "Join into the top of the first hdc, not into the ch 1, and make the first hdc of the next round in "
             "that same stitch. Pull the slip stitch snug before you chain."),
            ("How long does it take?",
             "About an hour for most people. It's a good last-minute gift."),
            ("Faux fur or yarn pom-pom?",
             "Either works. Faux fur pom-poms with a snap can come off before washing; a yarn pom-pom uses about "
             "15 yd and matches the hat exactly."),
        ],
        related=["oatmilk-ribbed-beanie", "sunday-bucket-hat", "snow-day-chunky-blanket"],
        supplies=["super bulky weight yarn, about 90 yd for adult s/m", "3 to 4 in pom-pom"],
        tools=["9mm (US M/N-13) crochet hook", "stitch marker", "tapestry needle"],
        yield_="1 beanie",
        alt="Drawing of the Marshmallow Chunky Beanie, an oat-coloured chunky crochet hat with a pom-pom, "
            "marked 10 in wide and 8.25 in tall",
        svg=lambda: V.beanie(fill="oat", rib="clay", style="chunky", pom=True, w_label="10 in flat",
                             h_label="8.25 in", caption="schematic · adult s/m", bg="oat"),
        cta_title="one hour, one hat",
        cta_text="share it in the cozy crochet club app when it's done, or save the pattern for later; the app is free.",
    ),
    # ------------------------------------------------------------------ 3
    dict(
        slug="sunday-bucket-hat",
        name="Sunday Bucket Hat",
        seo_title="Sunday Bucket Hat: Free Crochet Bucket Hat Pattern",
        meta="Free crochet bucket hat pattern in single crochet and cotton yarn. Worked top down in a spiral with a "
             "flat crown and a sloped brim; 4 sizes from child to adult large.",
        kicker="free crochet bucket hat pattern",
        level="easy",
        iso_time="PT6H",
        cats=["hats"],
        card_meta="worsted cotton · 4 sizes",
        dek="a structured single crochet bucket hat in cotton, worked from the top down in a spiral; flat crown, "
            "straight sides and a brim that slopes down instead of flopping.",
        about=[
            "Bucket hats look complicated, but this one is single crochet the whole way. The crown is a flat "
            "circle, one round in the back loops makes the crisp fold into the sides, and the brim is a few "
            "spaced-out increase rounds.",
            "Cotton gives the best shape: it holds the brim angle and softens with wear. Everything depends on the "
            "crown, so measure it before you start the sides and the rest will follow.",
        ],
        facts=[
            ("skill level", "easy; magic ring, single crochet in a spiral, increases"),
            ("finished size", "19.5 [21, 22.5, 24] in around the inside; crown 6.2 [6.7, 7.2, 7.6] in across; "
                              "brim about 2.25 in"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4) cotton or cotton blend, about 180 [210, 235, 260] yd"),
            ("gauge", "16 sc and 18 rounds = 4 in (10 cm)"),
            ("you'll need", "stitch marker, tapestry needle"),
        ],
        sizes=dict(
            cols=["size", "fits head", "hat around", "crown rounds", "side rounds", "yarn"],
            rows=[
                ["child", "19–20 in", "19.5 in", "13", "14", "180 yd"],
                ["s", "20.5–21 in", "21 in", "14", "16", "210 yd"],
                ["m", "21.5–22.5 in", "22.5 in", "15", "17", "235 yd"],
                ["l", "23–24 in", "24 in", "16", "18", "260 yd"],
            ],
            note="Numbers in the pattern are written child [s, m, l]. A bucket hat shouldn't stretch to fit; it's "
                 "fine for it to be up to 0.5 in bigger than the head.",
        ),
        abbr=[("mr", "magic ring"), ("sc", "single crochet"), ("inc", "2 sc in the same st"),
              ("blo", "back loop only"), ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "Work in a continuous spiral; don't join the rounds. Move the marker up to the first stitch of each "
            "new round.",
            "To keep the crown round rather than hexagonal, shift the increases on every other round. For "
            "*sc 4, inc* 6 times, work sc 2, inc, then *sc 4, inc* 5 times, then sc 2. The count stays the same.",
            "Single crochet in cotton is firm. If the fabric feels like cardboard or your hand gets tired, go up "
            "to a 5.5mm hook and check the crown size again.",
        ],
        sections=[
            dict(h="crown", lines=[
                "Rnd 1: Make a magic ring, 6 sc in the ring and pull it closed. {6 sts}",
                "Rnd 2: Inc in each st around. {12 sts}",
                "Rnd 3: *Sc 1, inc* 6 times. {18 sts}",
                "Rnd 4: *Sc 2, inc* 6 times. {24 sts}",
                "Rnds 5–13 [14, 15, 16]: Keep going the same way, working one more sc before the inc each round: "
                "round 5 is *sc 3, inc* 6 times, round 6 is *sc 4, inc* 6 times, and so on. Each round adds 6 sts. "
                "Your last crown round is *sc 11 [12, 13, 14], inc* 6 times. {78 [84, 90, 96] sts}",
            ], tip="Lay the crown flat. It should measure about 6.2 [6.7, 7.2, 7.6] in across. If it's a little "
                   "small, work one more increase round and follow the next size up for the sides and brim."),
            dict(h="sides", lines=[
                "**Side rnd 1:** Sc in the back loop of each st around. {78 [84, 90, 96] sts}",
                "**Side rnds 2–14 [16, 17, 18]:** Sc in each st around, through both loops. {78 [84, 90, 96] sts}",
            ], tip="The sides should measure about 3.1 [3.5, 3.75, 4] in below the back loop ridge. Try it on: the "
                   "last side round should sit around the middle of the forehead."),
            dict(h="brim", lines=[
                "**Brim rnd 1:** *Sc 5, inc* around. {91 [98, 105, 112] sts}",
                "**Brim rnds 2–3:** Sc in each st around.",
                "**Brim rnd 4:** *Sc 6, inc* around. {104 [112, 120, 128] sts}",
                "**Brim rnds 5–6:** Sc in each st around.",
                "**Brim rnd 7:** *Sc 7, inc* around. {117 [126, 135, 144] sts}",
                "**Brim rnds 8–9:** Sc in each st around.",
                "**Brim rnd 10:** Sl st loosely in each st around, then sl st into the next st to smooth out the "
                "step where the spiral ends. Fasten off and weave in the ends.",
            ], tip="For a wider, softer brim, add one more set before round 10: *sc 8, inc* around, then 2 rounds "
                   "of sc."),
        ],
        faq=[
            ("Why does my crown look like a hexagon?",
             "The increases are stacking on top of each other. Shift them on every other round, as shown in "
             "'before you start'. Washing the finished hat and drying it over a bowl also rounds it out."),
            ("Can I use acrylic instead of cotton?",
             "You can, but acrylic is springier and the brim will droop more. With acrylic, try a 4.5mm hook for a "
             "firmer fabric."),
            ("How do I make the brim stiffer?",
             "Use 100% cotton, keep your tension even and don't skip the slip stitch round. After washing, shape the "
             "brim and let it dry flat. A little spray starch gives a crisp summer look."),
            ("Can I make it reversible?",
             "Yes. Make two hats in different colours and skip brim round 10 on both. Put one inside the other, "
             "wrong sides together, and join the brim edges with a round of sc through both layers."),
            ("How long does a bucket hat take?",
             "About 5 to 7 hours for an adult size. Single crochet is slower than taller stitches, but it's easy to "
             "do while watching something."),
        ],
        related=["oatmilk-ribbed-beanie", "farmers-market-bag", "marshmallow-chunky-beanie"],
        supplies=["worsted weight cotton yarn, about 235 yd for size m"],
        tools=["5mm (US H-8) crochet hook", "stitch marker", "tapestry needle"],
        yield_="1 bucket hat",
        alt="Drawing of the Sunday Bucket Hat, a butter-yellow crochet bucket hat, with the crown, side depth and "
            "brim measurements marked",
        svg=lambda: V.bucket_hat(crown_label="7.2 in across", depth_label="3.75 in", brim_label="2.25 in brim",
                                 caption="schematic · m"),
        cta_title="wear it, then post it",
        cta_text="show your bucket hat in the cozy crochet club app and find people making the same thing; it's free "
                 "on iPhone and android.",
    ),
]
