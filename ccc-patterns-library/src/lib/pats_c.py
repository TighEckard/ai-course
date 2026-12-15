"""Scarf, dishcloth, coasters, market bag, heart."""
import svg as V

PATTERNS = [
    # ------------------------------------------------------------------ 9
    dict(
        slug="fireside-scarf",
        name="Fireside Scarf",
        seo_title="Fireside Scarf: Free Easy Crochet Scarf Pattern for Beginners",
        meta="Free easy crochet scarf pattern for beginners: knit-look half double crochet worked in short rows, so "
             "you can stop at any length. Standard and long sizes, with fringe.",
        kicker="free crochet scarf pattern",
        level="beginner",
        iso_time="PT6H",
        cats=["scarves", "beginner"],
        card_meta="worsted · 2 lengths",
        dek="a soft, knit-look scarf in half double crochet through the third loop, worked in short rows across the "
            "width so you can stop whenever it's long enough.",
        about=[
            "Each row of this scarf is only 24 stitches long, so it's quick to work and easy to count. Working into "
            "the third loop of every half double crochet gives a ridged, knit-like texture that's warm without "
            "being stiff.",
            "Because the rows go across the width, the length is up to you: hold it up to the person it's for and "
            "stop when it looks right. Add fringe to the ends if you like it.",
        ],
        facts=[
            ("skill level", "beginner; chain, half double crochet, working in the third loop"),
            ("finished size", "standard about 7 × 64 in; long about 8 × 76 in, not counting fringe"),
            ("hook", "5.5mm (US I-9)"),
            ("yarn", "worsted weight (#4), about 500 yd for the standard size or 700 yd for the long one, plus about "
                     "30 yd for fringe"),
            ("gauge", "14 sts and 12 rows = 4 in (10 cm) in pattern"),
            ("you'll need", "tapestry needle, scissors, a 6 in piece of card for the fringe"),
        ],
        sizes=dict(
            cols=["size", "chain", "stitches", "rows", "finished", "yarn"],
            rows=[
                ["standard", "26", "24", "192", "7 × 64 in", "500 yd"],
                ["long", "30", "28", "228", "8 × 76 in", "700 yd"],
            ],
            note="Numbers in the pattern are written standard [long]. Every 12 rows adds about 4 in of length.",
        ),
        abbr=[("ch", "chain"), ("hdc", "half double crochet"), ("st(s)", "stitch(es)"),
              ("third loop", "the horizontal bar just below the top two loops of a hdc")],
        notes=[
            "The ch 1 at the start of each row does not count as a stitch.",
            "After you turn, the third loop faces you: it's the horizontal bar just below the top two loops.",
            "The first and last stitch of each row go through both loops, which keeps the long edges straight.",
            "Count to 24 [28] every few rows. With short rows, a missing stitch is easy to catch early.",
        ],
        sections=[
            dict(h="scarf", lines=[
                "Ch 26 [30].",
                "Row 1: Hdc in the 3rd ch from the hook and in each ch across. The 2 skipped chains do not count as "
                "a stitch. {24 [28] sts}",
                "Row 2: Ch 1, turn. Hdc in the first st through both loops, hdc in the third loop of each st until "
                "1 st is left, hdc in the last st through both loops. {24 [28] sts}",
                "Rows 3–192 [228]: Repeat row 2, or keep going until the scarf is as long as you want.",
                "Fasten off and weave in the ends.",
            ], tip="Join new balls of yarn at the end of a row. The tails will hide in the edge, or in the fringe."),
        ],
        extras=[dict(id="fringe", title="fringe", lines=[
            "Wrap yarn around a 6 in piece of card and cut along one edge to make 12 in strands. You need 72 [84].",
            "Fold 3 strands in half. Insert the hook from the back into the first stitch of a short end, catch the "
            "fold and pull it through to make a loop.",
            "Pull the cut ends through the loop and tug them snug. Repeat in every other stitch along both short ends, "
            "12 [14] tassels per end.",
            "Lay the scarf flat and trim the fringe straight.",
        ])],
        faq=[
            ("Is this a good first crochet project?",
             "Yes: short rows, one stitch and no shaping. If the third loop feels fiddly at first, plain hdc through "
             "both loops works too and gives a smoother, flatter scarf."),
            ("How long should a scarf be?",
             "For an adult, 60 to 70 in is standard, and 76 in or more wraps twice around the neck. For a child, "
             "42 to 48 in."),
            ("Why does my scarf get wider or narrower?",
             "A stitch is being added or dropped at the end of a row. The first hdc after the ch 1 goes into the very "
             "first stitch, not the second; count to 24 every few rows to catch slips early."),
            ("What yarn is good for a scarf?",
             "Something soft against the neck, like a merino or wool blend or a soft acrylic. Skip scratchy wool and "
             "very slippery yarns."),
            ("How long does it take?",
             "About 5 to 7 hours for the standard size. Each row takes a minute or two, which makes it a good scarf "
             "for short breaks."),
        ],
        related=["oatmilk-ribbed-beanie", "snowdrop-twist-ear-warmer", "library-fingerless-gloves"],
        supplies=["worsted weight yarn, about 500 yd (standard) or 700 yd (long), plus 30 yd for fringe"],
        tools=["5.5mm (US I-9) crochet hook", "tapestry needle", "scissors"],
        yield_="1 scarf",
        alt="Drawing of the Fireside Scarf, a rose pink crochet scarf with fringe, 64 in long and 7 in wide",
        svg=lambda: V.scarf(l_label="64 in long", w_label="7 in wide", caption="standard"),
        cta_title="wrapped up and done?",
        cta_text="post your scarf in the cozy crochet club app, and find your next project in the pattern library; "
                 "it's free.",
    ),
    # ------------------------------------------------------------------ 10
    dict(
        slug="kitchen-garden-dishcloth",
        name="Kitchen Garden Dishcloth",
        seo_title="Kitchen Garden Dishcloth: Free Grit Stitch Crochet Pattern",
        meta="Free crochet dishcloth pattern in the grit stitch: a textured, scrubby cotton cloth in single and double "
             "crochet. One ball of cotton, about an hour.",
        kicker="free crochet dishcloth pattern",
        level="beginner",
        iso_time="PT1H",
        cats=["home", "beginner"],
        card_meta="worsted cotton · 8 in",
        dek="a scrubby, textured dishcloth in the grit stitch, a single and a double crochet in the same stitch over "
            "and over; one ball of cotton, about an hour.",
        about=[
            "The grit stitch packs a single crochet and a double crochet into the same stitch, then skips one. The "
            "pairs nestle into each other row after row and make a dense, nubbly surface that's good for scrubbing "
            "and soaks up water fast.",
            "It's an ideal first project: a small square, one repeat, done in an evening. Make a stack in different "
            "colours; tied up with a bar of soap, they're a lovely small gift.",
        ],
        facts=[
            ("skill level", "beginner; chain, single crochet, double crochet"),
            ("finished size", "about 8 × 8 in (20 cm), with the border"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4) 100% cotton, about 75 yd; one 2.5 oz ball is plenty"),
            ("gauge", "16 sts and 16 rows = 4 in (10 cm) in grit stitch"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        abbr=[("ch", "chain"), ("sc", "single crochet"), ("dc", "double crochet"), ("sk", "skip"),
              ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "The ch 1 at the start of each row does not count as a stitch.",
            "Each (sc, dc) pair goes into a sc of the row below; the dc's are always skipped.",
            "Every row starts with a pair in the first stitch and ends with a single sc in the last stitch. There are "
            "15 pairs in every row.",
            "Use 100% cotton. Acrylic doesn't absorb water and can melt near a hot pan.",
        ],
        sections=[
            dict(h="dishcloth", lines=[
                "Ch 33.",
                "Row 1: (Sc, dc) in the 3rd ch from the hook. *Sk the next ch, (sc, dc) in the next ch* until 2 ch are "
                "left. Sk the next ch, sc in the last ch. {15 pairs and 1 sc; 31 sts}",
                "Row 2: Ch 1, turn. (Sc, dc) in the first sc. *Sk the next dc, (sc, dc) in the next sc* until 2 sts "
                "are left. Sk the next dc, sc in the last sc. {15 pairs and 1 sc; 31 sts}",
                "Rows 3–30: Repeat row 2. Don't fasten off.",
            ], tip="The cloth should be roughly square. If it's getting taller than it is wide, stop a row or two early."),
            dict(h="border", lines=[
                "Rnd 1: Ch 1, then work 3 sc into the top of the last st you made for the first corner. Sc down the "
                "side, 1 sc into the end of each row. Work 3 sc in the corner, sc in each ch along the bottom, 3 sc "
                "in the next corner, sc up the other side, 3 sc in the last corner and sc across the top. Join with "
                "a sl st to the first sc.",
                "Hanging loop, if you'd like one: ch 12 and sl st into the same st. Fasten off and weave in the ends.",
            ]),
        ],
        faq=[
            ("What yarn is best for crochet dishcloths?",
             "100% cotton in worsted weight, the kind sold for dishcloths. It's absorbent, washes hot and gets "
             "softer over time. Acrylic doesn't absorb water and can melt."),
            ("What is the grit stitch?",
             "A single crochet and a double crochet worked into the same stitch, then a skipped stitch, repeated "
             "across. On the next row the pairs fit into each other, making a firm, bumpy texture."),
            ("Can I make a bigger cloth or a hand towel?",
             "Yes. Chain any odd number and work row 1 the same way. For a 12 × 18 in hand towel, ch 49 and work "
             "about 70 rows."),
            ("How long does a dishcloth take?",
             "About an hour, perhaps a little more for your first one."),
            ("How do I wash crochet dishcloths?",
             "Wash them hot with your kitchen towels. Cotton shrinks a little the first time, which makes the "
             "stitches even denser."),
        ],
        related=["teacup-coasters", "farmers-market-bag", "sugar-cube-solid-granny-square"],
        supplies=["worsted weight 100% cotton yarn, about 75 yd"],
        tools=["5mm (US H-8) crochet hook", "tapestry needle"],
        yield_="1 dishcloth",
        alt="Drawing of the Kitchen Garden Dishcloth, a mint green textured square crochet dishcloth with a "
            "hanging loop, 8 in across",
        svg=lambda: V.dishcloth(w_label="8 in", caption="100% cotton"),
        cta_title="first project done?",
        cta_text="show it off in the cozy crochet club app; beginners get the warmest welcome there, and the app "
                 "is free.",
    ),
    # ------------------------------------------------------------------ 11
    dict(
        slug="teacup-coasters",
        name="Teacup Coasters",
        seo_title="Teacup Coasters: Free Round Crochet Coaster Pattern",
        meta="Free crochet coaster pattern: round double crochet coasters in cotton with a plain or scalloped edge. "
             "Four rounds and a border, a set of four in an evening.",
        kicker="free crochet coaster pattern",
        level="beginner",
        iso_time="PT30M",
        cats=["home", "beginner"],
        card_meta="worsted cotton · 4.5 in",
        dek="round double crochet coasters in cotton, four rounds and a border, with a plain edge or a little "
            "scalloped one; a set of four takes an evening.",
        about=[
            "Coasters are the perfect first project in the round. Each one is four rounds of double crochet, adding "
            "twelve stitches every round, then a border. You'll learn the magic ring, joining rounds and spacing "
            "increases, and you'll have something useful by the end of the evening.",
            "Make the middle in one colour and the scalloped edge in another, or make a set of four that swap the "
            "two colours around.",
        ],
        facts=[
            ("skill level", "beginner; magic ring, double crochet, working in rounds"),
            ("finished size", "about 4.5 in across with the plain edge, 5 in with scallops"),
            ("hook", "4.5mm (US 7)"),
            ("yarn", "worsted weight (#4) 100% cotton, about 18 to 23 yd per coaster"),
            ("gauge", "rounds 1 and 2 = about 2 in (5 cm) across"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        abbr=[("mr", "magic ring"), ("ch", "chain"), ("sc", "single crochet"), ("dc", "double crochet"),
              ("sk", "skip"), ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "The ch 3 at the start of each round counts as a dc. It stands in the same stitch as the join, so it is "
            "the first stitch of the round.",
            "Join each round with a sl st into the top of the ch 3.",
            "Count every round. Twelve more stitches each round is what keeps the circle flat.",
            "Cotton is the right yarn here: it soaks up drips and won't melt under a hot mug.",
        ],
        sections=[
            dict(h="coaster", lines=[
                "Rnd 1: Make a magic ring. Ch 3 (counts as a dc), 11 dc in the ring. Pull the ring closed and join "
                "with a sl st to the top of the ch 3. {12 sts}",
                "Rnd 2: Ch 3, dc in the same st as the join, 2 dc in each st around. Join. {24 sts}",
                "Rnd 3: Ch 3, 2 dc in the next st, *dc in the next st, 2 dc in the next st* around. Join. {36 sts}",
                "Rnd 4: Ch 3, dc in the next st, 2 dc in the next st, *dc in the next 2 sts, 2 dc in the next st* "
                "around. Join. {48 sts}",
            ], tip="Lay it flat. If the edge waves, the increases are too loose or there's an extra stitch; if it cups "
                   "into a bowl, a stitch is missing. 48 is the magic number."),
            dict(h="edge, choose one", lines=[
                "**Plain edge:** Ch 1, sc in each st around. Join with a sl st to the first sc and fasten off. {48 sc}",
                "**Scalloped edge:** Ch 1, sc in the same st as the join. *Sk the next st, 5 dc in the next st, sk the "
                "next st, sc in the next st* 11 times. Sk the next st, 5 dc in the next st, sk the last st. Join with "
                "a sl st to the first sc and fasten off. {12 scallops}",
                "Weave in the ends. Pressing with a warm iron over a damp cloth flattens the scallops nicely.",
            ]),
        ],
        faq=[
            ("Can I use acrylic yarn for coasters?",
             "It's better not to. Acrylic doesn't absorb drips and can melt or go shiny under a hot mug. Use 100% cotton."),
            ("Why is my coaster wavy?",
             "The increases are a little loose or there are extra stitches. Count to 48 on round 4, and if it still "
             "waves, try a hook half a size smaller."),
            ("How do I make a bigger one, like a trivet?",
             "Keep adding 12 stitches a round: round 5 is *dc in the next 3 sts, 2 dc in the next st* around (60 "
             "sts), round 6 is *dc in the next 4 sts, 2 dc in the next st* around (72 sts). Six rounds and a border "
             "make a mat about 6.5 in across. For hot pans, make it with two strands of cotton held together and a "
             "6mm hook."),
            ("How many coasters does one ball of cotton make?",
             "A standard 2.5 oz (70 g) ball of worsted cotton, about 120 yd, makes 5 or 6."),
            ("How long does one coaster take?",
             "About 20 to 30 minutes."),
        ],
        related=["kitchen-garden-dishcloth", "sugar-cube-solid-granny-square", "little-love-heart"],
        supplies=["worsted weight 100% cotton yarn, about 20 yd per coaster"],
        tools=["4.5mm (US 7) crochet hook", "tapestry needle"],
        yield_="1 coaster",
        alt="Drawing of two Teacup Coasters, one plain in clay and one cream with a scalloped edge, 4.5 in across",
        svg=lambda: V.coasters(w_label="4.5 in", caption="set of four"),
        cta_title="tea's ready",
        cta_text="share your set in the cozy crochet club app and save the pattern for your next batch; the app "
                 "is free.",
    ),
    # ------------------------------------------------------------------ 12
    dict(
        slug="farmers-market-bag",
        name="Farmers Market Bag",
        seo_title="Farmers Market Bag: Free Crochet Mesh Market Bag Pattern",
        meta="Free crochet market bag pattern in cotton: a round double crochet base, a stretchy chain mesh body and "
             "sturdy single crochet handles. Folds into a pocket.",
        kicker="free crochet market bag pattern",
        level="easy",
        iso_time="PT4H",
        cats=["bags"],
        card_meta="worsted cotton · stretches a lot",
        dek="a stretchy mesh produce bag in cotton: a round double crochet base, a chain mesh body that holds far more "
            "than it looks like it should, and sturdy handles.",
        about=[
            "Market bags look intricate, but the mesh is just chains and single crochets: each round, you chain five "
            "and anchor it into the loop below. The base is a flat circle of double crochet so the bag sits up when "
            "it's full, and the handles are worked straight into the last rounds, with nothing to sew on.",
            "Empty, it scrunches into a coat pocket. Full, it stretches to carry a week of fruit and vegetables.",
        ],
        facts=[
            ("skill level", "easy; working in rounds, chain loops, single and double crochet"),
            ("finished size", "base about 6.25 in across; body about 13 in tall before it stretches, plus 6 in handles"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4) 100% cotton, about 170 yd (two 120 yd balls)"),
            ("gauge", "rounds 1 to 3 of the base = 3 in (7.5 cm) across"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        abbr=[("mr", "magic ring"), ("ch", "chain"), ("sc", "single crochet"), ("dc", "double crochet"),
              ("sk", "skip"), ("sl st", "slip stitch"), ("st(s)", "stitch(es)"),
              ("ch-5 loop", "the loop made by 5 chains")],
        notes=[
            "Every round is joined with a sl st. The ch 3 at the start of a dc round counts as a dc; the ch 1 at the "
            "start of a sc round does not count.",
            "In the mesh, each sc goes into a ch-5 loop of the round below, around the chains, not into a single chain.",
            "Keep the mesh chains relaxed. Cotton has very little give, and tight chains make a stiff bag that won't "
            "stretch.",
        ],
        sections=[
            dict(h="base", lines=[
                "Rnd 1: Make a magic ring. Ch 3 (counts as a dc), 11 dc in the ring. Join with a sl st to the top of "
                "the ch 3. {12 sts}",
                "Rnd 2: Ch 3, dc in the same st, 2 dc in each st around. Join. {24 sts}",
                "Rnd 3: Ch 3, 2 dc in the next st, *dc in the next st, 2 dc in the next st* around. Join. {36 sts}",
                "Rnd 4: Ch 3, dc in the next st, 2 dc in the next st, *dc in the next 2 sts, 2 dc in the next st* "
                "around. Join. {48 sts}",
                "Rnd 5: Ch 3, dc in the next 2 sts, 2 dc in the next st, *dc in the next 3 sts, 2 dc in the next st* "
                "around. Join. {60 sts}",
                "Rnd 6: Ch 3, dc in the next 3 sts, 2 dc in the next st, *dc in the next 4 sts, 2 dc in the next st* "
                "around. Join. {72 sts}",
            ]),
            dict(h="mesh body", lines=[
                "Rnd 7: Ch 1, sc in the same st as the join. *Ch 5, sk the next 2 sts, sc in the next st* 23 times, "
                "ch 5, sk the last 2 sts. Join with a sl st to the first sc. {24 loops}",
                "Rnd 8: Sl st in the next 3 ch to reach the middle of the first loop. Ch 1, sc in the same loop. "
                "*Ch 5, sc in the next loop* 23 times, ch 5. Join with a sl st to the first sc. {24 loops}",
                "Rnds 9–24: Repeat round 8.",
            ], tip="For a deeper bag, add more mesh rounds; each one adds about 0.75 in and uses about 5 yd of yarn."),
            dict(h="top and handles", lines=[
                "Rnd 25: Ch 1, 3 sc in each ch-5 loop around. Join with a sl st to the first sc. {72 sts}",
                "Rnds 26–28: Ch 1, sc in each st around. Join. {72 sts}",
                "Rnd 29: Ch 1, sc in the first 9 sts, ch 50, sk the next 18 sts, sc in the next 18 sts, ch 50, sk the "
                "next 18 sts, sc in the last 9 sts. Join. {36 sc and two ch-50 handles}",
                "Rnd 30: Ch 1, sc in each sc and each ch around. Join. {136 sts}",
                "Rnds 31–32: Ch 1, sc in each st around. Join. Fasten off and weave in the ends. {136 sts}",
            ], tip="For a shoulder bag, chain 80 for each handle instead of 50; rounds 30 to 32 will then have 196 sts."),
        ],
        faq=[
            ("How much can a crochet market bag hold?",
             "A lot: the mesh stretches to two or three times its size. Cotton is strong, so a full bag of produce is "
             "no problem; for heavy things like bottles, add an extra round to the handles."),
            ("Can I use acrylic yarn?",
             "You can, but acrylic stretches more under weight, so the bag gets longer every time you fill it. Cotton "
             "or a cotton blend keeps its shape much better."),
            ("How do I get an even mesh?",
             "Keep the chains the same size, don't pull the yarn tight as you chain, and make sure each sc goes "
             "around the whole loop. A wash and a flat dry evens out the rest."),
            ("Can I make a smaller produce bag?",
             "Yes. Stop the base after round 4 (48 sts), make 16 loops in round 7, and work about 12 mesh rounds. "
             "Close the top with 3 sc in each loop (48 sts) and thread a crochet chain through the last mesh round "
             "as a drawstring."),
            ("How long does it take?",
             "About 3 to 4 hours. The mesh rounds go quickly once you find the rhythm."),
        ],
        related=["sunday-bucket-hat", "kitchen-garden-dishcloth", "sugar-cube-solid-granny-square"],
        supplies=["worsted weight 100% cotton yarn, about 170 yd"],
        tools=["5mm (US H-8) crochet hook", "tapestry needle"],
        yield_="1 market bag",
        alt="Drawing of the Farmers Market Bag, a cream mesh crochet bag with sage green handles, about 13 in tall",
        svg=lambda: V.market_bag(h_label="13 in", caption="stretches a lot"),
        cta_title="take it to the market",
        cta_text="and then post a photo of it full of oranges in the cozy crochet club app; the app is free.",
    ),
    # ------------------------------------------------------------------ 13
    dict(
        slug="little-love-heart",
        name="Little Love Heart",
        seo_title="Little Love Heart: Free Easy Crochet Heart Pattern",
        meta="Free easy crochet heart pattern worked in a single round into a magic ring, about 3 in wide in worsted "
             "yarn. Use them for garlands, cards, bookmarks and appliqué.",
        kicker="free crochet heart pattern",
        level="beginner",
        iso_time="PT10M",
        cats=["accessories", "beginner"],
        card_meta="worsted · 10 minutes",
        dek="a little flat heart made in one round into a magic ring; about ten minutes each, with endless uses from "
            "garlands to gift tags.",
        about=[
            "All of this heart happens in one round. You work a fan of tall and short stitches into a magic ring, "
            "and when you pull the ring tight they arrange themselves into a heart: treble crochets make the two "
            "curves at the top, and a single double treble makes the point.",
            "Make a handful from leftover yarn and string them into a garland, glue one to a card, or sew one onto a "
            "hat or a bag.",
        ],
        facts=[
            ("skill level", "beginner; magic ring, double and treble crochet"),
            ("finished size", "about 3 in wide in worsted yarn"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4), about 5 yd per heart; scraps are perfect"),
            ("gauge", "not important; finer yarn and a smaller hook just make a smaller heart"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        abbr=[("mr", "magic ring"), ("ch", "chain"), ("dc", "double crochet"),
              ("tr", "treble crochet, yarn over twice"), ("dtr", "double treble, yarn over three times"),
              ("sl st", "slip stitch")],
        notes=[
            "Every stitch goes into the magic ring, not into the stitches before it.",
            "Leave a 6 in tail when you make the ring. Pulling it tight at the end is what shapes the heart, so "
            "don't close the ring until the last step.",
            "For a tr, yarn over twice before inserting the hook; for a dtr, three times. Pull up a loop, then "
            "yarn over and pull through two loops at a time until one loop is left.",
        ],
        sections=[
            dict(h="heart", lines=[
                "Make a magic ring, leaving a 6 in tail.",
                "Ch 3, then work 4 tr and 3 dc into the ring.",
                "Ch 1, work 1 dtr into the ring, ch 1. This is the point of the heart.",
                "Work 3 dc and 4 tr into the ring.",
                "Ch 3 and sl st into the ring.",
                "Pull the tail firmly to close the ring; the two ch 3s meet and draw down into the dip at the top of "
                "the heart. Fasten off, leaving a tail if you want to sew the heart onto something.",
            ], tip="If the point looks soft, give the dtr a gentle tug downward and the dip a tug upward, then press "
                   "the heart under a book for an hour."),
        ],
        extras=[dict(id="ways-to-use-them", title="ways to use them", paras=[
            "**Garland:** make 8 to 10 hearts. Ch 30, then *sl st into the top dip of a heart, ch 15* for each heart. "
            "Ch 30 more and fasten off.",
            "**Bookmark:** after the last sl st, ch 50 and fasten off; sew a second heart to the end of the chain.",
            "**Cards and gifts:** a dot of fabric glue holds a heart on card, and a heart sewn to a beanie cuff makes "
            "a sweet finishing touch.",
            "**Outline:** with a contrast colour, surface slip stitch around the edge for a crisp border.",
        ])],
        faq=[
            ("How do I make the heart bigger?",
             "Use thicker yarn and a bigger hook; bulky yarn with a 6.5mm hook makes a heart about 4.5 in wide. Or "
             "work a round of sc around the finished heart, with 2 sc in each tr along the top curves."),
            ("Why doesn't my heart look like a heart?",
             "Usually the ring isn't pulled tight enough, or a stitch is missing. Count: ch 3, 4 tr, 3 dc, ch 1, dtr, "
             "ch 1, 3 dc, 4 tr, ch 3. Then pull the tail firmly."),
            ("Can I use cotton?",
             "Yes. Cotton gives a crisp, flat heart that's great for appliqué and cards; acrylic gives a softer, "
             "puffier one."),
            ("How many hearts does a ball of yarn make?",
             "Plenty. At about 5 yd each, a 100 yd ball makes around 20."),
        ],
        related=["teacup-coasters", "toadstool-buddy", "snowdrop-twist-ear-warmer"],
        supplies=["worsted weight yarn, about 5 yd per heart"],
        tools=["5mm (US H-8) crochet hook", "tapestry needle"],
        yield_="1 heart",
        alt="Drawing of the Little Love Heart, a rose pink crochet heart about 3 in wide",
        svg=lambda: V.heart(w_label="3 in", caption="worsted"),
        cta_title="made a whole garland?",
        cta_text="share it in the cozy crochet club app; small makes count too, and the app is free.",
    ),
]
