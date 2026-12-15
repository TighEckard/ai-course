"""Category roundups and the hub: copy, and the rules that sort the app's curated picks."""
import re

# order here is the order of the chips and the hub tiles
CATS = {}


def cat(key, **kw):
    kw["key"] = key
    CATS[key] = kw


cat("hats", slug="hats", chip="hats", tag="hats", back="free hat patterns",
    h1="Free Crochet Hat Patterns",
    seo_title="Free Crochet Hat Patterns: Beanies, Bucket Hats and More",
    meta="Free crochet hat patterns with full instructions and size charts: ribbed and chunky beanies, a cotton "
         "bucket hat, Santa hats and more from independent designers.",
    intro=["every hat here is free to read, no sign-up. our own patterns come first, written out round by round "
           "in several sizes; after those are beanies, bucket hats and holiday hats from designers we like."],
    match=lambda c: re.search(r"\b(hat|hats|beanie|beret|bonnet|balaclava)\b", c["title"], re.I)
    and not re.search(r"ornament|amigurumi|\bmini\b", c["title"], re.I),
    groups=[("beanies", r"beanie"), ("bucket hats", r"bucket"), ("holiday hats", r"santa|elf|christmas"),
            ("more hats", r".")],
    guide=[
        ("h2", "Crochet hat sizes at a glance"),
        ("p", "Measure around the head just above the ears. Make beanies 1 to 2 in smaller than that so they stay "
              "on; very stretchy ribbing can go 2 to 3 in smaller. Bucket hats don't stretch, so make those about "
              "the same size as the head."),
        ("table", dict(cols=["who", "head around", "hat height"], rows=[
            ["newborn", "13–14 in", "5–5.5 in"],
            ["baby, 3–6 months", "14–17 in", "5.5–6 in"],
            ["baby, 6–12 months", "16–19 in", "6.5 in"],
            ["toddler", "18–20 in", "7 in"],
            ["child", "19–20.5 in", "7.5 in"],
            ["teen and adult s", "20.5–21.5 in", "8 in"],
            ["adult m", "21.5–22.5 in", "8.5 in"],
            ["adult l", "22.5–24 in", "9 in"],
        ])),
        ("h2", "Which stitch for which hat"),
        ("ul", ["**Back loop half double crochet** makes stretchy vertical ribs. It's the easiest beanie to fit, "
                "see the [Oatmilk Ribbed Beanie](/free-crochet-patterns/oatmilk-ribbed-beanie).",
                "**Single crochet in cotton** holds its shape, so it's the classic for bucket hats like the "
                "[Sunday Bucket Hat](/free-crochet-patterns/sunday-bucket-hat).",
                "**Super bulky yarn** makes a hat in about an hour; try the "
                "[Marshmallow Chunky Beanie](/free-crochet-patterns/marshmallow-chunky-beanie)."]),
    ],
    faq=[
        ("What is the easiest hat to crochet for a beginner?",
         "A hat worked flat as a rectangle and then seamed, like our Oatmilk Ribbed Beanie. It uses one stitch "
         "and there are no rounds or increases to track. When that feels easy, try a hat worked top down in rounds."),
        ("How much yarn does a crochet hat take?",
         "An adult beanie in worsted yarn usually takes 150 to 220 yd, a chunky beanie in super bulky yarn about "
         "80 to 120 yd, and a cotton bucket hat 200 to 260 yd. Each of our patterns lists its own amount per size."),
        ("Should a crochet hat be smaller than my head?",
         "Yes, a little. Make beanies 1 to 2 in smaller than the head measurement, or 2 to 3 in for very stretchy "
         "ribbing. Bucket hats are the exception; they should be about the same size as the head."),
    ])

