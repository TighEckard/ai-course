"""Blankets and granny squares."""
import svg as V

PATTERNS = [
    # ------------------------------------------------------------------ 4
    dict(
        slug="lemon-drizzle-blanket",
        name="Lemon Drizzle Blanket",
        seo_title="Lemon Drizzle Blanket: Free Lemon Peel Stitch Blanket Pattern",
        meta="Free easy crochet blanket pattern in the lemon peel stitch: single and double crochet side by side for "
             "a dense, textured throw. Baby and throw sizes with yardage.",
        kicker="free crochet blanket pattern",
        level="beginner",
        iso_time="PT25H",
        cats=["blankets", "beginner"],
        card_meta="worsted · baby and throw",
        dek="a dense, textured blanket in the lemon peel stitch, just single and double crochet side by side; baby "
            "and throw sizes, with a simple border.",
        about=[
            "The lemon peel stitch is two stitches you already know, a single crochet and a double crochet, worked "
            "one after the other. Every single crochet lands on top of a double and every double on top of a single, "
            "so the rows lock together into a bumpy texture that looks a lot like citrus peel.",
            "It's a one-row repeat, so after the first few rows you can put the pattern away. The fabric is thick "
            "and warm without being stiff, and it doesn't curl at the edges.",
        ],
        facts=[
            ("skill level", "beginner; chain, single crochet, double crochet"),
            ("finished size", "baby about 30 × 36 in; throw about 50 × 60 in, including the border"),
            ("hook", "5.5mm (US I-9)"),
            ("yarn", "worsted weight (#4), about 1,200 yd for the baby size or 3,300 yd for the throw"),
            ("gauge", "14 sts and 13 rows = 4 in (10 cm) in lemon peel stitch"),
            ("you'll need", "tapestry needle, scissors, a few stitch markers"),
        ],
        sizes=dict(
            cols=["size", "chain", "stitches", "rows", "before border", "finished", "yarn"],
            rows=[
                ["baby", "103", "102", "114", "29 × 35 in", "30 × 36 in", "1,200 yd"],
                ["throw", "173", "172", "192", "49 × 59 in", "50 × 60 in", "3,300 yd"],
            ],
            note="Numbers in the pattern are written baby [throw]. The stitch count must stay even, so change the "
                 "width by adding or taking away chains in pairs; 2 stitches is a little over half an inch.",
        ),
        abbr=[("ch", "chain"), ("sc", "single crochet"), ("dc", "double crochet"), ("sl st", "slip stitch"),
              ("st(s)", "stitch(es)")],
        notes=[
            "The ch 1 at the start of each row does not count as a stitch.",
            "Every row starts with a sc and ends with a dc. If a row ends with a sc, a stitch has gone missing or "
            "an extra one has crept in.",
            "Short stitch on tall, tall on short: each sc goes into the top of a dc, and each dc into the top of a sc.",
            "A long foundation chain is easy to miscount. Put a stitch marker in every 20th chain.",
        ],
        sections=[
            dict(h="body", lines=[
                "Ch 103 [173].",
                "Row 1: Sc in the 2nd ch from the hook, dc in the next ch, *sc in the next ch, dc in the next ch* "
                "across. {102 [172] sts}",
                "Row 2: Ch 1, turn. Sc in the first st (the last dc of the row below), dc in the next st, *sc in the "
                "next st, dc in the next st* across. {102 [172] sts}",
                "Rows 3–114 [192]: Repeat row 2. Don't fasten off after the last row.",
            ], tip="Measure after 10 rows. Laid flat without stretching, the piece should be about 29 [49] in wide. "
                   "If it's more than an inch off, change hook size now; it only gets harder to fix later."),
            dict(h="border", lines=[
                "Rnd 1: Ch 1, then work 3 sc into the top of the last st you made; this is the first corner. Sc "
                "down the side, 1 sc into the end of each row. Work 3 sc into the first ch of the foundation edge, "
                "sc in each ch across and 3 sc into the last ch. Sc up the other side, 1 sc into the end of each row, "
                "then 3 sc into the first st of the last row and sc in each st across the top. Join with a sl st to "
                "the first sc.",
                "Rnd 2: Ch 1, sc in each st around, working 3 sc into the centre sc of each corner. Join with a sl "
                "st, fasten off and weave in the ends.",
            ], tip="If a side edge ruffles, pull it back and skip one row end in every 10; if it pulls in, add an "
                   "extra sc every 5 rows."),
        ],
        extras=[dict(id="colours", title="colour ideas", paras=[
            "**One colour** shows the texture best; soft yellow, oatmeal and sage all look lovely.",
            "**Stripes:** change colour every 6 or 8 rows. Finish the last dc of the old colour by pulling the new "
            "colour through the final two loops, so the new stripe starts cleanly.",
        ])],
        faq=[
            ("Why is it called the lemon peel stitch?",
             "The alternating short and tall stitches make small bumps across the fabric, a bit like the dimpled "
             "skin of a lemon. In yellow yarn the name makes even more sense."),
            ("Does the lemon peel stitch use a lot of yarn?",
             "More than open stitches, yes. It's a dense fabric, close to single crochet, which is why the yardage "
             "is higher than for a V-stitch or granny blanket of the same size."),
            ("Is the lemon peel stitch reversible?",
             "Nearly. The bumps show on both sides, so the blanket looks good whichever way up it lands."),
            ("Can I make it in chunky yarn?",
             "Yes. Use a bulky (#5) yarn and an 8mm hook, measure your gauge, and chain an even number of stitches "
             "for the width you want, plus 1."),
            ("How long does it take?",
             "The baby size is roughly 8 to 10 hours of crochet; the throw is closer to 20 to 30."),
        ],
        related=["snow-day-chunky-blanket", "little-sprout-baby-blanket", "patchwork-picnic-blanket"],
        supplies=["worsted weight yarn, about 1,200 yd (baby) or 3,300 yd (throw)"],
        tools=["5.5mm (US I-9) crochet hook", "tapestry needle", "stitch markers"],
        yield_="1 blanket",
        alt="Drawing of the Lemon Drizzle Blanket, a yellow textured crochet throw, marked 50 in wide and 60 in long",
        svg=lambda: V.blanket("lemon", fill="butter", line="clay", w_label="50 in", h_label="60 in", caption="throw",
                              bg="butter"),
        cta_title="a blanket is a long project",
        cta_text="keep your row count safe in the cozy crochet club app's row counter, and share progress photos with "
                 "people who'll cheer you on; it's free.",
    ),
    # ------------------------------------------------------------------ 5
    dict(
        slug="snow-day-chunky-blanket",
        name="Snow Day Chunky Blanket",
        seo_title="Snow Day Chunky Blanket: Free Chunky Crochet Blanket Pattern",
        meta="Free chunky crochet blanket pattern in super bulky yarn with a 10mm hook. Knit-look half double crochet "
             "rows in lap and throw sizes, done in a weekend or two.",
        kicker="free chunky crochet blanket pattern",
        level="easy",
        iso_time="PT10H",
        cats=["blankets"],
        card_meta="super bulky · lap and throw",
        dek="a thick, squishy blanket in super bulky yarn, worked in rows of half double crochet through the third "
            "loop for a knitted look; lap and throw sizes.",
        about=[
            "Super bulky yarn and a 10mm hook make a blanket that grows by inches every evening. Each half double "
            "crochet goes into the third loop, the bar on the back of the stitch below, which rolls the top loops "
            "forward into neat rows of V's. It looks knitted, and it's soft and heavy in the best way.",
            "The first and last stitch of every row are worked through both loops, which keeps the sides firm and "
            "straight, so it doesn't need a border.",
        ],
        facts=[
            ("skill level", "easy; chain, half double crochet, working in the third loop"),
            ("finished size", "lap 36 × 48 in; throw 50 × 60 in"),
            ("hook", "10mm (US N/P-15)"),
            ("yarn", "super bulky (#6) blanket yarn, about 1,050 yd for the lap size or 1,800 yd for the throw"),
            ("gauge", "7 sts and 6 rows = 4 in (10 cm) in pattern"),
            ("you'll need", "large-eye tapestry needle, scissors"),
        ],
        sizes=dict(
            cols=["size", "chain", "stitches", "rows", "finished", "yarn"],
            rows=[
                ["lap", "65", "63", "72", "36 × 48 in", "1,050 yd"],
                ["throw", "90", "88", "90", "50 × 60 in", "1,800 yd"],
            ],
            note="Numbers in the pattern are written lap [throw]. Many blanket yarns come in 220 yd skeins: that's "
                 "about 5 for the lap size and 9 for the throw.",
        ),
        abbr=[("ch", "chain"), ("hdc", "half double crochet"), ("st(s)", "stitch(es)"),
              ("third loop", "the horizontal bar just below the top two loops of a hdc")],
        notes=[
            "The ch 1 at the start of each row does not count as a stitch.",
            "After you turn, the third loop of each stitch faces you: it's the horizontal bar just below the top two "
            "loops. Put the hook under that bar only.",
            "Work the first and last stitch of every row through both top loops to keep the edges straight.",
            "Super bulky yarn is heavy. Rest the finished part of the blanket on your lap or a table so its weight "
            "doesn't pull on your stitches.",
        ],
        sections=[
            dict(h="blanket", lines=[
                "Ch 65 [90].",
                "Row 1: Hdc in the 3rd ch from the hook and in each ch across. The 2 skipped chains do not count as "
                "a stitch. {63 [88] sts}",
                "Row 2: Ch 1, turn. Hdc in the first st through both loops, hdc in the third loop of each st until "
                "1 st is left, hdc in the last st through both loops. {63 [88] sts}",
                "Rows 3–72 [90]: Repeat row 2.",
                "Fasten off. Weave in the ends, splitting the plies as you go so they can't work loose.",
            ], tip="Join each new skein at the end of a row and leave 6 in tails; they hide easily in the edge "
                   "stitches."),
        ],
        extras=[dict(id="make-it-yours", title="make it yours", paras=[
            "**Colour blocks:** work 24 [30] rows in each of three colours for bold stripes.",
            "**Tassels:** for each corner, wrap yarn 15 times around a 5 in piece of card, tie the top, cut the "
            "bottom and wrap the neck a few times.",
            "**Wider:** add 7 chains for every extra 4 in of width.",
        ])],
        faq=[
            ("How many skeins of chunky yarn do I need?",
             "About 1,050 yd for the lap size and 1,800 yd for the throw. With a 220 yd blanket yarn that's 5 and 9 "
             "skeins; buy one extra so you don't end up with a different dye lot for the last few rows."),
            ("Can I use a smaller hook?",
             "A 9mm hook gives a denser, slightly smaller blanket. Check the width after 10 rows and add chains if "
             "you need more."),
            ("Is chenille blanket yarn hard to crochet with?",
             "It's slippery and the stitches are hard to see, so count often and work in good light. If the third "
             "loop is too hard to find in chenille, plain hdc through both loops makes a lovely blanket too."),
            ("How do I wash a chunky crochet blanket?",
             "Follow the yarn label. Most polyester blanket yarns can go in the machine on a gentle cycle inside a "
             "laundry bag; dry flat or on low heat so it keeps its shape."),
            ("How long does it take?",
             "The lap size is about 6 to 8 hours of crochet and the throw about 10 to 14, so a long weekend is "
             "enough for many people."),
        ],
        related=["lemon-drizzle-blanket", "marshmallow-chunky-beanie", "little-sprout-baby-blanket"],
        supplies=["super bulky blanket yarn, about 1,050 yd (lap) or 1,800 yd (throw)"],
        tools=["10mm (US N/P-15) crochet hook", "large-eye tapestry needle"],
        yield_="1 blanket",
        alt="Drawing of the Snow Day Chunky Blanket, a pink chunky crochet throw, marked 50 in wide and 60 in long",
        svg=lambda: V.blanket("chunky", fill="blush", line="rose", w_label="50 in", h_label="60 in", caption="throw",
                              bg="pink"),
        cta_title="share the squish",
        cta_text="post your chunky blanket in the cozy crochet club app; it's free, and chunky blankets always get "
                 "a lot of love there.",
    ),
    # ------------------------------------------------------------------ 6
    dict(
        slug="little-sprout-baby-blanket",
        name="Little Sprout Baby Blanket",
        seo_title="Little Sprout Baby Blanket: Free V-Stitch Crochet Pattern",
        meta="Free crochet baby blanket pattern in V-stitch: light, drapey and quick in DK yarn. Car seat and crib "
             "sizes with a neat two-round border.",
        kicker="free crochet baby blanket pattern",
        level="beginner",
        iso_time="PT10H",
        cats=["blankets", "beginner"],
        card_meta="DK · car seat and crib",
        dek="a light, drapey baby blanket in V-stitch, pairs of double crochet worked into the spaces below; car "
            "seat and crib sizes, with a neat two-round border.",
        about=[
            "The V-stitch is the easiest lacy stitch there is: two double crochets with a chain between them, worked "
            "into the middle of the V below. After the first two rows there's nothing to count; you just put a V "
            "into every V.",
            "It makes a soft, open fabric that drapes over a car seat or a crib rail without being heavy, and it "
            "grows quickly. Use a DK cotton blend or a soft acrylic for something that will be washed a lot.",
        ],
        facts=[
            ("skill level", "beginner; chain, single crochet, double crochet"),
            ("finished size", "car seat about 24 × 30 in; crib about 30 × 36 in, with the border"),
            ("hook", "4.5mm (US 7)"),
            ("yarn", "DK weight (#3), about 700 yd for the car seat size or 1,050 yd for the crib size"),
            ("gauge", "7 V-sts and 9 rows = 4 in (10 cm)"),
            ("you'll need", "tapestry needle, scissors, stitch markers"),
        ],
        sizes=dict(
            cols=["size", "chain", "V-sts per row", "rows", "finished", "yarn"],
            rows=[
                ["car seat", "123", "40", "66", "24 × 30 in", "700 yd"],
                ["crib", "156", "51", "79", "30 × 36 in", "1,050 yd"],
            ],
            note="Numbers in the pattern are written car seat [crib]. To change the width, add or take away chains "
                 "in threes; every 3 chains is one more V.",
        ),
        abbr=[("ch", "chain"), ("sc", "single crochet"), ("dc", "double crochet"),
              ("V-st", "(dc, ch 1, dc) in the same st or space"), ("sk", "skip"), ("sp", "space"),
              ("st(s)", "stitch(es)")],
        notes=[
            "The ch 3 at the start of each V-st row counts as a dc.",
            "From row 3 on, every V-st goes into the ch-1 space in the middle of the V-st below it.",
            "Every row has the same number of V-sts, plus one dc at each end. The last dc of a row goes into the top "
            "of the ch 3 from the row before; it's the stitch most often missed.",
            "Put a marker in the top of each ch 3 for the first few rows until you can see it easily.",
        ],
        sections=[
            dict(h="body", lines=[
                "Ch 123 [156].",
                "Row 1: Sc in the 2nd ch from the hook and in each ch across. {122 [155] sts}",
                "Row 2: Ch 3 (counts as a dc), turn. Sk the next st, V-st in the next st, *sk the next 2 sts, V-st in "
                "the next st* across until 2 sts are left. Sk 1 st, dc in the last st. {40 [51] V-sts and 2 dc}",
                "Row 3: Ch 3, turn. V-st in the ch-1 space of each V-st across, dc in the top of the ch 3. "
                "{40 [51] V-sts and 2 dc}",
                "Rows 4–66 [79]: Repeat row 3. Don't fasten off after the last row.",
            ], tip="Before the border, the blanket should be about 23 [29] in wide. If it's much wider, try a 4mm "
                   "hook; if it's narrower, a 5mm."),
            dict(h="border", lines=[
                "Rnd 1: Ch 1 and turn the blanket to work down the side. Work 2 sc around the end of each dc row and "
                "1 sc into the end of row 1. Work 3 sc in the corner, sc in each ch along the foundation edge, 3 sc in "
                "the next corner, then sc up the other side the same way. Work 3 sc in the next corner and sc across "
                "the top, 1 sc in each dc and 1 sc in each ch-1 space. Join with a sl st to the first sc.",
                "Rnd 2: Ch 1, sc in each st around, with 3 sc in the centre sc of each corner. Join with a sl st, "
                "fasten off and weave in the ends.",
            ]),
        ],
        extras=[dict(id="make-it-yours", title="make it yours", paras=[
            "**Stripes:** change colour every 4 rows for soft stripes, or work the middle third in a second colour.",
            "**Play mat:** for about 36 × 36 in, ch 186 (61 V-sts) and work 79 rows; you'll need roughly 1,250 yd.",
        ])],
        faq=[
            ("What's the best yarn for a crochet baby blanket?",
             "Soft and machine washable: a DK cotton blend, a baby acrylic or a superwash merino. Avoid mohair, "
             "fluffy novelty yarns and anything that sheds."),
            ("Are the holes in V-stitch safe for babies?",
             "The spaces in V-stitch are small, so little fingers don't catch the way they can in very open lace. "
             "As with any blanket, follow safe sleep advice and keep it out of a sleeping baby's crib."),
            ("Why is my blanket getting narrower?",
             "The last dc of a row is probably being skipped. It goes into the top of the ch 3 from the row before; "
             "miss it and every row loses a stitch on that side."),
            ("How long does a baby blanket take?",
             "The car seat size is about 5 to 7 hours of crochet; the crib size about 8 to 11."),
            ("Can I sell the blankets I make?",
             "Yes, you're welcome to sell blankets you make from this pattern. Please link to this page rather than "
             "sharing the pattern itself."),
        ],
        related=["lemon-drizzle-blanket", "patchwork-picnic-blanket", "snow-day-chunky-blanket"],
        supplies=["DK weight yarn, about 700 yd (car seat) or 1,050 yd (crib)"],
        tools=["4.5mm (US 7) crochet hook", "tapestry needle", "stitch markers"],
        yield_="1 baby blanket",
        alt="Drawing of the Little Sprout Baby Blanket in pale blue V-stitch, marked 30 in wide and 36 in long",
        svg=lambda: V.blanket("v", fill="sky", line="denim", w_label="30 in", h_label="36 in", caption="crib",
                              bg="sky", border="cream"),
        cta_title="making it for someone small?",
        cta_text="share it in the cozy crochet club app; baby blankets are some of the most loved posts in the club, "
                 "and the app is free.",
    ),
    # ------------------------------------------------------------------ 7
    dict(
        slug="patchwork-picnic-blanket",
        name="Patchwork Picnic Blanket",
        seo_title="Patchwork Picnic Blanket: Free Granny Square Blanket Pattern",
        meta="Free granny square blanket pattern: classic 6-round squares joined with a single crochet seam and "
             "finished with a three-round border. Baby and throw sizes.",
        kicker="free granny square blanket pattern",
        level="easy",
        iso_time="PT30H",
        cats=["granny", "blankets"],
        card_meta="worsted · 30 or 80 squares",
        dek="classic six-round granny squares in as many colours as you like, joined with a raised single crochet "
            "seam and finished with a simple three-round border.",
        about=[
            "This is the blanket for using up a yarn stash. Every square is the same six rounds, so you can make "
            "them anywhere: one in a waiting room, two on the sofa. Change colour every round or two, or keep one "
            "colour for the last round so the squares look tied together.",
            "The squares are joined with single crochet on the right side, which leaves a neat raised line around "
            "each one, like the stitching on a patchwork quilt. For photos of a granny square round by round, see "
            "the [Basic Granny Square](/patterns/basic-granny-square-crochet-pattern) in the club.",
        ],
        facts=[
            ("skill level", "easy; working in rounds, joining squares"),
            ("finished size", "baby about 31 × 37 in (30 squares); throw about 49 × 61 in (80 squares)"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4) in several colours, about 1,200 yd for the baby size or 3,000 yd for the "
                     "throw; one square uses about 30 yd"),
            ("gauge", "one square = 6 in (15 cm) across after 6 rounds"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        sizes=dict(
            cols=["size", "squares", "layout", "before border", "finished", "yarn"],
            rows=[
                ["baby", "30", "5 × 6", "30 × 36 in", "31 × 37 in", "1,200 yd"],
                ["throw", "80", "8 × 10", "48 × 60 in", "49 × 61 in", "3,000 yd"],
            ],
            note="Numbers in the pattern are written baby [throw]. If your squares come out a little bigger or "
                 "smaller than 6 in, the blanket will too; what matters is that they're all the same.",
        ),
        abbr=[("ch", "chain"), ("sc", "single crochet"), ("dc", "double crochet"), ("sl st", "slip stitch"),
              ("sp", "space"), ("st(s)", "stitch(es)"), ("cluster", "3 dc worked into the same space")],
        notes=[
            "The ch 3 at the start of a round counts as the first dc.",
            "Clusters always go into spaces, never into stitches: corner clusters into the ch-2 corner space, side "
            "clusters into the ch-1 spaces.",
            "To change colour, fasten off at the end of a round and join the new colour in any corner space.",
            "Weave in the ends of each square as you finish it. Eighty squares' worth of ends at the end is nobody's "
            "idea of fun.",
        ],
        sections=[
            dict(h="granny square (make 30 [80])", lines=[
                "Rnd 1: Make a magic ring (or ch 4 and join with a sl st to form a ring). Ch 3, 2 dc in the ring, "
                "ch 2, *3 dc in the ring, ch 2* 3 times. Join with a sl st to the top of the ch 3. {4 clusters}",
                "Rnd 2: Sl st in the next 2 dc and into the ch-2 corner space. Ch 3, (2 dc, ch 2, 3 dc) in the same "
                "space, ch 1, *(3 dc, ch 2, 3 dc) in the next corner space, ch 1* 3 times. Join to the top of the "
                "ch 3. {8 clusters}",
                "Rnd 3: Sl st in the next 2 dc and into the corner space. Ch 3, (2 dc, ch 2, 3 dc) in the same space, "
                "ch 1, *3 dc in the next ch-1 space, ch 1, (3 dc, ch 2, 3 dc) in the next corner space, ch 1* 3 times, "
                "3 dc in the last ch-1 space, ch 1. Join. {12 clusters}",
                "Rnds 4–6: Work as round 3, putting a cluster into every ch-1 space along each side. Each round adds "
                "one cluster to every side. {16, 20, then 24 clusters}",
                "Fasten off and weave in the ends. A finished square has 6 clusters along each side.",
            ], tip="Lay finished squares under a heavy book overnight, or pin them out and mist them with water. "
                   "Flat squares are much easier to join."),
            dict(h="joining", lines=[
                "Lay the squares out in 6 [10] rows of 5 [8] and move them around until the colours look right. Take "
                "a photo so you remember the order.",
                "Hold two neighbouring squares with wrong sides together. Join the yarn in the corner space through "
                "both squares and ch 1.",
                "Working through both layers, sc in the corner space, sc in each dc and each ch-1 space along the "
                "side, and sc in the next corner space. {25 sc}",
                "Without fastening off, pick up the next pair of squares along the same line and join them the same "
                "way. One long seam joins two whole rows of squares; fasten off at the end of it.",
                "Make a long seam between each pair of rows, then turn the blanket and join the columns the same way. "
                "Where the seams cross, work over the earlier seam.",
            ], tip="Joining on the right side makes a raised line that frames each square. For a flat, nearly "
                   "invisible seam, hold the squares right sides together instead, or whip stitch them through the "
                   "back loops with a needle."),
            dict(h="border", lines=[
                "Rnd 1: Join the yarn in any corner space. Ch 1, 3 sc in the corner, then sc in each st and each space "
                "around, with 1 sc in each seam and 3 sc in each of the other corners. Join with a sl st to the first sc.",
                "Rnd 2: Sl st into the centre sc of the corner. Ch 3, (dc, ch 2, 2 dc) in the same st, then dc in each "
                "sc around, working (2 dc, ch 2, 2 dc) in the centre sc of each corner. Join to the top of the ch 3.",
                "Rnd 3: Sl st in the next dc and into the corner space. Ch 1, 3 sc in the corner space, then sc in "
                "each dc around with 3 sc in each corner space. Join, fasten off and weave in the ends.",
            ]),
        ],
        faq=[
            ("How many granny squares do I need?",
             "With 6 in squares: 30 for a baby blanket (5 × 6) and 80 for a 48 × 60 in throw (8 × 10). For other "
             "sizes, divide the width and length you want by your square size."),
            ("How much yarn does one granny square take?",
             "A 6-round square in worsted weight uses about 30 yd, so a 50 g ball of most worsted yarns makes about "
             "3 squares."),
            ("Why are my squares different sizes?",
             "Tension drifts, especially between sessions or when you're tired. Measure each square as you finish "
             "it; if one is noticeably off, redo its last round a little tighter or looser. Blocking evens out small "
             "differences."),
            ("Can I join as I go instead?",
             "Yes. On the last round of each new square, replace the corner and side chains with a sl st into the "
             "matching space of the square next to it. You skip the seams entirely and finish with the same border."),
            ("What colours look good together?",
             "Pick one colour for the last round of every square, often cream or another soft neutral, and let the "
             "centres be anything. That shared outer round makes even a very scrappy blanket look planned."),
        ],
        related=["sugar-cube-solid-granny-square", "lemon-drizzle-blanket", "little-sprout-baby-blanket"],
        supplies=["worsted weight yarn in several colours, about 1,200 yd (baby) or 3,000 yd (throw)"],
        tools=["5mm (US H-8) crochet hook", "tapestry needle"],
        yield_="1 blanket",
        alt="Drawing of the Patchwork Picnic Blanket, 30 colourful granny squares in a 5 by 6 grid",
        svg=lambda: V.granny_blanket(5, 6, w_label="30 in", h_label="36 in", caption="baby · 30 squares"),
        cta_title="square by square",
        cta_text="track how many squares you've made and show off the layout in the cozy crochet club app before you "
                 "join them; the club loves a granny square flat lay.",
    ),
    # ------------------------------------------------------------------ 8
    dict(
        slug="sugar-cube-solid-granny-square",
        name="Sugar Cube Solid Granny Square",
        seo_title="Sugar Cube Solid Granny Square: Free Crochet Pattern",
        meta="Free solid granny square crochet pattern: a double crochet in every stitch and no gaps, with the stitch "
             "count for every round. For blankets, bags and pillows.",
        kicker="free solid granny square pattern",
        level="beginner",
        iso_time="PT45M",
        cats=["granny", "beginner"],
        card_meta="worsted · 6.5 in square",
        dek="a solid granny square with a double crochet in every stitch and no gaps; flat, sturdy and quick, with "
            "the stitch count for every round.",
        about=[
            "A solid granny square is worked like the classic one, from the centre out in rounds, but instead of "
            "clusters with gaps between them, every stitch gets a double crochet. You end up with a dense, flat "
            "square that's warmer in a blanket and strong enough for bags and pillow covers.",
            "Every round adds 4 stitches to each side, 2 at each corner, so it's easy to keep going. Below are the "
            "first six rounds, then the rule for any round after that.",
        ],
        facts=[
            ("skill level", "beginner; magic ring, double crochet, working in rounds"),
            ("finished size", "about 6.5 in (16.5 cm) across after 6 rounds"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4), about 40 yd per 6-round square"),
            ("gauge", "rounds 1 to 3 = about 3.5 in (9 cm) across"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        abbr=[("ch", "chain"), ("dc", "double crochet"), ("sl st", "slip stitch"), ("sp", "space"),
              ("st(s)", "stitch(es)"), ("corner", "(2 dc, ch 2, 2 dc) in the ch-2 corner space")],
        notes=[
            "The ch 3 at the start of each round counts as a dc. Join each round with a sl st into the top of that ch 3.",
            "Each round starts partway along a side, so the join never sits in a corner. That keeps the corners crisp.",
            "Every side has 4 more stitches than in the round before. If one comes up short, check the stitch right "
            "after a corner; it's the easiest one to miss.",
            "To change colour, work the joining sl st with the new colour, then fasten off the old one.",
        ],
        sections=[
            dict(h="rounds 1 to 6", lines=[
                "Rnd 1: Make a magic ring. Ch 3 (counts as a dc), 2 dc in the ring, ch 2, *3 dc in the ring, ch 2* "
                "3 times. Pull the ring closed and join with a sl st to the top of the ch 3. {12 dc; 3 on each side}",
                "Rnd 2: Ch 3, dc in the next 2 dc. *Corner in the ch-2 space, dc in the next 3 dc* 3 times, then "
                "a corner in the last ch-2 space. Join to the top of the ch 3. {28 dc; 7 on each side}",
                "Rnd 3: Ch 3, dc in the next 4 dc. *Corner, dc in the next 7 dc* 3 times, corner, dc in the last "
                "2 dc. Join. {44 dc; 11 on each side}",
                "Rnd 4: Ch 3, dc in the next 6 dc. *Corner, dc in the next 11 dc* 3 times, corner, dc in the last "
                "4 dc. Join. {60 dc; 15 on each side}",
                "Rnd 5: Ch 3, dc in the next 8 dc. *Corner, dc in the next 15 dc* 3 times, corner, dc in the last "
                "6 dc. Join. {76 dc; 19 on each side}",
                "Rnd 6: Ch 3, dc in the next 10 dc. *Corner, dc in the next 19 dc* 3 times, corner, dc in the last "
                "8 dc. Join and fasten off. {92 dc; 23 on each side}",
            ], tip="The finished square should measure about 6.5 in from side to side. If it ruffles, your tension "
                   "is looser along the sides; try a hook half a size smaller. If it cups, check that every corner "
                   "has 2 dc on both sides of the ch 2."),
            dict(h="going bigger", lines=[
                "**Any round n:** Ch 3, dc in the next 2n−2 dc. *Corner, dc in the next 4n−5 dc* 3 times, corner, "
                "dc in the last 2n−4 dc. Join. Each side has 4n−1 dc. {16n−4 dc}",
                "So round 7 is ch 3, dc in the next 12, *corner, dc in the next 23* 3 times, corner, dc in the last "
                "10. {108 dc; 27 on each side}",
                "Round 8 follows the same rule. {124 dc; 31 on each side}",
            ]),
        ],
        extras=[dict(id="what-to-make", title="what to make with it", paras=[
            "**A 16 in pillow cover:** eight 7-round squares, four for each side, joined into two panels and then "
            "seamed together around the pillow form.",
            "**A tote:** two 10-round squares (about 10.5 in each) seamed on three sides, with a strap of single "
            "crochet rows sewn inside the top corners.",
            "**A blanket:** 30 six-round squares in a 5 × 6 grid makes about 32 × 39 in before the border, using "
            "roughly 1,200 yd of yarn plus the joining.",
        ])],
        faq=[
            ("What's the difference between a solid and a classic granny square?",
             "A classic square is built from 3-dc clusters with gaps between them. A solid square has a double "
             "crochet in every stitch, so there are no holes; it's heavier and better for bags and pillows."),
            ("Why does my solid granny square twist?",
             "Double crochet leans slightly in the direction you work, and over many rounds the square starts to "
             "spiral. Blocking fixes it: pin the square out with straight sides, mist it with water and let it dry."),
            ("How many squares do I need for a blanket?",
             "With 6.5 in squares, 30 (5 × 6) for a baby blanket about 32 × 39 in, or 63 (7 × 9) for a throw about "
             "45 × 58 in."),
            ("Can I make it in one colour?",
             "Yes, and it looks very modern that way. In one colour you don't fasten off between rounds; just join, "
             "ch 3 and carry on."),
            ("How long does one square take?",
             "About 30 to 45 minutes for six rounds once you know the rhythm."),
        ],
        related=["patchwork-picnic-blanket", "teacup-coasters", "farmers-market-bag"],
        supplies=["worsted weight yarn, about 40 yd per square"],
        tools=["5mm (US H-8) crochet hook", "tapestry needle"],
        yield_="1 granny square",
        alt="Drawing of the Sugar Cube Solid Granny Square in rose, cream, butter and sage rounds, marked 6.5 in across",
        svg=lambda: V.granny_square(solid=True, w_label="6.5 in", caption="6 rounds"),
        cta_title="one square, then another",
        cta_text="save this square to your library in the cozy crochet club app and share your colour combos with "
                 "the club; it's free.",
    ),
]
