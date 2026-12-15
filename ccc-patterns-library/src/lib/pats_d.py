"""Amigurumi mushroom, Christmas tree, ear warmer, fingerless gloves."""
import svg as V

PATTERNS = [
    # ------------------------------------------------------------------ 14
    dict(
        slug="toadstool-buddy",
        name="Toadstool Buddy",
        seo_title="Toadstool Buddy: Free Amigurumi Mushroom Crochet Pattern",
        meta="Free amigurumi mushroom pattern for beginners: a little spotted toadstool with a smiling face, worked in "
             "spiral rounds of single crochet. About 3.5 in tall.",
        kicker="free amigurumi mushroom pattern",
        level="beginner",
        iso_time="PT2H",
        cats=["amigurumi", "beginner"],
        card_meta="worsted · 3.5 in tall",
        dek="a little spotted toadstool with a sleepy smile, crocheted in spiral rounds of single crochet; a good "
            "first amigurumi, about two hours.",
        about=[
            "If you've never made amigurumi, start here. The cap and the stem are both simple spirals of single "
            "crochet: increase to make a circle, work even to make the sides, decrease to close. One round in the "
            "back loops gives each piece a crisp edge.",
            "The face goes on the stem, so it peeks out from under the cap. Embroider the eyes if it's for a small "
            "child; safety eyes are fine for everyone else.",
        ],
        facts=[
            ("skill level", "beginner; magic ring, single crochet in a spiral, increases and decreases"),
            ("finished size", "about 3.5 in (9 cm) tall"),
            ("hook", "3.5mm (US E-4)"),
            ("yarn", "worsted weight (#4): red, about 25 yd; cream, about 15 yd; scraps of white, black and pink"),
            ("gauge", "not critical; the stitches should be tight enough that the stuffing doesn't show"),
            ("you'll need", "fiberfill, stitch marker, tapestry needle, two 6mm safety eyes or black yarn"),
        ],
        abbr=[("mr", "magic ring"), ("sc", "single crochet"), ("inc", "2 sc in the same st"),
              ("dec", "invisible decrease: sc 2 together through the front loops only"),
              ("blo", "back loop only"), ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "Work in a continuous spiral; don't join the rounds. Put a marker in the first stitch of each round and "
            "move it up as you go.",
            "Use a hook smaller than the yarn label suggests, so the fabric is firm.",
            "For the invisible decrease, insert the hook into the front loops only of the next 2 sts, yarn over and "
            "pull through both, then yarn over and pull through the 2 loops on the hook. It leaves no gap.",
        ],
        sections=[
            dict(h="cap, in red", lines=[
                "Rnd 1: 6 sc in a magic ring. {6 sts}",
                "Rnd 2: Inc in each st around. {12 sts}",
                "Rnd 3: *Sc 1, inc* 6 times. {18 sts}",
                "Rnd 4: *Sc 2, inc* 6 times. {24 sts}",
                "Rnd 5: *Sc 3, inc* 6 times. {30 sts}",
                "Rnd 6: *Sc 4, inc* 6 times. {36 sts}",
                "Rnds 7–11: Sc in each st around. {36 sts}",
                "Rnd 12: Working in the back loops only, *sc 4, dec* 6 times. {30 sts}",
                "Rnd 13: *Sc 3, dec* 6 times. {24 sts}",
                "Rnd 14: *Sc 2, dec* 6 times. {18 sts}",
                "Sl st into the next st and fasten off. Stuff the cap lightly, so it stays domed on top and flat underneath.",
            ]),
            dict(h="stem, in cream", lines=[
                "Rnd 1: 6 sc in a magic ring. {6 sts}",
                "Rnd 2: Inc in each st around. {12 sts}",
                "Rnd 3: *Sc 1, inc* 6 times. {18 sts}",
                "Rnd 4: Sc in the back loop of each st around. This makes the flat bottom. {18 sts}",
                "Rnds 5–11: Sc in each st around. {18 sts}",
                "Add the face between rounds 8 and 9: safety eyes 4 sts apart, or two small ovals embroidered in "
                "black. Stitch a tiny smile below them and a few pink stitches for cheeks.",
                "Sl st into the next st and fasten off, leaving a 12 in tail. Stuff the stem firmly, keeping the "
                "bottom flat.",
            ]),
            dict(h="spots and finishing", lines=[
                "**Small spots, make 4 in white:** 6 sc in a magic ring, sl st to the first sc and fasten off with a tail.",
                "**Big spots, make 3 in white:** 6 sc in a magic ring, inc in each st around (12 sts), sl st to the "
                "first sc and fasten off with a tail.",
                "Sew the spots onto the cap, spaced unevenly; real toadstools are never tidy.",
                "Pin the stem into the opening under the cap, 18 sts to 18 sts, and sew all the way around with the "
                "stem's tail. Add a little more stuffing before you close it if it needs it.",
                "Weave in all the ends.",
            ]),
        ],
        faq=[
            ("Is this a good first amigurumi?",
             "Yes. It's all single crochet, the shapes are simple and there are only two main pieces. If you can make "
             "a flat circle, you can make this."),
            ("Why can I see stuffing between my stitches?",
             "The stitches are too loose for the yarn. Go down a hook size, or try wrapping the yarn the other way "
             "around the hook (called yarn under), which makes tighter stitches."),
            ("Are safety eyes safe for babies?",
             "Not for babies and children under 3, because they can come loose if chewed. Embroider the eyes with "
             "black yarn instead."),
            ("Can I make a whole mushroom family?",
             "Yes. For a smaller one, increase the cap only to 30 sts, work 4 even rounds, then decrease in the back "
             "loops to 24, 18 and 12. Make the stem with 12 sts by skipping round 3. For a bigger one, use bulky yarn "
             "and a 5mm hook."),
            ("How long does it take?",
             "About 2 hours, including the sewing."),
        ],
        related=["little-pine-christmas-tree", "little-love-heart", "teacup-coasters"],
        supplies=["worsted weight yarn in red, cream, white, black and pink", "fiberfill stuffing",
                  "two 6mm safety eyes (optional)"],
        tools=["3.5mm (US E-4) crochet hook", "stitch marker", "tapestry needle"],
        yield_="1 amigurumi mushroom",
        alt="Drawing of the Toadstool Buddy, a red amigurumi mushroom with white spots and a smiling cream stem, "
            "3.5 in tall",
        svg=lambda: V.mushroom(h_label="3.5 in", caption="amigurumi"),
        cta_title="give it a name",
        cta_text="then introduce it to the club in the cozy crochet club app; amigurumi always gets a lot of love "
                 "there, and the app is free.",
    ),
    # ------------------------------------------------------------------ 15
    dict(
        slug="little-pine-christmas-tree",
        name="Little Pine Christmas Tree",
        seo_title="Little Pine Christmas Tree: Free Amigurumi Crochet Pattern",
        meta="Free crochet Christmas tree pattern: a small amigurumi pine with a star on top, worked in one spiral "
             "cone. About 4.5 in tall; a decoration or an ornament.",
        kicker="free crochet christmas tree pattern",
        level="easy",
        iso_time="PT2H",
        cats=["christmas", "amigurumi"],
        card_meta="worsted · 4.5 in tall",
        dek="a small amigurumi christmas tree worked from the tip down in one spiral cone, with a flat base, a "
            "little star and a garland; for a shelf or the tree.",
        about=[
            "The tree is a single piece: you start at the tip and add three stitches every other round, which makes "
            "a neat, slim cone. One round in the back loops turns the corner into a flat base, so it stands on a "
            "shelf or a desk on its own.",
            "Decorate it with a chain garland and a few French knots or beads, or leave off the trunk and add a loop "
            "to hang it on the big tree.",
        ],
        facts=[
            ("skill level", "easy; magic ring, single crochet in a spiral, increases and decreases"),
            ("finished size", "about 4.5 in (11.5 cm) tall including the star"),
            ("hook", "3.5mm (US E-4)"),
            ("yarn", "worsted weight (#4): green, about 30 yd; scraps of yellow, brown and a garland colour"),
            ("gauge", "not critical; aim for tight stitches"),
            ("you'll need", "fiberfill, stitch marker, tapestry needle, small beads or buttons for baubles"),
        ],
        abbr=[("mr", "magic ring"), ("ch", "chain"), ("sc", "single crochet"), ("hdc", "half double crochet"),
              ("inc", "2 sc in the same st"), ("dec", "invisible decrease"), ("blo", "back loop only"),
              ("sl st", "slip stitch"), ("st(s)", "stitch(es)")],
        notes=[
            "Work in a continuous spiral without joining. Move your marker up every round.",
            "Increases happen on every other round; the plain rounds in between keep the cone slim.",
            "Start stuffing once the cone is wide enough to reach inside, and push the stuffing up into the tip "
            "with the end of a pencil.",
        ],
        sections=[
            dict(h="tree, in green", lines=[
                "Rnd 1: 6 sc in a magic ring. {6 sts}",
                "Rnd 2: *Sc 1, inc* 3 times. {9 sts}",
                "Rnd 3: Sc in each st around. {9 sts}",
                "Rnd 4: *Sc 2, inc* 3 times. {12 sts}",
                "Rnd 5: Sc in each st around. {12 sts}",
                "Rnd 6: *Sc 3, inc* 3 times. {15 sts}",
                "Rnd 7: Sc in each st around. {15 sts}",
                "Rnds 8–17: Keep going the same way: an increase round with one more sc between the incs, then a "
                "plain round. Round 16 is *sc 8, inc* 3 times. {30 sts}",
                "Rnd 18: Working in the back loops only, *sc 3, dec* 6 times. {24 sts}",
                "Rnd 19: *Sc 2, dec* 6 times. {18 sts}",
                "Rnd 20: *Sc 1, dec* 6 times. Finish stuffing firmly, keeping the base flat. {12 sts}",
                "Rnd 21: Dec 6 times. {6 sts}",
                "Fasten off. Thread the tail through the front loops of the last 6 sts, pull tight to close, and "
                "weave in the end.",
            ]),
            dict(h="star, in yellow", lines=[
                "Make a magic ring. *Ch 3, sl st in the 2nd ch from the hook, hdc in the next ch, sl st into the "
                "ring* 5 times. {5 points}",
                "Pull the ring closed and fasten off, leaving a tail. Sew the star to the tip of the tree.",
            ]),
            dict(h="trunk, in brown (optional)", lines=[
                "Rnd 1: 6 sc in a magic ring. {6 sts}",
                "Rnd 2: Inc in each st around. {12 sts}",
                "Rnd 3: Sc in the back loop of each st around. {12 sts}",
                "Rnds 4–5: Sc in each st around. {12 sts}",
                "Fasten off with a long tail, stuff lightly and sew the open end to the centre of the base.",
            ], tip="A spoonful of plastic pellets in a little fabric pouch inside the trunk keeps the tree from "
                   "toppling over."),
            dict(h="decorating", lines=[
                "**Garland:** with a contrast colour, ch 70. Wind it around the tree in a loose spiral from top to "
                "bottom and tack it down with a few stitches.",
                "**Baubles:** sew on small beads or buttons, or make French knots in red, cream and yellow.",
                "**Ornament version:** skip the trunk and sew a 6 in loop of thread through the star.",
            ]),
        ],
        faq=[
            ("How long does the tree take?",
             "About 2 hours for the tree and star, a little more with the trunk and decorations."),
            ("Can I make it bigger?",
             "Keep the same rhythm, an increase round then a plain round, until the tree is as tall as you like. Stop "
             "on a round with a multiple of 6 stitches, like 36 or 42, then decrease 6 sts every round for the base, "
             "starting with a round in the back loops. Bulky yarn and a 5mm hook also make a bigger tree."),
            ("Is it safe for young children?",
             "Leave off the beads and buttons for little ones and embroider the baubles instead; small parts can be "
             "a choking hazard for children under 3."),
            ("What yarn works best?",
             "A smooth worsted cotton or acrylic in a deep green. Cotton shows the stitches crisply; a slightly fuzzy "
             "acrylic looks more like a real fir."),
        ],
        related=["toadstool-buddy", "little-love-heart", "snowdrop-twist-ear-warmer"],
        supplies=["worsted weight yarn in green, yellow and brown", "fiberfill stuffing", "small beads (optional)"],
        tools=["3.5mm (US E-4) crochet hook", "stitch marker", "tapestry needle"],
        yield_="1 small christmas tree",
        alt="Drawing of the Little Pine Christmas Tree, a green amigurumi tree with a yellow star, garland and "
            "baubles, 4.5 in tall",
        svg=lambda: V.tree(h_label="4.5 in", caption="amigurumi"),
        cta_title="a whole forest?",
        cta_text="make three in different greens and share your little forest in the cozy crochet club app; it's free.",
    ),
    # ------------------------------------------------------------------ 16
    dict(
        slug="snowdrop-twist-ear-warmer",
        name="Snowdrop Twist Ear Warmer",
        seo_title="Snowdrop Twist Ear Warmer: Free Crochet Headband Pattern",
        meta="Free crochet ear warmer pattern with a front twist: one stretchy strip of single crochet in the back "
             "loops, folded and sewn. Child, adult and adult large.",
        kicker="free crochet ear warmer pattern",
        level="beginner",
        iso_time="PT1H30M",
        cats=["accessories", "beginner"],
        card_meta="worsted · 3 sizes",
        dek="a stretchy ribbed band worked flat in single crochet through the back loops, then folded into a twist at "
            "the front and sewn; three sizes.",
        about=[
            "This ear warmer is one long strip of single crochet in the back loops, which makes a ribbed, springy "
            "fabric that hugs the head. The twist at the front is just a clever fold: the two ends hook into each "
            "other before you sew them, so it looks far fancier than the crochet is.",
            "It's a good use for a single skein of something soft, and a quick gift for anyone who won't wear a hat.",
        ],
        facts=[
            ("skill level", "beginner; chain, single crochet, a little sewing"),
            ("finished size", "4 in wide; about 15.5 [17.75, 19] in around after the twist, unstretched"),
            ("hook", "5mm (US H-8)"),
            ("yarn", "worsted weight (#4), about 85 [100, 110] yd"),
            ("gauge", "16 sts and 18 rows = 4 in (10 cm), working in the back loops"),
            ("you'll need", "tapestry needle, scissors, a couple of clips or pins"),
        ],
        sizes=dict(
            cols=["size", "fits head", "rows", "strip length", "yarn"],
            rows=[
                ["child", "19–20 in", "74", "16.5 in", "85 yd"],
                ["adult", "21–22.5 in", "84", "18.75 in", "100 yd"],
                ["adult l", "23–24 in", "90", "20 in", "110 yd"],
            ],
            note="Numbers in the pattern are written child [adult, adult l]. The twist uses about an inch of the strip, "
                 "and the ribbing stretches, so the band should look a few inches smaller than the head.",
        ),
        abbr=[("ch", "chain"), ("sc", "single crochet"), ("blo", "back loop only"), ("st(s)", "stitch(es)")],
        notes=[
            "The ch 1 at the start of each row does not count as a stitch.",
            "Work every sc into the back loop only. The ridges this makes are what let the band stretch around "
            "the head.",
            "Count to 16 every few rows; the last stitch of a row is the easy one to miss.",
        ],
        sections=[
            dict(h="band", lines=[
                "Ch 17.",
                "Row 1: Sc in the 2nd ch from the hook and in each ch across. {16 sts}",
                "Row 2: Ch 1, turn. Sc in the back loop of each st across. {16 sts}",
                "Rows 3–74 [84, 90]: Repeat row 2. Fasten off, leaving a 16 in tail for sewing.",
            ], tip="Wrap the strip around the head before you fasten off. The ends should meet with a gentle stretch; "
                   "add or take away a few rows if they don't."),
            dict(h="twist and sew", lines=[
                "Lay the strip flat with the short ends to your left and right.",
                "Fold the left end in half lengthwise, bringing the top edge down to the bottom edge.",
                "Fold the right end in half the other way, bringing the bottom edge up to the top edge.",
                "Slide the two folded ends into each other so they interlock like two hooked fingers, overlapping by "
                "about 1 in. Clip them in place.",
                "With the tail, sew through all four layers along the overlap, then sew across once more. Weave in "
                "the ends.",
                "Turn the band inside out, so the seam sits on the inside and the twist at the front.",
            ]),
        ],
        faq=[
            ("How do I make the twist look neat?",
             "Fold each end exactly in half, and make sure the folds hook fully into each other before you sew. Sew "
             "through all four layers twice, then turn the band so the seam is inside."),
            ("Can I make it wider?",
             "Yes: add 4 chains for each extra inch of width. A 5 in band (ch 21) covers the ears better on very cold "
             "days and takes about 25% more yarn."),
            ("What yarn is warmest?",
             "Wool or a wool blend is warmest and still breathes. For sensitive skin, a soft acrylic or merino blend "
             "is a good choice."),
            ("How long does it take?",
             "About 1.5 to 2 hours."),
            ("Can I make it without the twist?",
             "Sure. Sew the short ends together flat for a plain band, or wrap the seam a few times with yarn for a "
             "bow look."),
        ],
        related=["oatmilk-ribbed-beanie", "library-fingerless-gloves", "fireside-scarf"],
        supplies=["worsted weight yarn, about 100 yd for the adult size"],
        tools=["5mm (US H-8) crochet hook", "tapestry needle"],
        yield_="1 ear warmer",
        alt="Drawing of the Snowdrop Twist Ear Warmer, a berry pink ribbed crochet headband with a twist at the front",
        svg=lambda: V.ear_warmer(w_label="about 18 in around", caption="adult"),
        cta_title="cold ears, sorted",
        cta_text="post yours in the cozy crochet club app and see the colours other people chose; it's free.",
    ),
    # ------------------------------------------------------------------ 17
    dict(
        slug="library-fingerless-gloves",
        name="Library Fingerless Gloves",
        seo_title="Library Fingerless Gloves: Free Easy Crochet Gloves Pattern",
        meta="Free easy crochet fingerless gloves pattern: a ribbed rectangle of half double crochet, seamed with a "
             "thumb hole. Two sizes, no shaping, about an hour per glove.",
        kicker="free crochet fingerless gloves pattern",
        level="beginner",
        iso_time="PT2H",
        cats=["accessories", "beginner"],
        card_meta="worsted · 2 sizes",
        dek="ribbed fingerless gloves made from a simple rectangle of half double crochet in the back loops, seamed "
            "up the side with a gap for the thumb; two sizes.",
        about=[
            "Each glove is a rectangle. The rows run from the wrist to the knuckles, and working in the back loops "
            "makes stretchy ribs that hug the hand. Fold it in half, sew up the side, leave a gap for your thumb, and "
            "that's it: no shaping and no rounds.",
            "Both gloves are made the same way, so there's no left or right. They're warm enough for a cold library "
            "or an early bus, and you can still turn pages and use your phone.",
        ],
        facts=[
            ("skill level", "beginner; chain, half double crochet, a little seaming"),
            ("finished size", "about 7 in long; 7.25 [8] in around the palm, unstretched"),
            ("hook", "5.5mm (US I-9)"),
            ("yarn", "worsted weight (#4), about 110 [120] yd for the pair"),
            ("gauge", "14 hdc and 11 rows = 4 in (10 cm), working in the back loops"),
            ("you'll need", "tapestry needle, scissors"),
        ],
        sizes=dict(
            cols=["size", "palm around", "rows", "glove around", "yarn for the pair"],
            rows=[
                ["s/m", "7–7.75 in", "20", "7.25 in", "110 yd"],
                ["l", "8–8.75 in", "22", "8 in", "120 yd"],
            ],
            note="Numbers in the pattern are written s/m [l]. Measure around the widest part of the palm, just below "
                 "the knuckles. The ribbing stretches, so a snug glove stays put.",
        ),
        abbr=[("ch", "chain"), ("hdc", "half double crochet"), ("blo", "back loop only"), ("st(s)", "stitch(es)")],
        notes=[
            "The ch 1 at the start of each row does not count as a stitch.",
            "Work every hdc in the back loop only to make the ribs.",
            "Leave long tails at the start and the end; they're what you sew the seam with.",
        ],
        sections=[
            dict(h="glove, make 2", lines=[
                "Ch 26, leaving a 12 in tail.",
                "Row 1: Hdc in the 3rd ch from the hook and in each ch across. The 2 skipped chains do not count as a "
                "stitch. {24 sts}",
                "Row 2: Ch 1, turn. Hdc in the back loop of each st across. {24 sts}",
                "Rows 3–20 [22]: Repeat row 2. Fasten off, leaving a 16 in tail.",
            ], tip="Wrap the rectangle around your hand before you fasten off. It should meet around the palm with a "
                   "little stretch."),
            dict(h="seam and thumb hole", lines=[
                "Fold the rectangle in half so the first and last rows meet, with the right side inside.",
                "Pick the short edge that will be the wrist. Starting there, whip stitch the edges together through "
                "14 sts with the long tail.",
                "Leave the next 5 sts open for the thumb.",
                "Whip stitch the last 5 sts together with the other tail. Weave in the ends and turn the glove right "
                "side out.",
            ]),
        ],
        extras=[dict(id="make-it-yours", title="make it yours", paras=[
            "**Longer cuffs:** add 7 chains for every 2 in of extra length, and seam the same number of extra "
            "stitches below the thumb.",
            "**A neat finish:** work a round of sc around the thumb hole and around the top edge.",
            "**Stripes:** change colour every 2 rows for thin stripes that run from wrist to knuckles.",
        ])],
        faq=[
            ("Which glove is left and which is right?",
             "Neither. Each glove fits either hand; slide it on with your thumb through the gap."),
            ("Can I type and use my phone in them?",
             "Yes. Your fingers are free from the knuckles up, which is the whole point."),
            ("How do I make them fit a child?",
             "Ch 22 for 20 sts (about 5.75 in long) and work about 18 rows. Seam 11 sts from the wrist, leave 4 open "
             "for the thumb and seam the last 5."),
            ("Wool or acrylic?",
             "Wool or a wool blend is warmest; a soft acrylic is easier to wash. Cotton isn't stretchy enough for "
             "ribbed gloves."),
            ("How long do they take?",
             "About an hour per glove, including the seam."),
        ],
        related=["snowdrop-twist-ear-warmer", "oatmilk-ribbed-beanie", "fireside-scarf"],
        supplies=["worsted weight yarn, about 110 yd for a pair"],
        tools=["5.5mm (US I-9) crochet hook", "tapestry needle"],
        yield_="1 pair of fingerless gloves",
        alt="Drawing of the Library Fingerless Gloves, a pair of ribbed clay-coloured crochet gloves with thumb "
            "holes, 7 in long",
        svg=lambda: V.gloves(l_label="7 in", caption="adult s/m"),
        cta_title="warm hands, free fingers",
        cta_text="share your pair in the cozy crochet club app and keep a row counter going for the second glove; "
                 "it's free.",
    ),
]