cat("blankets", slug="blankets", chip="blankets", tag="blankets", back="free blanket patterns",
    h1="Free Crochet Blanket Patterns",
    seo_title="Free Crochet Blanket Patterns: Easy, Chunky and Baby",
    meta="Free crochet blanket patterns with finished sizes and yardage: lemon peel, chunky and V-stitch baby "
         "blankets, a granny square throw and picks from independent designers.",
    intro=["blankets are the biggest thing most of us ever crochet, so every pattern of ours here gives the "
           "finished size, the chain to start with and how much yarn to buy. after those come the blankets from "
           "the app and a few favourites by other designers."],
    match=lambda c: c["category"] == "blankets" or re.search(r"blanket|throw|afghan", c["title"], re.I),
    guide=[
        ("h2", "Crochet blanket sizes"),
        ("table", dict(cols=["blanket", "finished size", "worsted yarn, roughly"], rows=[
            ["lovey", "12 × 12 in", "100–150 yd"],
            ["stroller or car seat", "24 × 30 in", "650–900 yd"],
            ["baby", "30 × 36 in", "900–1,300 yd"],
            ["lap", "36 × 48 in", "1,400–1,900 yd"],
            ["throw", "50 × 60 in", "2,500–3,500 yd"],
            ["twin bed", "66 × 90 in", "4,500–6,000 yd"],
        ])),
        ("p", "Yardage depends a lot on the stitch. Dense stitches like single crochet and lemon peel sit at the "
              "top of each range; open stitches like V-stitch and granny clusters sit at the bottom. Buy all your "
              "yarn from the same dye lot, plus one extra skein."),
    ],
    faq=[
        ("What is the easiest blanket to crochet?",
         "One worked in rows of a single stitch pattern, like a lemon peel or a chunky half double crochet "
         "blanket. Granny squares are easy too, but there's more joining at the end."),
        ("How long does it take to crochet a blanket?",
         "A chunky lap blanket can be done in a weekend. A throw in worsted yarn is usually 20 to 40 hours of "
         "crochet, spread over a few weeks."),
        ("What yarn is best for a baby blanket?",
         "Something soft that survives the washing machine: DK or light worsted acrylic, cotton or superwash "
         "wool. Avoid fluffy yarns that shed, and loose loops that little fingers can catch."),
    ])

cat("granny", slug="granny-squares", chip="granny squares", tag="granny squares", back="free granny square patterns",
    h1="Free Granny Square Patterns",
    seo_title="Free Granny Square Patterns and Projects",
    meta="Free granny square patterns: a solid granny square, the classic square, a picnic blanket made from "
         "squares, plus bags, tops and coasters built from granny squares.",
    intro=["the granny square is the little building block of crochet. learn one, and blankets, bags, tops and "
           "coasters are just squares joined together. here are our own square patterns, the app projects that "
           "use them, and granny square makes from other designers."],
    match=lambda c: re.search(r"granny", c["title"], re.I),
    guide=[
        ("h2", "How a granny square grows"),
        ("p", "In worsted weight yarn with a 5mm hook, a granny square grows by roughly 1 in per round: 4 rounds "
              "is about 4 in across, 6 rounds about 6 in, 8 rounds about 8 in. To size a blanket, divide its "
              "width and length by your square size."),
        ("h3", "Classic or solid?"),
        ("p", "A classic square is made of groups of 3 double crochet with small gaps between them; it's light and "
              "quick. A solid square puts a double crochet in every stitch, so there are no gaps; it's warmer and "
              "better for bags and pillows."),
        ("h3", "Three ways to join"),
        ("ul", ["**Single crochet seam:** strong and quick, leaves a neat raised line on the front.",
                "**Whip stitch:** sewn with a needle through the back loops; nearly flat and invisible.",
                "**Join as you go:** each square is joined to its neighbours on its last round, so there's no "
                "sewing at the end."]),
    ],
    faq=[
        ("How many granny squares do I need for a blanket?",
         "Divide the blanket's width and length by your square size. With 6 in squares, a 30 × 36 in baby blanket "
         "takes 5 × 6 = 30 squares and a 48 × 60 in throw takes 8 × 10 = 80."),
        ("What is the difference between a classic and a solid granny square?",
         "A classic square has groups of 3 double crochet with small gaps between them. A solid square works a "
         "double crochet into every stitch, so there are no gaps."),
        ("How do I stop my granny square from twisting?",
         "Stitches lean slightly in the direction you work, and on big squares that adds up to a twist. Turn your "
         "work at the end of every round, or block the finished square flat."),
    ])

cat("amigurumi", slug="amigurumi", chip="amigurumi", tag="amigurumi", back="free amigurumi patterns",
    h1="Free Amigurumi Patterns",
    seo_title="Free Amigurumi Patterns: Crochet Animals and Plushies",
    meta="{n} free amigurumi patterns: bears, bunnies, cats, sea creatures and keychains from independent "
         "designers, plus our own toadstool buddy and little Christmas tree.",
    intro=["amigurumi are small stuffed toys crocheted in tight spiral rounds. most use the same handful of moves: "
           "a magic ring, single crochet, increases and invisible decreases. our own patterns come first, then "
           "every free amigurumi pattern in the club, grouped by animal."],
    match=lambda c: c["category"] in ("amigurumi", "plushies"),
    groups=[("keychains", r"keychain"), ("bears and pandas", r"bear|panda|koala|teddy"),
            ("cats", r"\bcat\b|kitty"), ("dogs", r"dog|puppy|pug"), ("bunnies and mice", r"bunn|rabbit|mouse|rat\b"),
            ("safari and jungle", r"giraffe|elephant|lion|tiger|zebra|leopard|hippo|gorilla|monkey|sloth"),
            ("sea creatures", r"whale|octopus|jelly|axolotl|turtle|seahorse|stingray|goldfish|seal\b|penguin"),
            ("farm and woodland", r"fox|hedgehog|owl|cow|pig|chick|duck|bee\b|frog|capybara"),
            ("something different", r".")],
    guide=[
        ("h2", "What you need for amigurumi"),
        ("ul", ["**Yarn:** cotton or acrylic in DK or worsted weight. Cotton shows stitches clearly; acrylic is softer.",
                "**Hook:** half to one size smaller than the yarn label suggests, so the stuffing doesn't show "
                "between stitches.",
                "**Stitch marker:** amigurumi is worked in a spiral, so you need one to mark the start of each round.",
                "**Fiberfill stuffing**, a tapestry needle and, for older kids and grown-ups, safety eyes."]),
        ("h2", "Tips for neat amigurumi"),
        ("ul", ["Use the invisible decrease (single crochet two together through the front loops only); it leaves "
                "no gaps.",
                "Stuff firmly as you go, a little at a time, before the opening gets small.",
                "Count every round for the first few toys. One missed increase changes the shape."]),
    ],
    faq=[
        ("Is amigurumi hard for beginners?",
         "Not if you start small. A simple ball or a mushroom uses only single crochet, increases and decreases. "
         "Low-sew and no-sew patterns, where parts are crocheted on rather than sewn, are a good next step."),
        ("What yarn is best for amigurumi?",
         "Cotton or cotton blends show the stitches clearly and don't fuzz; acrylic is softer and cheaper. "
         "Chenille and velvet yarns make very cuddly toys, but the stitches are harder to see."),
        ("Are safety eyes safe for babies?",
         "Safety eyes lock in place but can still work loose with a lot of chewing. For babies and children under "
         "3, embroider the eyes with yarn instead."),
    ])

cat("christmas", slug="christmas", chip="christmas", tag="christmas", back="free christmas patterns",
    h1="Free Christmas Crochet Patterns",
    seo_title="Free Christmas Crochet Patterns: Ornaments, Gnomes, Gifts",
    meta="Free Christmas crochet patterns: a little pine tree, gnomes, Santa and elf ornaments, snowmen, reindeer, "
         "stockings and snowflakes, most quick enough for one evening.",
    intro=["quick makes for the tree, small gifts and stocking fillers; most take an evening or less, which is "
           "exactly what december calls for. our own little pine tree comes first, then {n} free christmas "
           "patterns by other designers, grouped by what they are."],
    match=lambda c: c["category"] == "seasonal" and season(c["title"]) == "christmas",
    groups=[("hats and stockings", r"santa hat|santa beanie|elf hat|stocking"),
            ("gnomes", r"gnome"), ("santa, mrs. claus and elves", r"santa|claus|\belf"),
            ("snowmen, penguins and polar bears", r"snowm|penguin|polar"),
            ("reindeer", r"reindeer|rudolph"), ("trees, stars and snowflakes", r"tree|snowflake|\bstar\b"),
            ("gingerbread, candy canes and nutcrackers", r"gingerbread|candy|nutcracker|peppermint"),
            ("ornaments and more", r".")],
    guide=[
        ("h2", "Christmas crochet that fits in an evening"),
        ("ul", ["**Ornaments and mini hats** take an hour or two each. Work them in cotton so they keep their shape "
                "on the tree, and sew a loop of thread to the top.",
                "**Snowflakes** need stiffening: soak them in fabric stiffener, or equal parts white glue and water, "
                "pin them flat and let them dry.",
                "**Mini stockings** are just the right size for a gift card.",
                "**Little gnomes and trees** make good add-ons to a bigger present."]),
    ],
    faq=[
        ("What can I crochet for Christmas in one evening?",
         "Ornaments, mini Santa hats, snowflakes and small gnomes all take an hour or two. Our Little Pine "
         "Christmas Tree takes about two hours."),
        ("How do I make crochet snowflakes stiff?",
         "Soak the finished snowflake in fabric stiffener, or a mix of equal parts white school glue and water. "
         "Pin it into shape on a foam board and let it dry completely."),
        ("What are good crochet Christmas gifts?",
         "Hats, ear warmers and mug cozies are quick and useful; ornaments and small amigurumi are lovely extras "
         "on top of a bigger present."),
    ])

cat("bags", slug="bags", chip="bags", tag="bags", back="free bag patterns",
    h1="Free Crochet Bag Patterns",
    seo_title="Free Crochet Bag Patterns: Totes, Market Bags, Pouches",
    meta="Free crochet bag patterns: a stretchy mesh market bag, granny square and flower square bags, pouches "
         "and totes, with materials and full instructions.",
    intro=["crochet bags are useful, quick and a good way to show off a stitch. here's our mesh market bag, the "
           "bags and pouches from the app, and more totes and minis from other designers."],
    match=lambda c: c["category"] == "bags" or re.search(r"\b(bag|tote|purse|pouch|backpack)\b", c["title"], re.I),
    guide=[
        ("h2", "Picking yarn for a crochet bag"),
        ("ul", ["**Cotton** is strong, doesn't stretch much and holds its shape. It's the best all-round choice.",
                "**Acrylic** is fine for small bags and pouches, but a full tote will sag.",
                "**T-shirt yarn or cord** makes stiff, structured bags that stand up on their own."]),
        ("p", "For a bag that carries real weight, line it with fabric or give it a fixed strap, such as leather "
              "handles or a sewn webbing strap."),
    ],
    faq=[
        ("What yarn is best for a crochet bag?",
         "Cotton is the favourite: it's strong, doesn't stretch much and holds its shape. Acrylic works for small "
         "bags but tends to sag when the bag is full."),
        ("How do I stop a crochet bag from stretching?",
         "Use cotton, crochet a little tighter than usual, and add a fabric lining or a fixed strap. For a mesh "
         "market bag, some stretch is the whole point."),
        ("Can a crochet bag hold groceries?",
         "A cotton mesh bag with single crochet handles holds a good load of fruit and vegetables. Add an extra "
         "round to the handles if you plan to carry heavy things."),
    ])

cat("scarves", slug="scarves-and-wraps", chip="scarves & wraps", tag="scarves", back="free scarf patterns",
    h1="Free Crochet Scarf and Shawl Patterns",
    seo_title="Free Crochet Scarf Patterns: Easy Scarves, Shawls, Wraps",
    meta="Free crochet scarf patterns for beginners and up: a knit-look scarf worked in short rows, easy shawls, "
         "a pocket scarf and a granny stripe poncho.",
    intro=["a scarf is the classic first project: one rectangle, no shaping, and you can stop whenever it's long "
           "enough. our knit-look scarf is first, then the poncho from the app and easy scarves and shawls from "
           "other designers."],
    match=lambda c: re.search(r"scarf|shawl|wrap|cowl|poncho", c["title"], re.I)
    and not re.search(r"headband", c["title"], re.I),
    guide=[
        ("h2", "How long should a scarf be?"),
        ("table", dict(cols=["scarf", "length", "width"], rows=[
            ["child", "42–48 in", "4–5 in"],
            ["adult, standard", "60–70 in", "6–8 in"],
            ["adult, long wrap", "76–90 in", "7–9 in"],
            ["infinity or cowl", "50–60 in around", "8–12 in"],
        ])),
        ("p", "Working a scarf in short rows across its width means you can stop at any length. Working it "
              "lengthwise, in long rows, gives stripes that run from end to end."),
    ],
    faq=[
        ("What is the easiest scarf to crochet?",
         "A rectangle in one stitch, worked in short rows across the width, like our Fireside Scarf. Each row is "
         "quick, and you stop when it's as long as you want."),
        ("How much yarn do I need for a crochet scarf?",
         "An adult scarf about 7 × 64 in takes roughly 450 to 550 yd of worsted yarn in half double crochet. "
         "Lacy scarves take less."),
        ("How do I add fringe to a scarf?",
         "Cut strands twice as long as the fringe you want. Fold 2 or 3 strands in half, pull the loop through an "
         "edge stitch with your hook, pull the ends through the loop and tighten. Trim straight at the end."),
    ])

cat("tops", slug="tops-and-cardigans", chip="tops & cardigans", tag="tops", back="free top and cardigan patterns",
    h1="Free Crochet Tops, Sweaters and Cardigans",
    seo_title="Free Crochet Top and Cardigan Patterns",
    meta="Free crochet patterns for tops, cardigans, vests and sweaters, including a granny square crop top, a "
         "granny stripe poncho and a flower lace sweater from the club app.",
    intro=["crochet clothes are easier than they look; many of these are rectangles or squares seamed together. "
           "start with the tops in the club app, then browse free tanks, vests and cardigans from designers we like."],
    match=lambda c: c["category"] == "clothing" and not re.search(r"\b(hat|beanie)\b", c["title"], re.I),
    groups=[("cardigans", r"cardigan"), ("tanks and tops", r"tank|top\b"), ("vests and sweaters", r".")],
    guide=[
        ("h2", "Getting the fit right"),
        ("ul", ["Measure your bust or chest and check how much ease the pattern adds; close-fitting tops have "
                "0 to 2 in, cosy cardigans 4 to 8 in.",
                "Crochet a gauge swatch, wash it the way you'll wash the garment, then measure it.",
                "Try the piece on as you go. Body and sleeve length are the easiest things to change."]),
    ],
    faq=[
        ("Is it hard to crochet a sweater or cardigan?",
         "Many beginner cardigans are just rectangles: two fronts, a back and two sleeves sewn together. If you "
         "can crochet an even rectangle, you can make one."),
        ("What yarn is good for crochet tops?",
         "For summer tops, cotton, cotton blends or bamboo; they drape and breathe. For cardigans, a soft acrylic "
         "or wool blend in worsted weight is warm and forgiving."),
        ("Why does gauge matter for clothes?",
         "Small differences add up across a whole body: half a stitch per inch can make a sweater 4 in too big or "
         "too small. Swatch, wash the swatch and measure before you start."),
    ])

cat("home", slug="home", chip="home", tag="home", back="free home patterns",
    h1="Free Crochet Patterns for the Home",
    seo_title="Free Crochet Home Patterns: Coasters, Dishcloths, Baskets",
    meta="Free crochet patterns for the home: a grit stitch dishcloth and round coasters, plus baskets, plant pot "
         "covers, pillows and mug cozies from independent designers.",
    intro=["small, useful things for the house, most of them made in an evening with one ball of cotton. our "
           "dishcloth and coasters come first, then baskets, pot covers and pillows from other designers."],
    match=lambda c: c["category"] == "home_decor" and not re.search(r"sunflower|bouquet", c["title"], re.I),
    guide=[
        ("h2", "Cotton for the kitchen, anything for the shelf"),
        ("p", "Use 100% cotton for dishcloths, coasters and anything that touches heat or water; acrylic doesn't "
              "absorb and can melt. For baskets, hold two strands together or use t-shirt yarn so the walls stand "
              "up on their own."),
    ],
    faq=[
        ("What is the quickest thing to crochet for the home?",
         "Coasters: a set of four takes an evening. Dishcloths are a close second at about an hour each."),
        ("Can I use acrylic yarn for dishcloths?",
         "It's better not to. Acrylic doesn't absorb water well and can melt near heat. Use 100% cotton."),
        ("How do I make a crochet basket stand up?",
         "Use single crochet, a smaller hook than usual and a thick yarn, or hold two strands together. A round of "
         "slip stitches around the top edge helps too."),
    ])

cat("flowers", slug="flowers", chip="flowers", tag="flowers", back="free flower patterns",
    h1="Free Crochet Flower Patterns",
    seo_title="Free Crochet Flower Patterns: Tulips, Lavender, Bouquets",
    meta="Free crochet flower patterns: a tulip, lavender and a forget-me-not bouquet from the club app, plus "
         "sunflowers, flower coasters and hair accessories.",
    intro=["crochet flowers never wilt. the club's bouquet patterns come first, tulips, lavender and forget-me-nots "
           "on wrapped stems, then sunflowers, flower coasters and hair accessories from other designers."],
    match=lambda c: re.search(r"flower|sunflower|tulip|\brose\b|daisy|sakura|lavender|bouquet|blossom|poinsettia",
                              c["title"], re.I) and not re.search(r"pot cozy", c["title"], re.I),
    guide=[
        ("h2", "Making a crochet bouquet"),
        ("ul", ["Use fine cotton (4-ply or sport weight) with a 2 to 2.5mm hook so the petals hold their shape.",
                "Make stems from floral wire or pipe cleaners, wrapped in green yarn or floral tape.",
                "Mix two or three flower types and a few leaves; odd numbers of stems look most natural."]),
    ],
    faq=[
        ("What yarn is best for crochet flowers?",
         "Fine cotton, like 4-ply or sport weight, with a 2 to 2.5mm hook. It shows the petal shapes clearly and "
         "holds them."),
        ("How do I make stems for crochet flowers?",
         "Use floral wire or pipe cleaners and wrap them with green yarn or floral tape. Bend a small loop at the "
         "top so the flower head can't slide off."),
        ("How long does a crochet bouquet take?",
         "A single tulip takes about an hour. A full bouquet of 7 to 10 stems is a weekend project."),
    ])

cat("accessories", slug="accessories", chip="accessories", tag="accessories", back="free accessory patterns",
    h1="Free Crochet Accessory Patterns",
    seo_title="Free Crochet Accessories: Ear Warmers, Gloves, Scrunchies",
    meta="Free crochet accessory patterns: a twist ear warmer, fingerless gloves and a little heart, plus "
         "scrunchies, headbands, keychains and bookmarks.",
    intro=["small projects that use up leftover yarn and make easy gifts. our ear warmer, fingerless gloves and "
           "heart come first, then scrunchies, headbands, keychains and bookmarks from other designers."],
    match=lambda c: c["category"] == "accessories" and not re.search(r"scarf|shawl|\bhat\b", c["title"], re.I)
    or re.search(r"headband|scrunchie|bookmark|hair clip", c["title"], re.I),
    groups=[("scrunchies and hair", r"scrunchie|hair|headband"), ("keychains and bookmarks", r".")],
    guide=[
        ("h2", "How much leftover yarn you need"),
        ("table", dict(cols=["project", "worsted yarn"], rows=[
            ["little heart", "about 6 yd"], ["keychain", "10–15 yd"], ["scrunchie", "15–25 yd"],
            ["headband", "40–60 yd"], ["ear warmer", "85–110 yd"], ["fingerless gloves, a pair", "110–120 yd"],
        ])),
    ],
    faq=[
        ("What can I crochet with leftover yarn?",
         "Scrunchies, hearts, keychains and bookmarks take 5 to 25 yd each. With about 100 yd you can make an ear "
         "warmer or a pair of fingerless gloves."),
        ("Are crochet accessories good gifts?",
         "Yes. They're quick, need little or no sizing, and you can make them in the recipient's favourite colours."),
        ("What hook should I use for small accessories?",
         "Whatever the yarn label suggests, or one size smaller for keychains and anything stuffed, so the stitches "
         "are tight."),
    ])

cat("halloween", slug="halloween-and-fall", chip="halloween & fall", tag="halloween", back="free halloween patterns",
    h1="Free Halloween and Fall Crochet Patterns",
    seo_title="Free Halloween and Fall Crochet Patterns",
    meta="Free Halloween and fall crochet patterns from independent designers: pumpkins, ghosts, bats, treat "
         "baskets, a skeleton doll and Thanksgiving turkeys.",
    intro=["pumpkins, ghosts, bats and turkeys from designers we like; each one links to the designer's own "
           "pattern. pumpkins and treat baskets keep working as autumn decorations long after halloween."],
    match=lambda c: (c["category"] == "seasonal" and season(c["title"]) == "fall")
    or re.search(r"\bghost\b|\bbat\b|skeleton|pumpkin", c["title"], re.I),
    groups=[("halloween", r"ghost|bat|skeleton|frankenstein|pumpkin|witch|spider"),
            ("thanksgiving and fall", r".")],
    guide=[
        ("h2", "Autumn colours that work"),
        ("p", "Mustard, rust, cream, sage and soft orange look good together and last from september to the end "
              "of november. Worsted cotton keeps pumpkins firm; a real cinnamon stick makes a good stem."),
    ],
    faq=[
        ("What's an easy Halloween crochet project?",
         "A small bat or ghost: usually a few rounds for the body plus wings or arms, and most are low-sew. "
         "Pumpkins are just a tube gathered at both ends."),
        ("When should I start Halloween crochet?",
         "Early september, if you want decorations up for october. Treat baskets take a weekend; bats and ghosts "
         "take an evening."),
        ("Can I turn these into keychains?",
         "Most of the small ones, yes. Use a slightly smaller hook, stuff them firmly and sew a keyring or clasp "
         "to the top."),
    ])

cat("beginner", slug="beginner", chip="beginner", tag="beginner", back="free beginner patterns",
    h1="Free Crochet Patterns for Beginners",
    seo_title="Free Easy Crochet Patterns for Beginners",
    meta="Free easy crochet patterns for beginners: a dishcloth, knit-look scarf, ribbed beanie, coasters, ear "
         "warmer and blankets, plus beginner picks from other designers.",
    intro=["every pattern here sticks to the basic stitches with no complicated shaping. if you're brand new, "
           "start with the dishcloth or the scarf; when rows feel easy, try the beanie or a granny square."],
    match=lambda c: c["difficulty"] == "beginner" or c["category"] == "beginner"
    or re.search(r"beginner|\beasy\b|easiest|simple", c["title"], re.I),
    per_group=6,
    groups=[("hats and scarves", r"hat|beanie|scarf|shawl|headband"), ("blankets", r"blanket|throw"),
            ("bags", r"bag|tote"), ("tops and cardigans", r"cardigan|tank|vest|top\b"),
            ("amigurumi", r"__ami__"), ("home and small things", r".")],
    guide=[
        ("h2", "A good order to learn in"),
        ("ul", ["**Chain and single crochet**, in a flat square: the "
                "[Kitchen Garden Dishcloth](/free-crochet-patterns/kitchen-garden-dishcloth).",
                "**Half double crochet and the back loop**: the "
                "[Fireside Scarf](/free-crochet-patterns/fireside-scarf), then the "
                "[Oatmilk Ribbed Beanie](/free-crochet-patterns/oatmilk-ribbed-beanie).",
                "**Working in the round**: [Teacup Coasters](/free-crochet-patterns/teacup-coasters) and the "
                "[Sugar Cube Solid Granny Square](/free-crochet-patterns/sugar-cube-solid-granny-square).",
                "**Amigurumi basics**: the [Toadstool Buddy](/free-crochet-patterns/toadstool-buddy)."]),
        ("h2", "How to read a crochet pattern"),
        ("ul", ["Stitches are abbreviated: ch is chain, sc single crochet, hdc half double crochet, dc double crochet.",
                "A number in brackets at the end of a row, like (24 sts), is how many stitches you should have.",
                "Asterisks mark a repeat: *sc 2, inc* around means keep repeating those stitches to the end.",
                "Patterns with sizes list them like 23 [26, 30]; follow the number in the same position every time."]),
    ],
    faq=[
        ("What should I crochet first?",
         "A dishcloth or a scarf. They're flat rectangles in one stitch, so you can focus on even tension and "
         "straight edges. Our Kitchen Garden Dishcloth takes about an hour."),
        ("What hook and yarn should a beginner buy?",
         "A 5mm (US H-8) or 5.5mm (US I-9) hook and a smooth, light-coloured worsted weight yarn. Light colours make "
         "stitches easy to see; skip fuzzy or very dark yarn for now."),
        ("Why are my edges uneven?",
         "Usually the first or last stitch of a row is being missed or doubled. Put a stitch marker in the first and "
         "last stitch of every row until counting becomes a habit."),
    ])


HUB = dict(
    h1="Free Crochet Patterns",
    seo_title="Free Crochet Patterns: Hats, Blankets, Amigurumi and More",
    meta="Free crochet patterns by category: our own patterns written out in full, photo patterns from the Cozy "
         "Crochet Club app and {n} picks from independent designers.",
    intro=["every pattern here is free to read, no sign-up. our own patterns are written out in full, with sizes, "
           "stitch counts and yardage; the rest are favourites from independent designers, linked to their own "
           "pages so they get the visit."],
    guide=[
        ("h2", "How to pick your next pattern"),
        ("ul", ["**By skill:** new to crochet? Start with the [beginner patterns](/free-crochet-patterns/beginner).",
                "**By the yarn you have:** one ball of cotton makes a [dishcloth or coasters]"
                "(/free-crochet-patterns/home); a skein of super bulky makes a "
                "[chunky beanie](/free-crochet-patterns/marshmallow-chunky-beanie).",
                "**By time:** ornaments and hearts take an hour; hats take an evening; "
                "[blankets](/free-crochet-patterns/blankets) take weeks, in the best way."]),
        ("h2", "About our patterns"),
        ("p", "Our own patterns are written in US terms and checked stitch by stitch: every round's count adds up, "
              "and every size has its own numbers. If you spot a mistake, email "
              "[hello@cozycrochet.club](mailto:hello@cozycrochet.club) and we'll fix it."),
    ],
    faq=[
        ("Are these crochet patterns really free?",
         "Yes. Our own patterns and the patterns in the club app are free to read here with no sign-up. The picks "
         "from other designers are free on their own sites or YouTube channels; we link straight to them."),
        ("Can I sell what I make from these patterns?",
         "For our own patterns, yes: you're welcome to sell finished items you make yourself. Please don't copy or "
         "resell the written pattern; link to it instead. For other designers' patterns, check the terms on their page."),
        ("Do I need to download anything?",
         "No. Every pattern opens in your browser and prints cleanly. The free Cozy Crochet Club app adds a pattern "
         "library, a row counter and a community to share what you make."),
        ("What does 'US terms' mean?",
         "US and UK crochet use different names for the same stitches: a US single crochet is a UK double crochet, "
         "and a US double crochet is a UK treble. All our patterns use US terms."),
    ],
)


def season(title):
    t = title.lower()
    if re.search(r"hallowe|pumpkin|ghost|\bbat\b|witch|spider|skull|\bfall\b|autumn|\bleaf|leaves|acorn|"
                 r"thanksgiving|turkey|candy corn|spooky|mummy|frankenst|cauldron", t):
        return "fall"
    return "christmas"


# app pattern slug -> categories (first is where it sits best)
APP_CATS = {
    "flower-square-bag-crochet-pattern": ["bags", "granny", "flowers"],
    "blooming-backpack-crochet-pattern": ["bags", "granny"],
    "flower-bouquet-blanket-crochet-pattern": ["blankets", "flowers"],
    "crochet-tulip": ["flowers", "home"],
    "crochet-lavender": ["flowers", "home"],
    "forget-me-not-bouquet-crochet-pattern": ["flowers", "home"],
    "african-flower-turtle-crochet-pattern": ["amigurumi", "granny"],
    "rita-fox-crochet-pattern": ["amigurumi"],
    "basic-granny-square-crochet-pattern": ["granny", "beginner"],
    "crochet-flower-sweater": ["tops"],
    "bobble-stitch-crochet-pouch": ["bags", "beginner"],
    "crochet-makeup-bag": ["bags", "beginner"],
    "winifred-granny-stripe-poncho-crochet-pattern": ["tops", "scarves", "granny"],
    "granny-square-bag-crochet-pattern": ["bags", "granny", "beginner"],
    "granny-square-crop-top-crochet-pattern": ["tops", "granny", "beginner"],
    "waffle-blanket-crochet-pattern": ["blankets"],
}

# curated items used on the hub as "picks from other designers" (spread across categories)
HUB_PICKS = 6
